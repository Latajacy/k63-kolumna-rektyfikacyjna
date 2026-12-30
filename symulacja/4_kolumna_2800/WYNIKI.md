# K63: cały układ przy 2500 W, starsze wyniki

> **Aktualne liczby dla R5.1 są w [5_bufor](../5_bufor/WYNIKI.md): 6,3 l serca, 7,9 h, ryzyko 5%.** Ta strona dotyczy wersji z palcami parowymi, których w R5.1 już nie ma, i zakłada stałe 50 W na stopień. Dokładniejszy model daje dla niej 5,5 l, więc 6,2 l poniżej było zawyżone. Strona zostaje, bo pokazuje, jak wybrano złoże i sita. Do tego służą porównania układów, a nie pojedyncze liczby.

Grudzień 2026. **To obliczenia, a nie pomiary, nikt jeszcze tej kolumny nie zbudował.** Wsad 55 l 16%, odbiór 20 ml/min, przedgon 0,5 l przez 100 min, 300 wariantów z losowanymi założeniami. Spływ po ściance włączony.

**Układ.** Dwa moduły po 690 mm pod OLM (złoże 670 mm w każdym, razem 1340 mm), Z4 ze złożem 300 mm, wysokość 2793 mm. Na złączu Z1/Z2 samo sito stożkowe 50° ze szczeliną przy rurze do 0,10 mm. Stożek z blachy zostaje pod głowicą, a pod OLM ciecz kieruje na sprężynki dół komina z sześcioma ząbkami.

**Dotyczy też R5.0.** Złoże, bufor i moc są takie same. Większe jeziorko w OLM zmienia ilość serca o ok. 0,02 l. Czy nowy, węższy OLM się nie zaleje, jest w [osobnym opisie](OLM_63.md).

**Wniosek.** Serca jest ok. 6,2 l w 7,8 h, jeśli kończysz na pierwszym z dwóch sygnałów. Ryzyko fuzli wynosi 7%, a w R4.9 12%. Szansa zalania wynosi 6% przy 2500 W i 16% przy 2700 W, a sita stożkowe jej nie podnoszą.

**Poprawka.** Wcześniej było tu 6,4 l serca, bo model nie liczył ciepła, które para oddaje cieczy w buforze przez palce parowe. Teraz to liczy, dlatego serca jest mniej. [Szczegóły niżej](#ciepło-palców-w-buforze).

## Serce i ryzyko fuzli

W nawiasach zakres, w którym mieści się 9 na 10 wariantów. Czas liczony od zagotowania.

| Koniec serca | Ryzyko ponad 5 mg/l fuzli | Serce | Czas |
| --- | --- | --- | --- |
| **TB 84°C albo T10 +1°C, co pierwsze** | **7%** | **6,2 l (5,4–6,9)** | **7,8 h (6,9–8,8)** |
| TB 84°C | 8% | 6,2 l (5,4–6,9) | 7,8 h (7,0–8,8) |
| T10 +1°C | 10% | 6,7 l (5,9–7,6) | 8,2 h (7,3–9,4) |
| TB 85°C | 9% | 6,4 l (5,7–7,1) | 8,0 h (7,2–9,0) |
| TOLM +0,15°C | 100% | 7,8 l (7,0–8,3) | 9,1 h (8,2–10,3) |

- **Moc serca:** 96,7% (96,3–97,0).
- **Napełnianie bufora:** 34 min (30–40) od zagotowania.
- **Ciecz pod OLM:** 158 ml/min (125–187).
- **Aldehyd octowy w sercu:** 3,9 mg/l, ponad granicę 5 mg/l w 36% wariantów.
- **Octan etylu w sercu:** 12,6 mg/l, ponad granicę 13 mg/l w 47% wariantów. Skład przedgonów w nastawie jest założony, więc te dwie liczby są niepewne.
- **T10:** 290 mm nad początkiem złoża Z1, tak jak w R4.9.

## Ciepło palców w buforze

Palce parowe grzeją ciecz w buforze, więc bufor szybciej dochodzi do 84°C i serce kończy się wcześniej. Czystości to nie psuje. Ile ciepła przechodzi, nikt nie zmierzył, dlatego policzyłem cztery wartości. Pozostałe tabele przyjmują 50 W na stopień.

| Ciepło z palców | Serce, pierwszy sygnał | Czas | Ryzyko |
| --- | --- | --- | --- |
| R5.1, 0 W/K, jak wcześniej | 6,4 l (5,6–7,2) | 7,9 h | 8% |
| R5.1, 15 W/K | 6,3 l (5,6–7,1) | 7,9 h | 8% |
| **R5.1, 50 W/K** | **6,2 l (5,4–6,9)** | **7,8 h** | **7%** |
| R5.1, 80 W/K | 5,8 l (5,0–6,6) | 7,5 h | 7% |
| R4.9, 0 W/K, jak wcześniej | 6,7 l (5,9–7,5) | 7,5 h | 13% |
| R4.9, 50 W/K | 6,4 l (5,7–7,2) | 7,3 h | 12% |

Na 200 wariantach R5.1 daje 6,1 l przy 50 W/K. Różnica to szum losowania.

## Moc

| Moc | Ryzyko, TB 84°C | Ryzyko, pierwszy sygnał | Zalanie samego złoża | Zalanie z sitami, najgorzej | Gdyby sprężynki zatkały płaskie sito |
| --- | --- | --- | --- | --- | --- |
| 2000 W | 16% | 16% | 0,1% | 0,1% | 32% |
| 2200 W | 12% | 11% | 0,6% | 1% | 58% |
| **2500 W** | **8%** | **7%** | **6%** | **8%** | 86% |
| 2700 W | 6% | 6% | 16% | 19% | 95% |

- **Zalanie z sitami, najgorzej** zakłada, że sprężynki leżą w oczkach sit stożkowych i płaskich sit w kominie bufora. Sita w kominie mają Ø73, czyli ok. 98% przekroju rury, więc mogą zostać płaskie.
- **Ostatnia kolumna** dotyczy górnych płaskich sit, w Z4 i w wyższym module pod OLM. Dlatego muszą mieć pod sobą wolne miejsce, w projekcie 4 mm.

## Porównanie

| Układ, 2500 W | Ryzyko, TB 84°C | Ryzyko, pierwszy sygnał | Serce, TB 84°C | Czas |
| --- | --- | --- | --- | --- |
| R4.9, 120 cm złoża, trzy stożki, przedgon 0,3 l | 13% | 12% | 6,4 l | 7,4 h |
| 2 × 690, przedgon 0,3 l | 8% | 7% | 6,4 l | 7,3 h |
| **R5.1: 2 × 690, przedgon 0,5 l** | **8%** | **7%** | **6,2 l** | **7,8 h** |
| 3 × 460, przedgon 0,5 l | 6% | 6% | 6,2 l | 7,8 h |
| 2 × 690, szczelina sita 0,30 mm | 10% | 10% | 6,2 l | 7,8 h |
| 2 × 690, sito i stożek z blachy na złączu | 7% | 7% | 6,2 l | 7,8 h |
| 2 × 690, odbiór 25 ml/min | 16% | 15% | 6,0 l | 6,7 h |

- **Dwa moduły zamiast trzech.** Trzeci moduł daje najwyżej 2 punkty procentowe, czyli tyle co szum losowania, a wymaga jednego złącza i dwóch sit więcej.
- **Stożek z blachy na złączu jest zbędny**, bo daje najwyżej 1 punkt, czyli tyle co szum losowania.

## Ciecz spadająca na sam środek

Z czubka sita ciecz spada w jedno miejsce, a nie na sześć punktów. Złoże traci na tym zwykle ok. 11 mm wysokości, najgorzej ok. 32 mm. Tabele tego nie zawierają. Dla ostrożności policzyłem układ krótszy o 50 mm: ryzyko przy TB 84°C rośnie z 8 do 10%, a przy pierwszym sygnale z 7 do 9%.

## Czego model nie obejmuje

- Spływ cieczy po drutach sita jest założony, a nie policzony w szczegółach. Można go sprawdzić bez grzania.
- Porywanie kropel i sprężynek, drgania i przechył kolumny.
- Dokładny opór sit i krzyżaków. Podane są tylko dwie granice zalania.
- Prawdziwe przenikanie ciepła przez palce i komin bufora. Jest założone.
- Zmiany mocy grzałki w czasie, np. od wahań napięcia. Moc jest stała w każdym wariancie.
- Fermentacja: skład przedgonów i fuzli w nastawie jest założony.
- Pierścienie w złożu nie były liczone dla R5.1. Wcześniejsze liczby dotyczą 120 cm złoża.

## Jak powtórzyć

`python r50.py` liczy tabele mocy i porównanie, `python dogrzewacze.py` zakresy i wpływ ciepła palców, `python r50.py 300 wysokosc` wpływ wysokości złoża, `python sito.py` otwory i spadek drutów sita, `python olm63.py` przepływ pary w OLM. Programy korzystają z modelu gotowania z folderów [2_gotowanie](../2_gotowanie) i [3_pierscienie](../3_pierscienie), więc pobierz cały folder `symulacja`.

Skąd wzięły się wymiary: [wysokość złoża](WYSOKOSC.md), [sito stożkowe](SITO_STOZKOWE.md) i [OLM](OLM_63.md).
