# Opcja do rozważenia: bufor K63 z pompą gazową

> **Policzona i narysowana, ale niezbudowana.** Pierwszą kolumnę zrób ze zwykłym buforem z [R5.1](../../R5.1).

Para w kominie grzeje ciecz w wąskiej szczelinie dookoła niego. Pęcherzyki pchają ciecz do góry i rurkami na środek sprężynek. Poziom w buforze powoli opada, więc na koniec zostaje w nim mniej alkoholu.

**Wynik.** Serca jest 6,7 l (6,0–7,4) zamiast 6,3 l w zwykłym buforze R5.1, przy tej samej czystości: ryzyko ponad 5 mg/l fuzli to 6% i 5%, czyli różnica w granicach szumu. Prawie tyle samo, 6,6 l, daje prostszy bufor 1,5 l bez pompy, z osłoną dna.

![Bufor z pompą, model 3D](K63_R51P_bufor.png)

![Rysunek z wymiarami](bufor_pompa_rysunek.png)

## Co zmieniono względem R5.1

| Część | R5.1 | Z pompą |
| --- | --- | --- |
| Wąsy | 2 sztuki | brak |
| Tuleja pompy | brak | rura 85 × 2, długość 227 mm |
| Szczelina | brak | 2,45 mm, trzymają ją 3 dystanse |
| Wlot do szczeliny | brak | 3 otwory Ø 2, co 120°, tuż nad dnem |
| Wylot | końce wąsów | 4 rurki Ø 10 × 1 przez komin, koniec 16 mm od osi |
| Dno | grzane parą z kotła | osłona z blachy 1 mm i 7 mm powietrza |
| Komin | długość 237 mm | długość 242 mm, 8 mm wystaje pod dno |
| Pojemność do przelewu | 2,8 l | 2,7 l |
| Wizjer | brak | okrągłe szkło w śrubunku DN50, pochylone o 20° |

Płaszcz, pokrywa, daszek, spust, kieszeń TB, sprężynki i wysokość bufora 304 mm są bez zmian. Cała kolumna ma nadal 2793 mm. Model 3D ma 174 części, 0 błędów i 0 kolizji (wersja z prostym OLM).

## Wizjer: czy pompa zasysa

![Widok przez wizjer](widok_przez_wizjer.png)

Wizjer patrzy z góry pod kątem 20°, nad krawędzią komina i pod daszkiem.

- **Widać:** wylot rurki po drugiej stronie, strumień spadający na sprężynki i ciecz przy tulei. Opadanie poziomu widać na pierwszych ok. 45 mm.
- **Nie widać:** samego zasysania. Otwory są przy dnie, a szczelinę zasłania tuleja.
- **Pompa pracuje,** gdy poziom jest już niżej niż rurki, a z rurek dalej leci, zwykle porcjami z pęcherzykami. Sam wypływ to za mało, bo pełny bufor też przelewa się przez rurki.
- **Pompa stanęła,** gdy z rurek nic nie leci, a poziom wraca do góry.

Według modelu poziom schodzi poniżej okna najczęściej po ok. pół godzinie. Potem widać już tylko, czy rurki leją.

Na tulei od strony okna zarysuj trzy kreski: 216, 200 i 185 mm od spodu bufora. Świeć latarką LED z zewnątrz przez szkło. Szkła nie zasłaniaj ociepleniem. Otwór wizjera jest cały ponad pełnym poziomem, więc ciecz nie stoi na szkle, a skropliny spływają z powrotem.

## Dlaczego takie wymiary

- **Szczelina 2,45 mm.** Między 2 a 4 mm serce zmienia się najwyżej o 0,04 l, a 1,5 mm wypada gorzej. Rura 85 × 2 jest z typowego szeregu rur spożywczych, tak jak 104 i 154. Dostępności i ceny nie sprawdzono.
- **Trzy małe otwory.** Przy 8 otworach Ø 6 pompa pracuje skokami co kilka minut, od ok. 10 do 300 ml/min. Otwory Ø 2 tłumią skoki. Dlatego dół tulei musi być przyspawany szczelnie: szpara 0,1 mm miałaby większe pole niż te otwory.
- **Rurki do środka.** Gdyby ciecz spływała po ściance komina, serca byłoby 5,7 l zamiast 6,7 l.
- **Osłona dna.** Bez niej para z kotła gotuje bufor także poza szczeliną i zabiera ok. 0,2–0,3 l serca. Blacha zatrzymuje pod dnem powietrze. Otworek Ø 2 wyrównuje ciśnienie i odprowadza skropliny. Nie zaślepiać go.
- **Gdy pompa nie ruszy,** te same rurki działają jak zwykły przelew z dna bufora. Serca jest wtedy ok. 6,4 l. Gdyby otwory się zatkały, ciecz przeleje się przez krawędź komina.

## Obliczenia

55 l nastawu 16%, 2500 W, odbiór 20 ml/min, 300 wariantów na układ. Koniec serca na pierwszym z sygnałów: TB 84°C albo T10 +1°C. Ocieplenie ok. 25–30 mm na całości, straty razem ok. 190 W.

| Układ | Serce | Ryzyko ponad 5 mg/l fuzli | Alkohol zostający w buforze | Czas, gdy komin wysycha |
| --- | --- | --- | --- | --- |
| R5.1, zwykły bufor | 6,3 l (5,5–7,1) | 5% | 1,0 l | 17% |
| R5.1 z osłoną dna | 6,4 l (5,6–7,1) | 5% | 1,0 l | 9% |
| **pompa 2,7 l** | **6,7 l (6,0–7,4)** | **6%** | **0,43 l** | **3%** |
| pompa, bufor 1,5 l | 6,7 l (6,0–7,4) | 6% | 0,24 l | 1% |
| bufor 1,5 l bez pompy, z osłoną dna | 6,6 l (5,9–7,3) | 6% | 0,54 l | 4% |
| pompa, ale ciecz po ściance komina | 5,7 l (4,5–6,7) | 8% | 0,5 l | 0% |

- **Czystość jest ta sama.** Różnice ryzyka o 1 punkt to szum losowania.
- **Szybszy odbiór nie pomaga.** Przy 25 ml/min pompa daje ok. 6,3 l i 12% ryzyka, przy 30 ml/min ok. 6,0 l i 15% (tylko 60 wariantów, więc z grubsza).
- **Ocieplenie** zmienia wynik z pompą tylko o ok. 0,02 l. Skraca grzanie i oszczędza prąd, ale do kolumny idzie więcej pary, więc zapas do zalania jest mniejszy.
- **Zalanie:** gdy pompa rusza, przez kilkanaście minut może być więcej pary. Na sekcji 2,5 kW zalanie wychodzi wtedy w ok. 20% wariantów. Gdy kolumna pluje, wyłączyć grzanie.
- **Praca na 2,0 kW** zmniejsza ryzyko zalania do ok. 1%, ale serca jest ok. 0,25 l mniej, a ryzyko fuzli rośnie z 5% do 9% (80 wariantów). Przełącznik 2 / 2,5 kW jest opisany na stronie 23 zeszytu. Przełączaj po wyłączeniu grzania.
- Dwa razy krótszy krok obliczeń zmienia pojedynczy wynik najwyżej o 0,11 l, a medianę o 0,05 l.

## Czy modelowi można ufać

Model porównano z trzema próbami opisanymi na forum homedistiller. Wymiary kominów z tych prób trzeba było założyć.

| Próba | Zmierzone | Model |
| --- | --- | --- |
| próba A, kocioł 99,2°C | poziom 1,4 l, bufor 82,0°C | najczęściej 0,8–1,3 l, 81–83°C |
| próba A, kocioł 94,5°C | poziom 2,7 l, bufor 79,5°C | ok. 1,5 l, 79,3°C |
| próba B, kocioł 90–97,5°C | bufor 79,0–80,8°C | 78,6–81,9°C |
| próba B, koniec | zostało 0,66 l | ok. 2,2 l |
| próba C, koniec | zostało 0,8 l | ok. 2,4 l |

Temperatury bufora w czasie serca zgadzają się dobrze, poziom z grubsza. Przy skrajnych założeniach o ruchu pęcherzy poziom wychodzi od 0,4 do 2 l. Na samym końcu gotowania model za wcześnie zatrzymuje pompę, a w próbie A pompa ruszyła później, niż liczy model. Tej części nie traktuj jako pewnej.

## Lista cięcia, tylko nowe części (304)

| Część | Materiał | Sztuk |
| --- | --- | --- |
| Tuleja | rura 85 × 2, 227 mm, równo ucięta | 1 |
| Pierścień górny | blacha 2 mm, Ø 81 / 76,2 | 1 |
| Komin | rura 76,1 × 1,5, 242 mm, 4 otwory Ø 10 z osią 220 mm od spodu bufora | 1 |
| Rurki pompy | rura 10 × 1, ok. 22 mm | 4 |
| Dystanse | pręt lub blacha 2,4 mm, 4 × 6 mm | 3 |
| Osłona dna | blacha 1 mm, krążek Ø 196 z otworem Ø 76,2 | 1 |
| Obrzeże osłony | pasek 1 × 7 mm, ok. 615 mm, zwinięty w obręcz Ø 196 | 1 |
| Wsporniki daszka | blacha 3 mm, ok. 7 × 48 mm | 3 |
| Króciec wizjera | króciec gwintowany DIN 11851 DN50 (rura 53 × 1,5), przycięty pod kątem 20° do płaszcza, oś na wysokości 251 mm, po stronie jednej z rurek | 1 |
| Wizjer | szkło borokrzemowe do DN50, 2 uszczelki (najlepiej PTFE), nakrętka rowkowa Ø 92 | 1 |

**Kolejność spawania:** rurki do komina i zeszlifować na zewnątrz na równo, komin do dna, dystanse, tuleja szczelnie do dna, pierścień górny, wsporniki i daszek (wsporniki poza polem widzenia wizjera), płaszcz z króćcami, pokrywa, na końcu osłona pod dnem. Przed zamknięciem pokrywą zrobić próbę wodną, bo potem do tulei nie ma dostępu.

## Dolne sitko

Sprężynki wsypuje się od spodu, przy odwróconym buforze. Sitko trzyma się tak samo jak w R5.1: ma trzy rowki, które po obrocie o 60° siadają na zaczepach. Samo się nie obróci, trzeba je najpierw unieść o 1,5 mm. Opis jest w [zeszycie](../../R5.1/dokumentacja/K63_R51_zeszyt_warsztatowy.pdf) na stronie 13.

## Pierwsza próba

1. **Zimna woda, przed przyspawaniem pokrywy.** Lać do bufora ok. 150 ml/min. Woda ma wychodzić równo z 4 rurek i kapać z ich końców, a nie wracać spodem na ściankę. Potem sprawdzić, czy 3 otwory puszczają wodę.
2. **Zwykły przebieg na 2,5 kW, z odbiorem.** Patrzeć przez wizjer. Najpierw poziom dochodzi do rurek i ciecz się przez nie przelewa. W ok. połowie wariantów pompa rusza zaraz po zagotowaniu. W pozostałych dopiero w czasie odbioru, gdy w kotle jest 92–95°C. Wtedy poziom spada, a rurki dalej leją. Samo gotowanie bez odbioru może pompy nie uruchomić. Sama woda w kotle i buforze też się do tej próby nie nadaje, bo nie ma różnicy temperatur.
3. **Jeśli pompa nie ruszy do 95°C w kotle,** niczego nie upuszczać. Spustu nie wolno otwierać, dopóki T0 i TB nie spadną poniżej 40°C. Rurki działają wtedy jak zwykły przelew, a serce kończy się na sygnałach T10 i TB. Dopiero po wyłączeniu grzania i ostygnięciu opróżnić bufor i sprawdzić, czy 3 otwory Ø 2 są drożne.
4. **W czasie serca** poziom powinien powoli opadać do ok. 45%, czyli poniżej okna. Jeśli wróci w okno, rurki przestaną lać albo skoczy TB, pompa stanęła i serce trzeba kończyć na sygnałach T10 i TB.

## Patent

Zasada pochodzi z Bufora 2020 Igora Szulmana, RU 2729618 C1. To patent rosyjski, [innych zgłoszeń Google Patents nie pokazuje](https://patents.google.com/patent/RU2729618C1/ru). To nie jest opinia prawna.

## Pliki

- `K63_R51P.FCStd`: cała kolumna z tym buforem, gotowy plik FreeCAD z kolorami. Ukryta grupa „Przekrój” pokazuje wnętrze: zaznacz ją i naciśnij spację.
- `K63_R51P_kompletna.py`: makro FreeCAD, które buduje ten model.
- `K63_R51P_bufor.step`: sam bufor do otwarcia w dowolnym programie 3D.
- `widok_przez_wizjer.png`: co widać przez wizjer, obraz z modelu.
- [Obliczenia](../../symulacja/5_bufor/WYNIKI.md).
