"""Sito stozkowe 3/0,5: przekroj otworow, spadek drutow, glebokosc."""
import math
oczko, drut, R, r = 3.0, 0.5, 30.25, 28.5
f = (oczko/(oczko+drut))**2 * (r/R)**2
print("spadek fali drutu [st]: %.1f" % math.degrees(math.atan(math.pi*drut/2/(oczko+drut))))
for kat in (0, 15, 25, 30, 35, 40, 45, 50):
    t = math.radians(kat)
    print("%2d st: otwory %.0f%%, najgorszy drut %.0f st, glebokosc %.0f mm" % (
        kat, 100*min(1, f/math.cos(t)),
        math.degrees(math.atan(math.tan(t)*math.cos(math.pi/4))), r*math.tan(t)))
