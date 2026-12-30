# K63: ile ciepła bierze bufor i co z tego wynika

30 grudnia 2026. **To obliczenia, a nie pomiary, nikt jeszcze tej kolumny nie zbudował.** Wsad 55 l 16%, 2500 W, odbiór 20 ml/min, 300 wariantów z losowanymi założeniami, kolumna dobrze ocieplona (straty razem ok. 190 W).

**Wniosek.** Palce parowe przegrzewały bufor, dlatego w R5.1 już ich nie ma. Bez nich serca jest 6,3 l zamiast 5,5 l. Bufor z pompą gazową dałby 6,7 l i jest [opcją do rozważenia](../../opcje/bufor_z_pompa).

## Co się zmieniło w modelu

Wcześniej ciepło dla bufora było jedną założoną liczbą, 50 W na stopień. Teraz osobno liczone są dno, palce i ścianka komina, ze wzoru na wrzenie. Gdy bufor bierze za dużo ciepła, ciecz odparowuje, zamiast się przelewać, i sprężynki w kominie wysychają.

## R5.1 bez palców

W nawiasach zakres dla 9 na 10 wariantów. Czas od zagotowania.

| Koniec serca | Ryzyko ponad 5 mg/l fuzli | Serce | Czas |
| --- | --- | --- | --- |
| **TB 84°C albo T10 +1°C, co pierwsze** | **5%** | **6,3 l (5,5–7,1)** | **7,9 h (7,0–9,0)** |
| TB 84°C | 5% | 6,3 l (5,5–7,1) | 7,9 h (7,0–9,0) |
| T10 +1°C | 9% | 7,0 l (6,2–7,8) | 8,5 h (7,5–9,6) |
| TB 85°C | 6% | 6,5 l (5,8–7,2) | 8,1 h (7,2–9,2) |
| TOLM +0,15°C | 100% | 7,8 l (7,1–8,4) | 9,2 h (8,2–10,3) |

- **Moc serca:** 96,7% (96,3–97,0).
- **Aldehyd octowy:** 3,8 mg/l, ponad granicę 5 mg/l w 34% wariantów.
- **Octan etylu:** 12,6 mg/l, ponad granicę 13 mg/l w 47% wariantów. Skład przedgonów w nastawie jest założony.
- **Wsad 35 l:** 3,3 l serca (2,7–4,0) w 5,4 h.
- **Odbiór 25 ml/min:** 6,1 l w 6,7 h, ryzyko 11%.

## Moc

| Moc | Ryzyko | Serce | Zalanie złoża | Z sitami, najgorzej | Gdyby sprężynki zatkały płaskie sito |
| --- | --- | --- | --- | --- | --- |
| 2000 W | 11% | 6,1 l | 0,2% | 0,3% | 48% |
| 2200 W | 6% | 6,2 l | 1,4% | 2% | 74% |
| **2500 W** | **5%** | **6,3 l** | **10%** | **13%** | 94% |
| 2700 W | 3% | 6,3 l | 23% | 28% | 98% |

Zalanie jest częstsze niż w starszych wynikach (6–8% przy 2500 W), bo dobrze ocieplona kolumna dostaje więcej pary.

## Porównanie buforów

| Układ, 2500 W, pierwszy sygnał | Serce | Czas | Ryzyko | Alkohol zostający w buforze | Komin suchy |
| --- | --- | --- | --- | --- | --- |
| R5.1 z palcami, jak wcześniej | 5,5 l (3,9–6,5) | 7,2 h | 4% | 0,9 l | 54% czasu |
| **R5.1 bez palców** | **6,3 l (5,5–7,1)** | **7,9 h** | **5%** | **1,0 l** | **17%** |
| R5.1 bez palców, dno osłonięte przed parą | 6,4 l (5,6–7,1) | 8,0 h | 5% | 1,0 l | 9% |
| bufor 1,5 l, dno osłonięte, bez pompy | 6,6 l (5,9–7,3) | 8,2 h | 6% | 0,5 l | 4% |
| pompa gazowa, 2,7 l | 6,7 l (6,0–7,4) | 8,2 h | 6% | 0,4 l | 3% |
| pompa gazowa, 1,5 l | 6,7 l (6,0–7,4) | 8,2 h | 6% | 0,2 l | 1% |
| pompa, ale ciecz po ściance komina | 5,7 l (4,5–6,7) | 7,4 h | 8% | 0,5 l | 0% |
| R4.9 z palcami | 5,8 l (4,1–6,8) | 6,8 h | 8% | 0,9 l | 51% |
| R4.9 bez palców | 6,6 l (5,8–7,3) | 7,4 h | 8% | 1,0 l | 16% |

- **Różnice ryzyka o 1–2 punkty** to szum losowania.
- **R4.9 ma więcej serca niż R5.1**, bo odbiera mniej przedgonu, 0,3 l zamiast 0,5 l. Dlatego ma też znacznie więcej octanu etylu, zwykle ok. 29 mg/l.
- **Przy ruszaniu pompy** przez kilkanaście minut może być więcej pary. Zalanie wychodzi wtedy w 21% wariantów, więc do tego momentu lepiej grzać 2,2–2,3 kW.

## Czego nie wiadomo

- Wzór na wrzenie i ruch pęcherzy w szczelinie są z literatury. Mnożnik ciepła jest losowany, a nie zmierzony.
- Model pompy porównano z trzema próbami opisanymi na forum. Temperatury bufora zgadzają się dobrze, poziom cieczy z grubsza, a sam koniec gotowania słabo. Szczegóły są w [opisie bufora z pompą](../../opcje/bufor_z_pompa#czy-modelowi-można-ufać).
- Pozostałe ograniczenia są takie jak w [starszych wynikach](../4_kolumna_2800/WYNIKI.md#czego-model-nie-obejmuje).

## Jak powtórzyć

`python bufor.py 300` liczy wszystkie układy, a `python bufor.py 300 0,7` tylko wybrane numery. `python proby.py` porównuje pompę z próbami z forum, a `python szczelina.py` pokazuje, ile cieczy podnosi para. Model gotowania jest w `k63p.py`. Programy korzystają też z folderów 2, 3 i 4, więc pobierz cały folder `symulacja`.
