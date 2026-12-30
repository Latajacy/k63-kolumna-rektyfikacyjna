# Pierścienie przyścienne K63: skuteczność zależnie od szczeliny

> **Tabele poniżej są zbyt optymistyczne, uwaga dopisana później.** Przyjęto w nich, że 0–30% zebranej cieczy zawija się pod pierścień i wraca na ściankę. Dokładniejsze obliczenie daje dla paska 16–59%, najczęściej 34%. Aktualne wartości, dla pracy na 2,5 kW, są na stronie 33 zeszytu:
>
> | Największa szczelina | Pasek zawraca | Drut zawraca |
> | --- | --- | --- |
> | 0,05 mm | 57% | 50% |
> | 0,10 mm | 48% | 34% |
> | 0,15 mm | 31% | 17% |
> | 0,20 mm | 17% | 11% |
> | 0,30 mm | 11% | 8% |
>
> Kod w tym folderze liczy jeszcze starsze wartości. Wniosek się nie zmienia: pierścień musi dolegać do rury. W obecnym projekcie pierścienie są tylko opcją do sprawdzenia.

**Wniosek.** Pierścień zbiera skutecznie tylko wtedy, gdy dobrze przylega do rury. Przy największej szczelinie do 0,1 mm skuteczność wychodzi ok. 60–70%. Pierścień luźny, jak w pierwszej wersji modelu CAD (0,15 mm luzu na stronę), daje ok. 14%, czyli prawie nic. W obecnym modelu, po włączeniu tej opcji, pierścienie dolegają do rury. To obliczenia, nie pomiar.

## Skuteczność zależnie od szczeliny

| Największa szczelina między pierścieniem a rurą | Skuteczność, najczęściej | Widełki | Ryzyko ponad 5 mg/l fuzli |
| --- | --- | --- | --- |
| 0,05 mm | 72% | 57–88% | 17% |
| 0,10 mm | 61% | 50–77% | 18% |
| 0,15 mm | 40% | 20–55% | 22% |
| 0,20 mm | 22% | 2–37% | 25% |
| 0,30 mm (luźny, oparty jedną stroną, jak w pierwszej wersji CAD) | 14% | 2–27% | 27% |
| bez pierścieni | | | 28% |

Te same 300 losowań co wcześniej (ziarna 7 i 8), trzy stożki i pięć pierścieni, koniec serca przy 84°C w buforze. Widełki obejmują 90% wariantów.

Tabela dotyczy paska 3 × 1,5 mm. Dla drutu Ø 2 mm wynik jest gorszy i mniej pewny:

| Największa szczelina | Drut zbiera | Ryzyko ponad 5 mg/l fuzli |
| --- | --- | --- |
| 0,05 mm | 65% | 17% |
| 0,10 mm | 44% | 21% |
| 0,15 mm | 22% | 25% |
| 0,20 mm | 14% | 26% |
| 0,30 mm | 11% | 28% |

## Dlaczego szczelina decyduje

Film cieczy na ściance ma ok. 0,07–0,10 mm grubości. Przepływ przez szczelinę rośnie z trzecią potęgą jej szerokości, więc 0,05 mm przepuszcza 3–9% cieczy, a 0,15 mm od 78% do całości. W pierwszej wersji modelu CAD pierścień Ø60,2 mm nie dotykał rury Ø60,5 mm.

Pasek 183 mm zwinięty na równe Ø61,5 mm powinien po włożeniu odstawać najwyżej o ok. 0,05 mm, w dwóch miejscach blisko przecięcia. To wynik dla idealnie okrągłego zwinięcia i idealnej rury. Ręczne zwinięcie będzie gorsze, dlatego trzeba to sprawdzić.

## Co wpływa jeszcze na wynik

- Przecięcie 2,35 mm przepuszcza ok. 1% cieczy.
- Część zebranej cieczy może zawinąć pod pierścień i wrócić na ściankę. Przyjąłem 0–30%, bo nie da się tego policzyć pewnie.
- Pierścień oddaje ciecz tylko 1,5–5 mm od ścianki, więc część szybko na nią wraca. Nawet przy idealnym zbieraniu skuteczność wychodzi zwykle ok. 88%, a nie 100%.

## Co zrobić przy pierwszej sztuce

1. Włóż pierścień do pustej rury i sprawdź dookoła szczelinomierzem 0,10 mm. Nie powinien wejść nigdzie.
2. Jeśli wchodzi, popraw okrągłość zwinięcia. Sam większy docisk nie wystarczy.
3. Potem próba z wodą, z pierścieniami i bez, kilka zasypów każdej wersji.

## Założenia

Moc 2 kW, ok. 155 ml/min cieczy w kolumnie, z tego 10–45% docelowo na ściance. Ciecz: etanol z wodą blisko 78°C, gęstość 749 kg/m³, lepkość 0,435 mPa·s. Szczelina wypełniona cieczą, przepływ laminarny pod własnym ciężarem, szerokość zmienna po obwodzie od zera do podanej wartości.

Obliczenia: `python sk.py` (tabela dla paska, ok. 4 minut na 4 rdzeniach), `python drut.py` (tabela dla drutu), `python kontakt.py` (przyleganie pierścienia). Pakiety są w `requirements.txt`.
