# -*- coding: utf-8 -*-
"""Przyklad: python uruchom.py   (wymaga: numpy scipy numba thermo)
Zmien liczby w wywolaniu m.symuluj(...), zeby sprawdzic swoj wariant."""
import os, numpy as np, k63_model as m
m.TAB = m.tablice(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tab.npz"))


def pokaz(opis, r):
    print(f"{opis:46s} serce {r['serce'][-1]:.2f} l, {r['t'][-1]:.1f} h od zagotowania, srednio {100 * r['moc'][-1]:.1f}%, "
          f"fuzle {r['fuz'][-1]:.2g} mg/l a.a., obciazenie {100 * r['obc'].max():.0f}% granicy zalania")


pokaz("2,5 kW, stozki, splyw 30% (obecny projekt)", m.symuluj(P=2500, scianka=.3, droga=100., stozki="R49"))
pokaz("2 kW, 20 ml/min, do 84 C w buforze", m.symuluj())
pokaz("to samo, HETP 40 mm", m.symuluj(HETP=40))
pokaz("25 ml/min", m.symuluj(D0=25))
pokaz("2,7 kW", m.symuluj(P=2700))
a = m.symuluj()
pokaz("bez bufora, ten sam odzysk alkoholu", m.symuluj(bufor=0, koniec=a["odz"][-1]))
pokaz("2 kW, splyw po sciance 30%, stozki z zeszytu", m.symuluj(scianka=.3, droga=100., stozki="R49"))
pokaz("2 kW, splyw po sciance 30%, bez stozkow", m.symuluj(scianka=.3, droga=100., stozki="brak"))
pokaz("jak w R4.9: 2200 W pary, staly strumien", m.symuluj(tryb=0, stara=True, V0=2200., phi=0.))
