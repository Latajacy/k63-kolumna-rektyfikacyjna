# -*- coding: utf-8 -*-
"""K63: model gotowania z folderu 2_gotowanie, rozszerzony o cieplo dna, palcow i sciany komina oraz pompe gazowa w buforze.

Co nowego wobec K63_symulacja_R49.py:
  - strumien pary liczony z bilansu ciepla (moc grzalki, straty, cieplo parowania, przechlodzony splyw),
  - wypelnienie liczone jako wymiana masy w warstwach 25 mm, osobno dla kazdego skladnika,
  - przedgon (aldehyd octowy, octan etylu) i metanol obok trzech fuzli,
  - ilosc cieczy na sprezynkach i zapas do zalania zaleza od obciazenia,
  - operator, ktory patrzy na termometr i przymyka zawor, zamiast idealnej regulacji.
Rownowaga: zmodyfikowany UNIFAC (Dortmund) z pakietu 'thermo'; domieszki traktowane jako sladowe.
Wymaga: numpy, scipy, numba, thermo.
"""
import os, math
import numpy as np
from numba import njit

NAZWY = ["etanol", "woda", "metanol", "aldehyd octowy", "octan etylu", "1-propanol", "izobutanol", "izoamylowy"]
ANG = ["ethanol", "water", "methanol", "acetaldehyde", "ethyl acetate", "1-propanol", "2-methyl-1-propanol", "3-methyl-1-butanol"]
MM = np.array([46.07, 18.015, 32.04, 44.05, 88.11, 60.10, 74.12, 88.15])
RHO_AA = 789.24
NS = 1501                                    # siatka rownomierna w sqrt(x)
FUZ = [3, 4, 5]                              # numery fuzli wsrod 6 domieszek


def tablice(plik):
    """K, T wrzenia przy 1 atm w funkcji ulamka molowego etanolu; [UNIFAC-DMD, UNIQUAC ChemSep]."""
    if os.path.exists(plik):
        d = np.load(plik); return d["s"], d["K"], d["T"], d["KU"]
    import vle1                              # noqa: potrzebne tylko przy pierwszym liczeniu
    s0 = np.unique(np.r_[np.linspace(0, .3, 61), np.linspace(.3, 1, 141)])
    K, T, KU = [], [], []
    for s in s0:
        t, k = vle1.K("UD", s * s); K.append(k); T.append(t); KU.append(vle1.K("UQ", s * s)[1])
    s = np.linspace(0, 1, NS)
    from scipy.interpolate import CubicSpline
    f = lambda a: np.exp(CubicSpline(s0, np.log(np.array(a)))(s))
    K, KU, T = f(K), f(KU), CubicSpline(s0, np.array(T))(s)
    np.savez(plik, s=s, K=K, T=T, KU=KU)
    return s, K, T, KU


def abv_x(v):
    ab = [0, .10, .12, .14, .16, .20, .40, .60, .80, .90, .95, .96, .965, .97, 1]
    ro = [998.2, 984.7, 982.4, 980.2, 978.1, 973.6, 948.1, 909.1, 859.3, 829.2, 811.4, 807.4, 805.2, 803.1, 789.2]
    m = v * RHO_AA / np.interp(v, ab, ro)
    return (m / MM[0]) / (m / MM[0] + (1 - m) / MM[1])


_V = np.linspace(0, 1, 2001); _XV = np.array([abv_x(v) for v in _V])
def x_abv(x): return np.interp(x, _XV, _V)


@njit(cache=True)
def vm(x):                                   # l/mol goracej cieczy
    M = x * 46.07 + (1 - x) * 18.015; m = x * 46.07 / M
    X = (0., .345, .418, .95, 1.); R = (960., 872., 857., 745., 737.)
    for i in range(4):
        if m <= X[i + 1]:
            return M / (R[i] + (R[i + 1] - R[i]) * (m - X[i]) / (X[i + 1] - X[i]))
    return M / 737.


@njit(cache=True)
def tab(A, x):
    s = math.sqrt(min(max(x, 0.), 1.)) * (len(A) - 1); i = min(int(s), len(A) - 2); u = s - i
    return A[i] * (1 - u) + A[i + 1] * u


@njit(cache=True)
def hl(x, T): return (x * 140. + (1 - x) * 75.6) * (T - 20.)
@njit(cache=True)
def hv(y, T): return hl(y, T) + y * (38700. - 70. * (T - 78.)) + (1 - y) * (41580. - 46. * (T - 80.))


@njit(cache=True)
def penta(a, b, c, d, e, f, n):
    """Uklad pieciodiagonalny, eliminacja bez wyboru (macierz diagonalnie zdominowana kolumnowo)."""
    for i in range(1, n):
        w = b[i] / c[i - 1]; c[i] -= w * d[i - 1]; d[i] -= w * e[i - 1]; f[i] -= w * f[i - 1]
        if i + 1 < n:
            w = a[i + 1] / c[i - 1]; b[i + 1] -= w * d[i - 1]; c[i + 1] -= w * e[i - 1]; f[i + 1] -= w * f[i - 1]
    f[n - 1] /= c[n - 1]; f[n - 2] = (f[n - 2] - d[n - 2] * f[n - 1]) / c[n - 2]
    for i in range(n - 3, -1, -1): f[i] = (f[i] - d[i] * f[i + 1] - e[i] * f[i + 2]) / c[i]


# rodzaje wezlow: 0 glowica, 1 zloze, 2 polka OLM, 3 bufor, 4 kociol
@njit(cache=True)
def tab3(W, qw, qd, lv):
    """W[ml/min] z tablicy (Qw 0..900, Qd 0..400, poziom 0..1), interpolacja liniowa."""
    a = min(max(qw / 30., 0.), 29.999); b = min(max(qd / 50., 0.), 7.999); c = min(max(lv * 40., 0.), 39.999)
    i, j, k = int(a), int(b), int(c); a -= i; b -= j; c -= k; w = 0.
    for u in range(2):
        for v in range(2):
            for z in range(2): w += (a if u else 1 - a) * (b if v else 1 - b) * (c if z else 1 - c) * W[i + u, j + v, k + z]
    return w


@njit(cache=True)
def licz(TY, DZ, CAP, KT, TT, x, M, C, par, prog, hist, prof, iprof, SC, ST, PP, WT, QT):
    """PP = (pompa 0/1, pole sciany komina na warstwe [m2], pole dna [m2], cieplo dna do szczeliny 0/1, prog rozruchu [K], mnoznik wymiany, udzial cieczy na sciance komina)
    WT - tablica podnoszenia, QT - strumien ciepla co 0,5 K."""
    """x, M, C zmieniane w miejscu. par = parametry liczbowe, prog = program prowadzenia.
    SC = (udzial cieczy na sciance w rownowadze, droga dochodzenia do niej [mm], udzial tuz pod wejsciem bez stozka);
    ST[i]: >0 = nad warstwa i stoi stozek lub pierscien, wartosc = jaka czesc cieczy sciaga ze scianki, 0 = poczatek zloza bez stozka, -1 = dalszy ciag zloza."""
    N = len(TY); nc = C.shape[1]; nhb = 0
    for i in range(N):
        if TY[i] == 3 and DZ[i] == 0.: nhb += 1
    nhb = max(nhb, 1)
    h, Pgrz, Pst, Qkot, Qzl, Qbuf, HTU, phi, Tspl, dalf, hmult, Pzal, cmo = par[:13]
    tst, tprz, Vprz, D0, xcel, TBk, tmax, koniec_odz, tryb, dTczuj, cel_ml, przerwa, Dsz, hstab, Ahead = prog[:15]
    iO = 0; iB = 0; iT = int(prog[15])
    for i in range(N):
        if TY[i] == 2: iO = i
        if TY[i] == 3 and (iB == 0 or TY[i - 1] == 3): iB = i
    V = np.zeros(N); L = np.zeros(N); T = np.zeros(N); ye = np.zeros(N); my = np.zeros(N); H = np.zeros(N)
    E = np.zeros(N); Mn = np.zeros(N); yo = np.zeros(N)
    A2 = np.zeros(2 * N); B2 = np.zeros(2 * N); C2 = np.zeros(2 * N); D2 = np.zeros(2 * N); E2 = np.zeros(2 * N); F2 = np.zeros(2 * N)
    Weq, zw, w0, UAb, gT, e0b, lT, lK, lP = SC; lev = 1.; Qf = 0.; nB = 0; iB1 = 0
    for i in range(N):
        if TY[i] == 3: nB += 1; iB1 = i if iB1 == 0 else iB1
    if prog[15] < 0: pass
    qk = np.zeros(N); Wp = 0.; Qw = 0.; Qd = 0.; rusz = 0.; levB = 0.; qf = np.zeros(N); al = min(h / 60., 1.); sL = 0.; Wf = 0.; sW = 0.; sQ = 0.
    Fw = np.zeros(N); Win = np.zeros(N); Wout = np.zeros(N); Wz = np.zeros(N); XWN = np.zeros(N)
    CMOL = .0530                             # l/mol zimnego destylatu 96,5%
    ser = np.zeros(nc + 2); prz = np.zeros(nc + 2)
    for i in range(N): L[i] = 0.
    t = 0.; nh = 0; dhk = 0.; calka = .06; D = 0.; faza = 0; Tref = 0.; tkontr = 0.; tblok = -1.; TBold = 0.
    aa0 = 0.
    for i in range(N): aa0 += M[i] * x[i]
    krok = 0; kod = 0
    nap = 0.
    while t < tmax:
        for i in range(N):
            T[i] = tab(TT, x[i]); xx = max(x[i], 1e-9)
            f = tab(KT[0], xx) * xx; d = 1e-4
            f2 = tab(KT[0], min(xx + d, 1.)) * min(xx + d, 1.)
            if xx > .5 and dalf != 0.:
                w = min((xx - .5) / .3, 1.) * dalf; f += w * (f - xx); f2 += w * (f2 - xx - d)
            ye[i] = f; my[i] = (f2 - f) / (min(xx + d, 1.) - xx) if xx + d < 1. else 1.
            H[i] = hl(x[i], T[i])
        H[0] = hl(x[0], Tspl) if cmo == 0. else H[0]
        if krok == 0:
            for i in range(N): yo[i] = ye[i]
        # para od dolu w gore
        k = N - 1
        if cmo > 0.:
            for i in range(N): V[i] = cmo
        else:
            moc = Pgrz if t >= Pst else Pgrz
            # pompa parowa: poziom w buforze maleje od lP przy T0=lT do lK przy T0=100
            if lT > 0.: lev = lP + (lK - lP) * min(max((T[k] - lT) / (100. - lT), 0.), 1.)
            Qf = UAb * lev * max(T[k] - gT * (T[k] - tab(TT, ye[k])) - T[iB], 0.) if iB > 0 else 0.
            Qdb = 0.
            if PP[0] >= 0. and iB > 0:
                levB = min(M[iB] * vm(x[iB]) / CAP[iB], 1.); Qw = 0.; dmx = 0.
                for i in range(iB + 1, N - 1):
                    dTk = .5 * (T[i] + T[i + 1]) - T[iB]
                    if dTk > dmx: dmx = dTk
                    u = min(max(dTk, 0.) * 2., 59.99); j_ = int(u); qk[i] = PP[1] * PP[5] * (QT[j_] + (u - j_) * (QT[j_ + 1] - QT[j_]))
                    if rusz == 0.: qk[i] = min(qk[i], PP[1] * 250. * max(dTk, 0.))
                    if levB < .02: qk[i] = 0.
                    qf[i] += al * (qk[i] - qf[i]); qk[i] = qf[i]        # bezwladnosc sciany i cieczy w szczelinie: 60 s
                    Qw += qk[i]
                if rusz == 0. and dmx > PP[4] and t > tst: rusz = 1.
                u = min(max(T[k] - T[iB], 0.) * 2., 59.99); j_ = int(u); Qdb = PP[2] * PP[5] * (QT[j_] + (u - j_) * (QT[j_ + 1] - QT[j_])) * min(levB / .02, 1.)
                Wp = tab3(WT, Qw, Qdb * PP[3], levB) if PP[0] > 0. and rusz > 0. else 0.
                Wf += al * 2. * (Wp - Wf); Wp = Wf
                Qf = Qdb
            V[k] = max((moc - Qf - Qkot - L[k - 1] * (H[k] - H[k - 1]) - M[k] * dhk) / (hv(ye[k], T[k]) - H[k]), 0.)
            for i in range(N - 2, 0, -1):
                q = Qzl * DZ[i] + qk[i] if TY[i] == 1 else Qbuf - (Qf + Qw) * (1. if DZ[i] == 0. else 0.) / nhb if TY[i] == 3 else 0.
                hin = hv(yo[i + 1], T[i + 1]); 
                V[i] = max((V[i + 1] * (hin - H[i]) + L[i - 1] * (H[i - 1] - H[i]) - q) / (hv(yo[i], T[i]) - H[i]), 0.) if x[i] > 1e-6 else V[i + 1]
                if TY[i] != 3 and V[i] > 1.3 * V[i + 1]: V[i] = 1.3 * V[i + 1]
        # prowadzenie
        U = 0.; Dz = 0.
        if t >= tst and prz[0] * 46.07 / 789.24 < Vprz * xv965(): faza = 1; U = Vprz / tprz / CMOL
        elif t >= tst: 
            if faza != 2:
                faza = 2; Tref = T[iT]; tkontr = t; D = D0 / 60000. / CMOL
            if tryb == 0.:                   # idealna regulacja skladu w OLM
                bl = x[iO] - xcel; calka = min(max(calka + bl * h / 60. * 1., 0.), .4)
                D = min(V[iO] * min(max(calka + 12. * bl, 0.), .4), D0 / 60000. / CMOL)
            elif tryb == 1.:                 # operator: co przerwa sekund czyta termometr iT
                if t - tkontr >= przerwa:
                    tkontr = t; dT = T[iT] - Tref
                    if dT > 4 * dTczuj: tblok = t + 900.
                    if dT > dTczuj: D *= Dsz
                Dz = 0.
            Dz = D if t > tblok else 0.
        # ciecz z gory na dol, zawartosc docelowa
        obc = V[1] * (hv(yo[1], T[1]) - H[1]) / Pzal if cmo == 0. else 0.
        for i in range(N):
            if i == 0: we = V[1]; wy = U
            elif i == N - 1: we = L[i - 1]; wy = V[i]
            else: we = L[i - 1] + V[i + 1]; wy = V[i]
            if i == N - 1: L[i] = 0.; Mn[i] = M[i] + h * (we - wy); break
            cap = CAP[i] * (lev if TY[i] == 3 and DZ[i] == 0. else 1.)
            if TY[i] == 1: cap = CAP[i] * hmult * (max(L[i - 1], .2 * V[N - 1]) / .0454) ** (1 / 3.) if hstab == 0. else CAP[i] * hstab
            cel = cap / vm(x[i])
            od = Dz if i == iO else 0.
            od = min(od, we)
            if i == iO: Dz = od
            L[i] = max(we - wy - od - (cel - M[i]) / h, 0.)
            if TY[i] == 3 and Wp > 0.: L[i] = max(L[i], min(Wp / 6e4 / vm(x[i]), .5 * max(M[i] + h * (we - wy), 0.) / h))
            if L[i] * h > M[i] + h * (we - wy - od): L[i] = 0.
            Mn[i] = max(M[i] + h * (we - wy - od - L[i]), 1e-6)
        # ciecz na sciance: dochodzi do udzialu Weq na drodze zw, stozek sciaga ja z powrotem na zloze
        if Weq > 0.:
            for i in range(N):
                if TY[i] != 1: Fw[i] = 0.; continue
                Wz[i] = 0.; gora = TY[i - 1] == 1; pop = Fw[i - 1] if gora else 0.
                if L[i] <= 0.: Fw[i] = 0.; Win[i] = 0.; Wout[i] = pop; continue
                ex = 1 - math.exp(-DZ[i] / zw)
                if ST[i] > 0.: we_ = (1 - ST[i]) * pop; Wout[i] = ST[i] * pop
                elif gora: we_ = pop; Wout[i] = min((1 - Weq) * ex, 1.) * pop
                else: we_ = min(w0, .9) * min(L[i], L[i - 1]); Wout[i] = 0.; Wz[i] = we_
                Win[i] = Weq * ex * max(L[i] - we_, 0.)
                Fw[i] = pop - Wout[i] + Win[i] + Wz[i]
                if Fw[i] > .9 * L[i]: Win[i] -= Fw[i] - .9 * L[i]; Fw[i] = .9 * L[i]
                if Win[i] < 0.: Wout[i] -= Win[i]; Win[i] = 0.
        # sprawnosc warstwy; etanol z linearyzacja, potem domieszki
        for j in range(-1, nc):
            if Weq > 0.:
                for i in range(N):
                    if TY[i] != 1: XWN[i] = 0.; continue
                    pop = Fw[i - 1] if TY[i - 1] == 1 else 0.
                    xp = x[i] if j < 0 else C[i, j]
                    XWN[i] = (pop * XWN[i - 1] + Win[i] * xp + Wz[i] * (x[i - 1] if j < 0 else C[i - 1, j])) / max(Fw[i] + Wout[i], 1e-12)
            for it in range(2 if j < 0 else 1):
                for i in range(N):
                    if TY[i] == 4: e = 1.; m = my[i] if j < 0 else tab(KT[j + 2], x[i])
                    elif TY[i] == 1:
                        m = my[i] if j < 0 else tab(KT[j + 2], x[i])
                        lam = m * V[i] / max(L[i] - Fw[i], .05 * V[i] + 1e-9)
                        nt = DZ[i] / (HTU * (1 + phi * min(lam, 50.)) / (1 + phi))
                        g = lam - 1.
                        e = nt if abs(g) < 1e-6 else (math.exp(min(nt * g, 30.)) - 1.) / g
                        e = min(e, 1.)
                    elif TY[i] == 3:
                        e = 1. - (1. - e0b / nhb) * min(V[i + 1] / max(V[i], 1e-12), 1.); m = my[i] if j < 0 else tab(KT[j + 2], x[i])
                    else: e = 0.; m = 0.
                    if j < 0: st = ye[i] - my[i] * x[i]
                    else: st = 0.
                    p = 2 * i; q = p + 1
                    A2[p] = 0.; B2[p] = 0.; C2[p] = 1.; D2[p] = -e * m; E2[p] = -(1 - e) if i < N - 1 else 0.; F2[p] = e * st
                    Li = L[i - 1] - Fw[i - 1] if i > 0 else 0.
                    wyc = L[i] - Fw[i] + (U if i == 0 else 0.) + (Dz if i == iO else 0.)
                    A2[q] = -Li; B2[q] = V[i] if i > 0 else 0.; C2[q] = Mn[i] / h + wyc
                    D2[q] = -V[i + 1] if i < N - 1 else 0.; E2[q] = 0.
                    F2[q] = M[i] / h * (x[i] if j < 0 else C[i, j])
                    if Weq > 0.:
                        if TY[i] == 1: F2[q] += Wout[i] * XWN[i] - Win[i] * (x[i] if j < 0 else C[i, j]) - Wz[i] * (x[i - 1] if j < 0 else C[i - 1, j])
                        elif i > 0 and TY[i - 1] == 1: F2[q] += Fw[i - 1] * XWN[i - 1]
                B2[0] = 0.; A2[0] = 0.; A2[1] = 0.
                penta(A2, B2, C2, D2, E2, F2, 2 * N)
                if j < 0:
                    if it == 0:              # druga iteracja: nowa styczna
                        for i in range(N):
                            xn = min(max(F2[2 * i + 1], 1e-9), 1.)
                            f = tab(KT[0], xn) * xn; f2 = tab(KT[0], min(xn + 1e-4, 1.)) * min(xn + 1e-4, 1.)
                            if xn > .5 and dalf != 0.:
                                w = min((xn - .5) / .3, 1.) * dalf; f += w * (f - xn); f2 += w * (f2 - xn - 1e-4)
                            mm = (f2 - f) / 1e-4 if xn < .9999 else 1.
                            my[i] = mm; ye[i] = f - mm * (xn - x[i])
            if j < 0:
                xs = F2.copy()
            else:
                for i in range(N): C[i, j] = F2[2 * i + 1]
                prz[j + 2] += h * U * C[0, j]; ser[j + 2] += h * Dz * C[iO, j]
        dhk0 = H[N - 1]
        for i in range(N): x[i] = min(max(xs[2 * i + 1], 0.), 1.); M[i] = Mn[i]; yo[i] = min(max(xs[2 * i], 0.), 1.)
        yo[0] = yo[1]
        prz[0] += h * U * x[0]; prz[1] += h * U * (1 - x[0]); ser[0] += h * Dz * x[iO]; ser[1] += h * Dz * (1 - x[iO])
        dhk = (hl(x[N - 1], tab(TT, x[N - 1])) - dhk0) / h
        t += h; krok += 1; sL += L[iB] * vm(x[iB]) * 6e4 / 12.; sW += Wp / 12.; sQ += Qw / 12.
        TB = tab(TT, x[iB]) if iB > 0 else tab(TT, x[N - 1])
        if krok % 12 == 0 and nh < len(hist):
            r = hist[nh]; r[0] = t; r[1] = faza; r[2] = V[1]; r[3] = V[N - 1]; r[4] = L[N - 2]; r[5] = Dz * CMOL * 60000.; r[6] = x[iO]; r[7] = x[0]
            r[8] = TB; r[9] = tab(TT, x[N - 1]); r[10] = ser[0]; r[11] = ser[1]; r[12] = prz[0]; r[13] = obc; r[14] = tab(TT, x[iT]); r[15] = tab(TT, x[iO])
            s = 0.
            for i in range(N):
                if TY[i] == 1: s += M[i] * vm(x[i])
            r[16] = s; r[17] = M[iB] * x[iB] if iB > 0 else 0.; r[18] = M[N - 1] * x[N - 1]; r[19] = M[N - 1] * vm(x[N - 1])
            for j in range(nc): r[20 + j] = ser[2 + j]; r[20 + nc + j] = C[iO, j]; r[20 + 2 * nc + j] = prz[2 + j]
            r[17 + 21] = levB; r[39] = sQ; r[40] = Qdb if cmo == 0. else 0.; r[41] = sL; r[42] = sW; sL = 0.; sW = 0.; sQ = 0.; r[43] = rusz; r[44] = x[iB]; r[45] = V[iB]
            nh += 1
        if len(iprof) and krok in iprof:
            for u in range(len(iprof)):
                if iprof[u] == krok:
                    prof[u, :, 0] = x; prof[u, :, 1:1 + nc] = C; prof[u, :, 1 + nc] = V; prof[u, :, 2 + nc] = L
        if faza == 2 and iB > 0 and TB >= TBk and ser[0] > 5.: kod = 1; break
        if (ser[0] + prz[0]) / aa0 >= koniec_odz: kod = 2; break
        if ser[0] * 46.07 / 789.24 / xv965() * 1000. >= cel_ml: kod = 3; break
    return nh, kod, ser, prz


@njit(cache=True)
def xv965(): return .965


def uklad(dz=25., bufor=2.58, nbuf=1, z4=300., z12=1200., zk=200., glow=.24, olm=.038):
    A, Ak = math.pi * .605 ** 2 / 4, math.pi * .731 ** 2 / 4     # dm2
    n = lambda H: int(round(H / dz))
    ty = [0] + [1] * n(z4) + [2] + [1] * n(z12); cap = [glow] + [A * dz / 100] * n(z4) + [olm] + [A * dz / 100] * n(z12)
    dzl = [0] + [dz] * n(z4) + [0] + [dz] * n(z12)
    if bufor > 0: ty += [3] * nbuf; cap += [bufor / nbuf] * nbuf; dzl += [0] * nbuf
    if DWA > 0: ty += [1] * n(DWA) + [3]; cap += [Ak * dz / 100] * n(DWA) + [bufor]; dzl += [dz] * n(DWA) + [0]
    ty += [1] * n(zk) + [4]; cap += [Ak * dz / 100] * n(zk) + [0]; dzl += [dz] * n(zk) + [0]
    return np.array(ty), np.array(dzl, float), np.array(cap)


TAB = None
DWA = 0.; KOMIN_SCIANA = False
DOM = dict(metanol=50., aldehyd=300., octan=150., propanol=500., izobutanol=1000., izoamylowy=3000.)   # mg/l a.a.


def symuluj(P=2000., strata=1., HETP=55., phi=.15, zaw=1., bufor=2.58, nbuf=1, wsad=55., abv=.16, D0=20., tryb=1, czujnik="TOLM",
            cel=.965, TBk=84., koniec=.95, cel_ml=1e9, t_stab=60., t_prz=60., V_prz=.300, dT=.12, co_ile=600., Dsz=.75, kf=1., mieszK=0., dalf=0.,
            Tspl=70., Pzal=2750., dom=None, dt=5., dz=25., stara=False, V0=None, tmax=20., profile=(), z12=1200.,
            scianka=0., droga=150., stozki="R49", poczatek=1., pierscienie=None, UA=0., gT=.5, eb=0., poziom=(0., 1., 1.), pompa=None, WT=None, QT=None, straty=None, kom=200., alk0=1.):
    """Zwraca slownik z przebiegiem i wynikami. P [W] z gniazdka, strata = mnoznik strat ciepla."""
    s, K, T, KU = TAB
    KT = K.T.copy()
    for j in (5, 6, 7): KT[j] = np.exp((1 - mieszK) * np.log(KT[j]) + mieszK * np.log(KU[:, j])) * kf
    TY, DZ, CAP = uklad(dz, bufor, nbuf, z12=z12, zk=kom); N = len(TY)
    c0 = np.array(list({**DOM, **(dom or {})}.values()))         # mg/l a.a.
    AA = wsad * abv; e0 = AA * RHO_AA / 46.07; x0 = abv_x(abv); M0 = e0 / x0
    x = np.full(N, x0); M = np.full(N, 1e-4); M[-1] = M0
    C = np.tile(c0 * AA / 1000 / MM[2:] / M0, (N, 1))
    par = np.array([dt, P, 0, 140. * strata, 30. * strata / 1000, 30. * strata, HETP, phi, Tspl, dalf, .133 * zaw, Pzal, 0.])
    if straty is not None: par[3:6] = straty[0], straty[1] / 1000., straty[2]      # kociol [W], zloze [W/m], bufor [W]
    if stara: par[12] = V0 / 39000.                              # tryb zgodnosci z R4.9: staly strumien pary
    iO = int(np.where(TY == 2)[0][0])
    sond = {"TOLM": iO, "T10": iO + int(z12 / dz) - int(round(290 / dz))}[czujnik]     # T10: 290 mm nad dolem Z1
    prog = np.array([t_stab * 60, t_prz * 60, V_prz, D0, abv_x(cel), TBk if bufor > 0 else 999., tmax * 3600, koniec, float(tryb), dT,
                     cel_ml, co_ile, Dsz, .10 * zaw if stara else 0., 0., sond])
    # stozki: "brak"; "gora" = pod glowica i pod OLM; "R49" = jeszcze miedzy Z2 a Z1; liczba = co ile mm. Komin zasilaja wasy, wiec zaczyna bez cieczy na sciance.
    ST = np.full(N, -1.); k = 0; komin = N - 1 - int(round(kom / dz));
    for i in range(1, N):
        if TY[i] != 1: continue
        k = 0 if TY[i - 1] != 1 else k + 1; z = k * dz
        if i >= komin: ST[i] = (0. if KOMIN_SCIANA else 1.) if k == 0 else -1.
        elif k == 0: ST[i] = 0. if stozki == "brak" else 1.
        elif stozki == "R49": ST[i] = 1. if abs(z - 600) < 1e-6 else -1.
        elif not isinstance(stozki, str) and abs(z % stozki) < 1e-6: ST[i] = 1.
    if isinstance(pierscienie, dict):                            # {'Z12': {polozenie od gory zloza pod OLM [mm]: skutecznosc}, 'Z4': {...}}
        for z_, e_ in pierscienie.get('Z12', {}).items(): ST[iO + 1 + int(round(z_ / dz))] = e_
        for z_, e_ in pierscienie.get('Z4', {}).items(): ST[1 + int(round(z_ / dz))] = e_
    elif pierscienie:                                              # (co ile mm, skutecznosc zbierania): waskie pierscienie na sciance w srodku zloza
        k = 0
        for i in range(1, komin):
            if TY[i] != 1: continue
            k = 0 if TY[i - 1] != 1 or ST[i] == 1. else k + 1
            co = pierscienie[2] if len(pierscienie) > 2 and i < iO else pierscienie[0]        # trzeci element: polozenie w Z4
            if k and abs(k * dz % co) < 1e-6 and (co != 150. or k * dz == 150.): ST[i] = pierscienie[1]
    hist = np.zeros((int(tmax * 3600 / dt / 12) + 5, 46)); ip = np.array([int(p * 3600 / dt) for p in profile], dtype=np.int64)
    prof = np.zeros((len(ip), N, 9))
    n0 = np.r_[M @ x, M @ (1 - x), M @ C]
    nh, kod, ser, prz = licz(TY, DZ, CAP, KT, T, x, M, C, par, prog, hist, prof, ip,
                             np.array([scianka, droga, float(poczatek), UA, gT, eb, *poziom]), ST, np.array(pompa if pompa else (-1., 0, 0, 0, 0, 0, 0), float), WT if WT is not None else np.zeros((31, 9, 41)), QT if QT is not None else np.zeros(61))
    k = np.r_[M @ x, M @ (1 - x), M @ C] + ser + prz
    a = hist[:nh]; lit = 46.07 / RHO_AA
    vol = lambda e, w: (e * 46.07 + w * 18.015) / 805.2          # l zimnego destylatu ok. 96,5%
    aa = np.maximum(a[:, 10] * lit, 1e-9)
    mg = a[:, 20:26] * MM[2:] * 1000 / aa[:, None]                # mg/l a.a. w zebranym sercu
    akt = a[:, 26:32] * MM[2:] * 1000 / np.maximum(a[:, 6:7] * lit, 1e-9)     # mg/l a.a. chwilowo w OLM
    return dict(lev=a[:, 38], Qw=a[:, 39], Qd=a[:, 40], Lb=a[:, 41], Wp=a[:, 42], rusz=a[:, 43], xB=a[:, 44], Vb=a[:, 45], t=a[:, 0] / 3600, faza=a[:, 1], Vg=a[:, 2], Vd=a[:, 3], Lk=a[:, 4], D=a[:, 5], xO=a[:, 6], xG=a[:, 7], TB=a[:, 8], T0=a[:, 9],
                serce=vol(a[:, 10], a[:, 11]), aa=aa, moc=x_abv(a[:, 10] / np.maximum(a[:, 10] + a[:, 11], 1e-12)), aa_prz=a[:, 12] * lit,
                obc=a[:, 13], Tcz=a[:, 14], TO=a[:, 15], ciecz=a[:, 16], aaB=a[:, 17] * lit, aaK=a[:, 18] * lit, VK=a[:, 19], mg=mg, akt=akt,
                fuz=mg[:, FUZ].sum(1), fuz_akt=akt[:, FUZ].sum(1), odz=(a[:, 10] + a[:, 12]) * lit / AA, bilans=np.abs(k / n0 - 1).max(), kod=kod, prof=prof,
                TY=TY, c0=c0, prz=prz, ser=ser, dom_ser=ser[2:] / n0[2:], dom_prz=prz[2:] / n0[2:], x=x, C=C, M=M, AA=AA)
