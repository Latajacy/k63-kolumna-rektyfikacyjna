# K63 R5.0: cały układ przy 2500 W

Grudzień 2026. **To obliczenia, a nie pomiary, nikt jeszcze tej kolumny nie zbudował.** Wsad 55 l 16%, odbiór 20 ml/min, przedgon 0,5 l przez 100 min, 300 wariantów z losowanymi założeniami. Spływ po ściance włączony.

**Układ.** Dwa moduły po 690 mm pod OLM (złoże 670 mm w każdym, razem 1340 mm), Z4 ze złożem 300 mm, wysokość 2793 mm. Na złączu Z1/Z2 samo sito stożkowe 50° ze szczeliną przy rurze do 0,10 mm. Stożki z blachy zostają pod głowicą i pod OLM.

**Wniosek.** Ryzyko fuzli spada z 16% w R4.9 do 12% i do 8%, jeśli kończysz serce na pierwszym z dwóch sygnałów. Serca jest 6,6 l w 8,1 h. Szansa zalania wynosi 6% przy 2500 W i 16% przy 2700 W, a sita stożkowe jej nie podnoszą.

## Serce i ryzyko fuzli

W nawiasach zakres, w którym mieści się 9 na 10 wariantów. Czas liczony od zagotowania.

| Koniec serca | Ryzyko ponad 5 mg/l fuzli | Serce | Czas |
| --- | --- | --- | --- |
| **TB 84°C albo T10 +1°C, co pierwsze** | **8%** | **6,4 l (5,6–7,2)** | **7,9 h (7,1–9,0)** |
| TB 84°C | 12% | 6,6 l (5,8–7,3) | 8,1 h (7,3–9,2) |
| T10 +1°C | 8% | 6,5 l (5,7–7,4) | 8,0 h (7,1–9,2) |
| TB 85°C | 17% | 6,9 l (6,0–7,6) | 8,3 h (7,5–9,4) |
| TOLM +0,15°C | 100% | 7,7 l (6,9–8,3) | 9,0 h (8,1–10,1) |

- **Moc serca:** 96,7% (96,3–97,0).
- **Napełnianie bufora:** 34 min (30–40) od zagotowania.
- **Ciecz pod OLM:** 158 ml/min (125–187).
- **Aldehyd octowy w sercu:** 3,8 mg/l, ponad granicę 5 mg/l w 34% wariantów.
- **Octan etylu w sercu:** 12,5 mg/l, ponad granicę 13 mg/l w 46% wariantów. Skład przedgonów w nastawie jest założony, więc te dwie liczby są niepewne.
- **T10:** 290 mm nad początkiem złoża Z1, tak jak w R4.9.

## Moc

| Moc | Ryzyko, TB 84°C | Ryzyko, pierwszy sygnał | Zalanie samego złoża | Zalanie z sitami, najgorzej | Gdyby sprężynki zatkały płaskie sito |
| --- | --- | --- | --- | --- | --- |
| 2000 W | 23% | 15% | 0,1% | 0,1% | 32% |
| 2200 W | 17% | 11% | 0,6% | 1% | 58% |
| **2500 W** | **12%** | **8%** | **6%** | **8%** | 86% |
| 2700 W | 9% | 7% | 16% | 19% | 95% |

- **Zalanie z sitami, najgorzej** zakłada, że sprężynki leżą w oczkach sit stożkowych i płaskich sit w kominie bufora. Sita w kominie mają Ø73, czyli ok. 98% przekroju rury, więc mogą zostać płaskie.
- **Ostatnia kolumna** dotyczy górnych płaskich sit, w Z4 i w wyższym module pod OLM. Dlatego muszą mieć pod sobą wolne miejsce, w projekcie 4 mm.

## Porównanie

| Układ, 2500 W | Ryzyko, TB 84°C | Ryzyko, pierwszy sygnał | Serce, TB 84°C | Czas |
| --- | --- | --- | --- | --- |
| R4.9, 120 cm złoża, trzy stożki, przedgon 0,3 l | 16% | 13% | 6,9 l | 7,7 h |
| 2 × 690, przedgon 0,3 l | 12% | 7% | 6,8 l | 7,7 h |
| **R5.0: 2 × 690, przedgon 0,5 l** | **12%** | **8%** | **6,6 l** | **8,1 h** |
| 3 × 460, przedgon 0,5 l | 9% | 7% | 6,6 l | 8,1 h |
| 2 × 690, szczelina sita 0,30 mm | 15% | 10% | 6,6 l | 8,2 h |
| 2 × 690, sito i stożek z blachy na złączu | 11% | 7% | 6,6 l | 8,1 h |
| 2 × 690, odbiór 25 ml/min | 20% | 14% | 6,5 l | 7,0 h |

- **Dwa moduły zamiast trzech.** Trzeci moduł daje 3 punkty procentowe tylko przy szczelnych sitach. Przy szczelinie 0,30 mm nie daje nic, a wymaga jednego złącza i dwóch sit więcej.
- **Stożek z blachy na złączu jest zbędny**, bo daje najwyżej 1 punkt, czyli tyle co szum losowania.

## Ciecz spadająca na sam środek

Z czubka sita ciecz spada w jedno miejsce, a nie na sześć punktów. Złoże traci na tym zwykle ok. 11 mm wysokości, najgorzej ok. 32 mm. Tabele tego nie zawierają. Dla ostrożności policzyłem układ krótszy o 50 mm: ryzyko przy TB 84°C rośnie z 12 do 15%, a przy pierwszym sygnale z 8 do 10%.

## Czego model nie obejmuje

- Spływ cieczy po drutach sita jest założony, a nie policzony w szczegółach. Można go sprawdzić bez grzania.
- Porywanie kropel i sprężynek, drgania i przechył kolumny.
- Dokładny opór sit i krzyżaków. Podane są tylko dwie granice zalania.
- Zmiany mocy grzałki w czasie, np. od wahań napięcia. Moc jest stała w każdym wariancie.
- Fermentacja: skład przedgonów i fuzli w nastawie jest założony.
- Pierścienie w złożu nie były liczone dla R5.0. Wcześniejsze liczby dotyczą 120 cm złoża.

## Jak powtórzyć

`python r50.py` liczy tabele mocy i porównanie, `python r50.py 300 wysokosc` wpływ wysokości złoża, `python sito.py` otwory i spadek drutów sita. Programy korzystają z modelu gotowania z folderów [2_gotowanie](../2_gotowanie) i [3_pierscienie](../3_pierscienie), więc pobierz cały folder `symulacja`.

Skąd wzięły się wymiary: [wysokość złoża](WYSOKOSC.md) i [sito stożkowe](SITO_STOZKOWE.md).
