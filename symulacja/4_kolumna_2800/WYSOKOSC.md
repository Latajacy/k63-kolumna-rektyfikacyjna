# K63: od jakiej wysokości złoża dokładanie przestaje się opłacać

Grudzień 2026. **To obliczenia, a nie pomiary.** Wsad 55 l 16%, 2500 W.

**Wniosek.** Dla czystości serca pod OLM opłaca się dojść do ok. 150 cm. Powyżej zysk jest już mały. Dla samego czasu wystarcza 120–135 cm. Złoża nad OLM (30 cm) nie skracaj.

## Złoże pod OLM

| Wysokość pod OLM | Ryzyko ponad 5 mg/l fuzli, 20 ml/min | Najkrótszy odbiór serca, HETP 30 / 42 / 55 mm |
| --- | --- | --- |
| 90 cm | 38% | 5,3 / 5,8 / 7,6 h |
| **120 cm (R4.9)** | **16%** | **5,0 / 5,3 / 5,8 h** |
| 135 cm | 10% | 4,8 / 5,0 / 5,3 h |
| 150 cm | 5% | 4,8 / 4,9 / 5,2 h |
| 180 cm | 2% | 4,7 / 4,8 / 5,0 h |

- **Ryzyko** liczone dla stożków w głowicy, pod OLM i jednego w połowie złoża pod OLM, koniec serca przy TB 84°C, po 300 wariantów. Uwzględnia spływ po ściance. Dla projektu R5.0, który ma na złączu sito stożkowe zamiast stożka z blachy, ryzyko bez ciepła palców wynosiło 12%, a z tym ciepłem wynosi [8%](WYNIKI.md).
- **Bez ciepła palców.** Liczby na tej stronie powstały, zanim model zaczął liczyć ciepło, które palce parowe oddają cieczy w buforze. Nie liczyłem ich ponownie. Dla R5.0 i R4.9 to ciepło obniża ryzyko i ilość serca, więc tutaj jedno i drugie jest raczej zawyżone.
- **Czas** to najszybszy odbiór ok. 6,8 l, który przy danych nominalnych jeszcze mieści się w limicie fuzli. Nie ma w nim zapasu, więc służy do porównania wysokości, a nie do ustawiania odbioru. Policzony ze zbieraniem cieczy ze ścianki pierścieniami, a nie samymi stożkami.
- Ilość serca prawie nie zależy od wysokości: 6,9 l przy 90 cm i 6,6 l przy 180 cm.

## Limit wysokości

R4.9 ma 2653 mm. R5.0 ma 134 cm złoża pod OLM i 2793 mm przy nowym limicie 2800 mm. Złoże 150 cm dałoby ok. 2950 mm.

## Złoże nad OLM

To złoże nie zmienia ryzyka fuzli (16% przy 30 i przy 45 cm). Zatrzymuje za to przedgony.

| Nad OLM | Przedgon | Aldehyd octowy w sercu | Octan etylu w sercu |
| --- | --- | --- | --- |
| 15 cm | 0,3 l | 16,5 mg/l | 43 mg/l |
| **30 cm (R4.9 i R5.0)** | 0,3 l | **8,3 mg/l** | **27 mg/l** |
| 45 cm | 0,3 l | 4,1 mg/l | 17 mg/l |
| 60 cm | 0,3 l | 2,0 mg/l | 9 mg/l |
| 30 cm | 0,5 l przez 100 min | 3,5 mg/l | 11,7 mg/l |
| Granica | | 5 mg/l | 13 mg/l |

Wartości środkowe ze 100 wariantów przy 120 cm pod OLM. Ze spływem po ściance przedgony wychodzą gorzej, niż podawał wcześniejszy raport, który spływu nie liczył. Odebranie 0,5 l przedgonu zamiast 0,3 l sprowadza wartość środkową pod granicę, a serca zostaje 6,7 l. W 27% wariantów aldehyd, a w 36% octan nadal przekracza granicę. Skład przedgonów w nastawie jest założony, więc te liczby są mniej pewne niż fuzle.

Kod: czas i przedgony `python wysokosc.py`, ryzyko fuzli `python r50.py 300 wysokosc`.
