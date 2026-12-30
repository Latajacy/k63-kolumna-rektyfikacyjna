"""K63: serce, czas i ryzyko fuzli, gdy cieplo dla bufora liczone jest osobno z dna, palcow i sciany komina,
oraz bufor z pompa gazowa. Kolumna dobrze ocieplona. python bufor.py [liczba wariantow] [nr ukladow po przecinku]"""
import os, sys, time
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
_T = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_T] + [os.path.join(_T, '..', d) for d in ('4_kolumna_2800', '2_gotowanie', '3_pierscienie')]
import numpy as np, r50, k63p as m, szczelina as sz
m.TAB = m.tablice(os.path.join(_T, '..', '2_gotowanie', 'tab.npz'))
DNO = np.pi/4*(.15**2-.0761**2); PALCE = 4*np.pi*.018*.205; KOMIN = np.pi*.0761*.025   # pola grzane para [m2]; komin na 25 mm wysokosci
OC = (105., 23., 20.)                                                                  # straty: kociol [W], zloze [W/m], bufor [W], ocieplenie ok. 25-30 mm
R51 = dict(stozki='gora', z12=1350, V_prz=.5, t_prz=100.); R49 = dict(stozki='R49', z12=1200, V_prz=.3, t_prz=60.)
POM = dict(pompa=1, F=0., d=.00245, otw=3, do=.002)
STD = dict(F=DNO, V=2.8); PAL = dict(F=DNO+PALCE, V=2.6)
U = [dict(n='R5.1, 2500 W', **STD), dict(n='R4.9, 2500 W, z palcami', w=R49, **PAL), dict(n='R4.9, 2500 W, bez palcow', w=R49, **STD), dict(n='R5.1, 2000 W', P=2000, **STD), dict(n='R5.1, 2200 W', P=2200, **STD), dict(n='R5.1, 2700 W', P=2700, **STD), dict(n='R5.1, 25 ml/min', D=25, **STD),
     dict(n='poprzednia R5.1, z palcami', **PAL), dict(n='R5.1 z oslona dna', F=0., V=2.8), dict(n='bufor 1,5 l bez pompy, z oslona dna', F=0., V=1.5),
     dict(n='pompa 2,7 l', V=2.7, **POM), dict(n='pompa 1,5 l', V=1.5, **POM), dict(n='pompa 2,7 l, ale ciecz po scianie komina', V=2.7, sciana=True, **POM), dict(n='R5.1, wsad 35 l', wsad=35., **STD)]
REG = ('pierwszy z TB84/T10', 'TB84', 'T10+1', 'TB85', 'TOLM+0,15')
def los(n):
    Q, w, z, C = r50.losowe(n); g = np.random.default_rng(21); c = np.exp(.5*g.normal(size=n)); Vd = g.uniform(.10, .35, n); C0 = g.uniform(1., 1.3, n); so = 1.15*np.exp(.3*g.normal(size=n)); on = g.uniform(4, 14, n)
    return [(Q[i], w[i], z[i], C[.10][i], c[i], Vd[i], C0[i], so[i], on[i]) for i in range(n)]
def bieg(a):
    (q, w, z, c10, c, Vd, C0, so, on), k = a; q = dict(q); fz = q.pop('fuz'); dTB = q.pop('dTB'); Pzal = q['Pzal']; q.pop('strata'); q['nbuf'] = 1; q['P'] *= k.get('P', 2500)/2000; q['D0'] *= k.get('D', 20)/20
    m.KOMIN_SCIANA = k.get('sciana', False); pp = k.get('pompa', 0); uk = k.get('w', R51)
    W = sz.tabela(k['d'], C0=C0, Vd=Vd, otw=k['otw'], do=k['do']) if pp else None
    r = m.symuluj(scianka=w, droga=z, dom=dict(propanol=500*fz, izobutanol=1000*fz, izoamylowy=3000*fz), pierscienie={'Z12': {675: c10}} if uk is R51 else None, TBk=999, koniec=.95, czujnik='T10', dT=99.,
                  bufor=k['V'], pompa=(pp, KOMIN, k['F'], 0., on, c, 0), WT=W, QT=sz.qsc(sz.DT), wsad=k.get('wsad', 55.), straty=tuple(x*so for x in OC), **uk, **q)
    s = (r['faza'] == 2) & (r['serce'] > .3); i0 = np.where(s)[0][0]; nr = np.arange(len(r['t'])); f = lambda c_: (np.where(s & c_)[0].tolist()+[len(nr)-1])[0]
    j = [f(r['TB'] >= 84+dTB), f(r['Tcz'] >= r['Tcz'][i0]+1), f(r['TB'] >= 85+dTB), f(r['TO'] >= r['TO'][i0]+.15)]; j = [min(j[:2])]+j; i = j[0]; h = (nr >= i0) & (nr <= i); o = []
    for x in j: o += [r['serce'][x], r['t'][x], r['fuz'][x], r['moc'][x]]
    return o+[r['aaB'][i], np.mean(r['Lb'][h] < 20) if h.any() else 0, r['lev'][i], r['mg'][i][1], r['mg'][i][2], r['obc'][nr <= i].max()*Pzal, r['serce'][f(r['fuz'] > 5.)], r['bilans'], r['t'][i0], np.median(r['Lk'][h]) if h.any() else 0]
if __name__ == '__main__':
    import multiprocessing as mp
    from scipy.stats import norm
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 300; kt = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else range(len(U)); v = los(n)
    with mp.get_context('spawn').Pool() as p:
        for nr in kt:
            k = U[nr]; t = time.time(); Y = np.array(p.map(bieg, [(x, k) for x in v], chunksize=4)); M = np.median(Y, 0); s = lambda j: '%.2f (%.1f-%.1f)' % (M[j], *np.percentile(Y[:, j], (5, 95)))
            print('\n%d. %s [%.0f s]' % (nr, k['n'], time.time()-t))
            for i, rg in enumerate(REG): print('  %-20s ryzyko %4.1f%%, serce %s l, czas %s h, moc %.1f%% (%.1f-%.1f)' % (rg, 100*(Y[:, 4*i+2] > 5).mean(), s(4*i), s(4*i+1), *(100*np.percentile(Y[:, 4*i+3], (50, 5, 95)))))
            zl = lambda F: 100*norm.cdf(np.log(F*Y[:, 25]/2750)/.13).mean()
            print('  serce do 5 mg/l %.2f l; alkohol w buforze %.2f l; komin suchy %.0f%% czasu; poziom na koncu %.0f%%; aldehyd %.1f mg/l (ponad 5: %.0f%%); octan %.1f mg/l (ponad 13: %.0f%%); zalanie %.1f%%, z sitami %.1f%%, zatkane plaskie sito %.0f%%; najwiekszy blad bilansu %.0e'
                  % (M[26], M[20], 100*Y[:, 21].mean(), 100*M[22], M[23], 100*(Y[:, 23] > 5).mean(), M[24], 100*(Y[:, 24] > 13).mean(), zl(1), zl(1/.98), zl(1/.65), Y[:, 27].max()), flush=True)
