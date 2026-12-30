"""Ile serca zabiera cieplo z palcow parowych w buforze. python dogrzewacze.py [liczba wariantow]
Cieplo jest zalozone (0, 15, 50 i 80 W na stopien roznicy temperatur), nikt go nie zmierzyl."""
import os, sys
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
_T = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _T)
import numpy as np, r50
if __name__ == '__main__':
    import multiprocessing as mp
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    Q, w, z, C = r50.losowe(n); W5 = dict(V_prz=.5, t_prz=100.)
    R50 = lambda i: (1350, 'gora', {'Z12': {675: C[.10][i]}}); R49 = lambda i: (1200, 'R49', None)
    with mp.get_context('spawn').Pool() as p:
        for nm, uk, kw in (('R5.0', R50, W5), ('R4.9', R49, {})):
            for ua in (0., 15., 50., 80.) if nm == 'R5.0' else (0., 50.):
                Y = np.array(p.map(r50.f, [(Q[i], 2500, 20, w[i], z[i], *uk(i), dict(kw, UA=ua)) for i in range(n)], chunksize=5))
                print('\n%s, %d W/K' % (nm, ua))
                for k, rg in ((4, 'pierwszy z dwoch'), (0, 'TB 84'), (1, 'T10 +1'), (2, 'TB 85'), (3, 'TOLM +0,15')):
                    y = Y[:, 4*k:4*k+4]; s = lambda j: '%.2f (%.1f-%.1f)' % tuple(np.percentile(y[:, j], (50, 5, 95)))
                    print('  %-17s ryzyko %2.0f%%, serce %s l, czas %s h, moc %.1f%%' % (rg, 100*(y[:, 2] > 5).mean(), s(0), s(1), 100*np.median(y[:, 3]) if np.median(y[:, 3]) < 1 else np.median(y[:, 3])), flush=True)
                print('  aldehyd %.1f mg/l (ponad 5: %.0f%%), octan %.1f mg/l (ponad 13: %.0f%%)' % (np.median(Y[:, 20]), 100*(Y[:, 20] > 5).mean(), np.median(Y[:, 21]), 100*(Y[:, 21] > 13).mean()), flush=True)
