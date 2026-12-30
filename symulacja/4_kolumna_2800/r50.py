"""K63 R5.0 i R5.1: dwa moduly 690 mm pod OLM, sito stozkowe na zlaczu. python r50.py [liczba wariantow]"""
import os, sys
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')          # bez tego procesy przeszkadzaja sobie nawzajem
_T = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_T] + [os.path.join(_T, '..', d) for d in ('2_gotowanie', '3_pierscienie')]
import numpy as np, k63_model as m
m.TAB = m.tablice(os.path.join(os.path.dirname(os.path.abspath(m.__file__)), 'tab.npz'))
PALCE = float(os.environ.get('K63_PALCE', 50.))                # W/K, cieplo z pary w palcach do cieczy w buforze (zalozone); 0 = jak w pierwszych wynikach R5.0
REG = ('TB84', 'T10+1', 'TB85', 'TOLM+0,15', 'pierwszy z TB84/T10')
def f(a):
    q, P, D, w, z, z12, sto, pie, kw = a; q = dict(q); fz = q.pop('fuz'); dTB = q.pop('dTB'); q['nbuf'] = int(q['nbuf']); q['P'] *= P/2000.; q['D0'] *= D/20.
    dom = dict(propanol=500*fz, izobutanol=1000*fz, izoamylowy=3000*fz)
    r = m.symuluj(scianka=w, droga=z, dom=dom, stozki=sto, pierscienie=pie, TBk=999, koniec=.95, czujnik='T10', dT=99., z12=z12, **{'UA': PALCE, **kw}, **q)
    s = (r['faza'] == 2) & (r['serce'] > .3); i0 = np.where(s)[0][0]
    def pierw(c): j = np.where(s & c)[0]; return j[0] if len(j) else len(r['t'])-1
    j = [pierw(r['TB'] >= 84+dTB), pierw(r['Tcz'] >= r['Tcz'][i0]+1.), pierw(r['TB'] >= 85+dTB), pierw(r['TO'] >= r['TO'][i0]+.15)]; j.append(min(j[0], j[1])); o = []
    for i in j: o += [r['serce'][i], r['t'][i], r['fuz'][i], r['moc'][i]]
    return o+[r['mg'][j[0]][1], r['mg'][j[0]][2], r['obc'].max()*q['Pzal']]
def losowe(n):
    import mc63, zbieranie as zz
    q = mc63.losuj(n, 7); g = np.random.default_rng(8); w = g.uniform(.10, .45, n); z = np.exp(g.uniform(np.log(50), np.log(300), n))
    g = np.random.default_rng(9); g.uniform(0, .3, n); h = g.uniform(0, 1, n); bok = g.uniform(0, 1, n); u = .05+.20*np.random.default_rng(12).uniform(size=n); zz.Q = 159/6e7
    return [{k: v[i] for k, v in q.items()} for i in range(n)], w, z, {e: [float(zz.zebrane(w[i], e, u[i], h[i], bok[i])) for i in range(n)] for e in (.10, .30)}
if __name__ == '__main__':
    import multiprocessing as mp
    from scipy.stats import norm
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    Q, w, z, C = losowe(n); W5 = dict(V_prz=.5, t_prz=100.)
    dwa = lambda e: (1350, 'gora', {'Z12': {675: e}}); trzy = lambda e: (1325, 'gora', {'Z12': {450: e, 875: e}})
    U = [('R4.9, 3 stozki, przedgon 0,3 l', lambda e: (1200, 'R49', None), .10, 2500, 20, {}), ('2 x 690', dwa, .10, 2500, 20, W5), ('3 x 460', trzy, .10, 2500, 20, W5), ('2 x 690', dwa, .10, 2500, 25, W5),
         ('2 x 690, szczelina 0,30', dwa, .30, 2500, 20, W5), ('2 x 690, sito i stozek z blachy', lambda e: dwa(1.), .10, 2500, 20, W5), ('2 x 690', dwa, .10, 2000, 20, W5), ('2 x 690', dwa, .10, 2200, 20, W5), ('2 x 690', dwa, .10, 2700, 20, W5)]
    if sys.argv[2:] == ['wysokosc']:   # jeden stozek w polowie zloza pod OLM, przedgon 0,3 l, bez ciepla palcow
        U = [('zloze %d mm' % h, lambda e, h=h: (h, 'gora', {'Z12': {25*round(h/50): 1.}}), .10, 2500, 20, {'UA': 0.}) for h in (900, 1200, 1350, 1500, 1800)]
    with mp.get_context('spawn').Pool() as p:
        for nm, mk, e, P, D, kw in U:
            Y = np.array(p.map(f, [(Q[i], P, D, w[i], z[i], *mk(C[e][i]), kw) for i in range(n)], chunksize=5)); print('\n%s, %d W, %d ml/min' % (nm, P, D))
            for k, rg in enumerate(REG):
                y = Y[:, 4*k:4*k+4]; print('  %-20s ryzyko %.0f%%, serce %.2f l, %.1f h' % (rg, 100*(y[:, 2] > 5).mean(), np.median(y[:, 0]), np.median(y[:, 1])))
            L = Y[:, 22]; zl = lambda F: 100*norm.cdf(np.log(F*L/2750)/.13).mean()
            print('  aldehyd %.1f, octan %.1f mg/l; zalanie %.1f%%, najgorsza granica przy sicie plaskim %.0f%%' % (np.median(Y[:, 20]), np.median(Y[:, 21]), zl(1), zl(1/.65)), flush=True)
