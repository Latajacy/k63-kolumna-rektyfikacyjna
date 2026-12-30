# -*- coding: utf-8 -*-
"""K63 R4.9: symulacja procesu okresowego z zamknietym bilansem etanolu, wody i fuzli.

Uklad: kociol - 200 mm zloza w kominie - bufor 2,58 l - 1200 mm zloza - OLM - 300 mm - glowica.
Polki teoretyczne, staly molowy strumien pary, pojemnosci cieczy stale OBJETOSCIOWO.
Rownowaga: zmodyfikowany UNIFAC (Dortmund), pakiet 'thermo'.
Transport niejawny w czasie, sklady w molach skladnikow, wiec bilans zamyka sie z konstrukcji.
Odbior serca reguluje sie tak, by sklad w OLM trzymal zadana moc (96,5% obj.).
Wymaga: numpy, scipy, thermo.  Uruchomienie: python K63_symulacja_R49.py
"""
import os
import numpy as np
from scipy.linalg import solve_banded
from scipy.optimize import brentq

NAZWY = ["ethanol", "water", "1-propanol", "2-methyl-1-propanol", "3-methyl-1-butanol"]
MM = np.array([46.07, 18.02, 60.10, 74.12, 88.15])
RHO_AA = 789.24                         # g/l, etanol 20 C


def tablica(plik="k5.npz"):
    if os.path.exists(plik):
        d = np.load(plik); return d["X"], d["K"], d["T"]
    from thermo.unifac import UNIFAC, DOUFSG, DOUFIP2016
    from thermo import Chemical
    ch = [Chemical(n) for n in NAZWY]
    g = [c.UNIFAC_Dortmund_groups for c in ch]; vp = [c.VaporPressure for c in ch]
    X = np.unique(np.r_[0, np.geomspace(1e-4, .02, 15), np.linspace(.02, .1, 17),
                        np.linspace(.1, .8, 36), np.linspace(.8, 1, 61)])
    K, Ts = [], []
    for x in X:
        z = np.full(5, 1e-8); z[0] = max(x, 1e-8); z[1] = max(1 - x, 1e-8); z /= z.sum()

        def f(T):
            gam = np.array(UNIFAC.from_subgroups(T=T, xs=list(z), chemgroups=g, version=1,
                           interaction_data=DOUFIP2016, subgroups=DOUFSG).gammas())
            return gam * np.array([v(T) for v in vp]) / 101325.
        T = brentq(lambda T: (f(T) * z).sum() - 1, 345, 380)
        K.append(f(T)); Ts.append(T - 273.15)
    np.savez(plik, X=X, K=np.array(K), T=np.array(Ts))
    return X, np.array(K), np.array(Ts)


XT, KT, TT = tablica()


def abv_x(v):                           # ulamek obj. (gestosc mieszaniny z tablic 20 C) -> molowy
    ab = [0, .10, .12, .14, .16, .20, .40, .60, .80, .90, .95, .96, .965, .97, 1]
    ro = [998.2, 984.7, 982.4, 980.2, 978.1, 973.6, 948.1, 909.1, 859.3, 829.2, 811.4, 807.4, 805.2, 803.1, 789.2]
    m = v * RHO_AA / np.interp(v, ab, ro)
    return (m / MM[0]) / (m / MM[0] + (1 - m) / MM[1])


def vm(x):                              # l/mol goracej cieczy; gestosc liniowo po ulamku masowym
    m = x * MM[0] / (x * MM[0] + (1 - x) * MM[1])
    return (x * MM[0] + (1 - x) * MM[1]) / (np.interp(m, [0, .345, .418, .95, 1], [.960, .872, .857, .745, .737]) * 1000)


def symuluj(wsad=55., abv=.16, moc=2200., hetp=55., bufor=2.58, dt=10., koniec=.95, kf=1.0,
            t_stab=1., przedgon=.300, tempo_p=5., cel=.965, zawart=.10, fuzle=(500., 1000., 3000.),
            tmax=16., Dmax=1e9):
    A = np.pi * .605 ** 2 / 4; Ak = np.pi * .731 ** 2 / 4       # dm2
    n3, n2 = round(300 / hetp), round(1200 / hetp); n1 = round(1400 / hetp) - n2
    # indeksy: 0 glowica, zloze Z4, OLM, zloze, bufor, komin, kociol
    cap = [.20] + [A * 3 / n3 * zawart] * n3 + [.035] + [A * 12 / n2 * zawart] * n2
    iO = n3 + 1
    iB = len(cap); cap += [bufor if bufor else .001] + [Ak * 2 / n1 * zawart] * n1 + [1e9]
    cap = np.array(cap); N = len(cap); iK = N - 1
    AA0 = wsad * abv * RHO_AA; e0 = AA0 / MM[0]
    x0 = abv_x(abv); w0 = e0 * (1 - x0) / x0
    n = np.zeros((N, 5)); n[iK] = np.r_[e0, w0, np.array(fuzle) * wsad * abv / 1000 / MM[2:]]
    zl = np.arange(N) != iK
    n[zl] = n[iK] / (e0 + w0) * 1e-3    # sucha kolumna: prawie pusta
    n0 = n.sum(0).copy()
    h = dt / 3600; t = 0.
    lat = 39.0e3                        # J/mol, etanol i woda sa zblizone molowo
    V = moc * 3600 / lat
    L = np.zeros(N); ser = np.zeros(5); prz = np.zeros(5); D = 0.; Dml = 0.; xs = abv_x(cel)
    lit = lambda q: q[0] * MM[0] / RHO_AA
    out = []; calka = 0.
    while t < tmax:
        x = n[:, 0] / (n[:, 0] + n[:, 1]); M = n.sum(1)
        K = np.stack([np.interp(x, XT, KT[:, j]) for j in range(5)], 1)
        K[:, 2:] *= kf
        K /= (K[:, :2] * n[:, :2]).sum(1, keepdims=True) / M[:, None]
        U = D = 0.
        faza = 0 if t < t_stab else 1 if lit(prz) < przedgon * cel else 2
        if faza == 1:
            U = tempo_p * 60 / 1000 / .0530     # l/h zimnego destylatu 96,5% -> mol/h
        elif faza == 2:
            bl = x[iO] - xs
            calka = np.clip(calka + 60. * bl * h * 60, 0., .4) if out and out[-1][1] == 2 else .06
            D = min(V * np.clip(calka + 12. * bl, 0., .4), Dmax * 60 / 1000 / .0530)
        # strumienie cieczy: najpierw dopelnic pojemnosc, reszta w dol
        v = np.array(M * vm(x)); wol = np.maximum(cap - v, 0) / vm(x) / h
        L[0] = max(V - U - wol[0], 0)
        Lin = np.empty(N); Lin[0] = V
        for i in range(1, N):
            Lin[i] = L[i - 1]
            L[i] = max(Lin[i] - (D if i == iO else 0) - wol[i], 0) if i < iK else 0
        dO = min(D, Lin[iO]) if faza == 2 else 0.
        wyp = L.copy(); wyp[0] += U; wyp[iO] += dO
        nn = np.empty_like(n)
        for j in range(5):
            vo = V * K[:, j]; vo = vo.copy(); vo[0] = 0
            a = np.zeros((3, N))        # niewiadome: sklad c=n/M (M stare)
            a[1] = M / h + wyp + vo; a[0, 1:] = -vo[1:]; a[2, :-1] = -L[:-1]
            c = solve_banded((1, 1), a, n[:, j] / h)
            nn[:, j] = c * M
            prz[j] += U * c[0] * h; ser[j] += dO * c[iO] * h
        n = nn
        # nadmiar objetosci splywa nizej (domyka bilans calkowity)
        for i in range(N - 1):
            xx = n[i, 0] / (n[i, 0] + n[i, 1]); vv = n[i].sum() * vm(xx)
            if vv > cap[i]:
                q = n[i] * (1 - cap[i] / vv); n[i] -= q; n[i + 1] += q
        t += h
        Dml = dO * x[iO] * MM[0] / RHO_AA / cel * 1000 / 60
        TB = np.interp(n[iB, 0] / n[iB, :2].sum(), XT, TT)
        Hl = lit(ser) / cel
        f = (ser[2:] * MM[2:]).sum() * 1000 / max(lit(ser), 1e-9)
        out.append((t, faza, Dml + (tempo_p if faza == 1 else 0), TB, Hl, (lit(ser) + lit(prz)) / (wsad * abv), f,
                    lit(n[iB]), lit(n[iK]), lit(n[zl].sum(0)) - lit(n[iB]),
                    n[iK, 1] * MM[1] / 998.2 + n[iK, 0] * MM[0] / RHO_AA,
                    x[iO], lit(prz)))
        if out[-1][5] >= koniec:
            break
    a = np.array(out); bil = (n.sum(0) + ser + prz) / n0 - 1
    return a, bil


KOL = "t faza D TB serce odebrane fuzle AAbufor AAkociol AAreszta Vkociol xOLM przedgon".split()


def wiersz(a, i):
    return " ".join(f"{k}={a[i, KOL.index(k)]:.3g}" for k in ("t", "D", "TB", "serce", "odebrane", "fuzle", "AAbufor", "AAkociol", "AAreszta", "Vkociol"))


def przy_TB(a, T):
    k = np.where((a[:, 1] == 2) & (a[:, 3] >= T) & (a[:, 4] > .5))[0]
    return k[0] if len(k) else -1


if __name__ == "__main__":
    # Dmax = nastawione tempo serca [ml/min]; koniec serca, gdy bufor (TB) ma 83-84 st. C
    for opis, p in (("podstawowy, 20 ml/min", {}), ("15 ml/min", {"Dmax": 15}), ("24 ml/min", {"Dmax": 24}),
                    ("ciecz na zlozu 5%", {"zawart": .05}), ("ciecz na zlozu 15%", {"zawart": .15}),
                    ("lotnosc fuzli +20%", {"kf": 1.2}), ("wsad 35 l", {"wsad": 35})):
        a, b = symuluj(**{"Dmax": 20, "koniec": .85, **p})
        print(opis, "| blad bilansu %.0e" % abs(b).max())
        for T in (83, 84):
            print("   TB", T, wiersz(a, przy_TB(a, T)))
