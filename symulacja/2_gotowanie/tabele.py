# -*- coding: utf-8 -*-
"""Tabele z raportu: splyw po sciance, stozki i pierscienie.
python tabele.py 300   (300 = liczba losowanych wariantow; na 4 rdzeniach ok. 10 minut, domyslnie 40)"""
import sys, multiprocessing as mp, numpy as np


def wariant(a):
    import pierscienie as p, scianka as s
    q, w, z = a
    return s.mc((q, w, z)), [p.f((q, w, z, v)) for v in range(1, 7)]


if __name__ == "__main__":
    import mc63
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    q = mc63.losuj(n, 7); g = np.random.default_rng(8); w = g.uniform(.10, .45, n); z = np.exp(g.uniform(np.log(50), np.log(300), n))
    with mp.get_context("spawn").Pool() as pula:
        r = pula.map(wariant, [({k: v[i] for k, v in q.items()}, w[i], z[i]) for i in range(n)])
    A = np.array([i[0] for i in r]); B = np.array([i[1] for i in r])
    print("uklad | serce do granicy 5 mg/l [l], mediana | ryzyko ponad 5 mg/l przy TB 84 C")
    for i, u in enumerate(["bez splywu po sciance", "bez stozkow", "dwa gorne stozki", "trzy stozki", "stozki co 300 mm"]):
        print(f"{u} | {np.median(A[:, i, 3]):.2f} | {100 * (A[:, i, 1] > 5).mean():.0f}%")
    for i, u in enumerate(["+ pierscienie co 200 mm, 50%", "+ co 200 mm, 80%", "+ co 100 mm, 50%", "+ co 100 mm, 80%", "2 gorne stozki + co 100 mm, 50%", "sprezynki 3,5 mm"]):
        print(f"{u} | {np.median(B[:, i, 2]):.2f} | {100 * (B[:, i, 1] > 5).mean():.0f}%")
