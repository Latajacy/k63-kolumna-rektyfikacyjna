# -*- coding: utf-8 -*-
"""Ile cieczy ze scianki zawraca pierscien zaleznie od najwiekszej szczeliny: pasek 3 x 1,5, drut fi 2 i obrecz z zabkami.
python tabela_szczeliny.py [liczba wariantow]      300 wariantow: ok. 3 minuty na 4 rdzeniach. Praca na 2,5 kW, ok. 159 ml/min cieczy."""
import os, sys
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
_T = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_T, os.path.join(_T, '..', '2_gotowanie')]      # wspolny model gotowania
import numpy as np, por, sk, drut, zbieranie as zz, mc63
zz.Q = 159. / 6e7
por.E = sk.E


def licz(a):
    q, w, z, h, bok, Dc, u, wariant = a
    return drut.eta((q, w, z, u, h, bok, Dc)) if wariant == 'drut' else por.eta(a)


if __name__ == '__main__':
    import multiprocessing as mp
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    q = mc63.losuj(n, 7); g = np.random.default_rng(8); w = g.uniform(.10, .45, n); z = np.exp(g.uniform(np.log(50), np.log(300), n))
    g2 = np.random.default_rng(9); g2.uniform(0, .3, n); h = g2.uniform(0, 1, n); bok = g2.uniform(0, 1, n); Dc = np.exp(g2.uniform(np.log(.8), np.log(2.7), n))
    pasek, zabki = np.array([por.powrot(x) for x in np.random.default_rng(10).uniform(size=(n, 4))]).T
    with mp.get_context('spawn').Pool() as p:
        for wariant, u in (('pasek', pasek), ('drut', pasek), ('zabki', zabki)):
            Y = np.array(p.map(licz, [({k: v[i] for k, v in q.items()}, w[i], z[i], h[i], bok[i], Dc[i], u[i], wariant) for i in range(n)], chunksize=5))[:, :, 1]
            for j, e in enumerate(sk.E):
                a, m, b = 100 * np.percentile(Y[:, j], [5, 50, 95]); print(f"{wariant:6s} szczelina {e:.2f} mm: zawraca {m:.0f}% ({a:.0f}-{b:.0f}%)", flush=True)
