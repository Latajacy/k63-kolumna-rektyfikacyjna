# Pomysł do sprawdzenia: wkład z knotem zwijany z siatki

> [!WARNING]
> **To są tylko obliczenia.** Nikt jeszcze tego wkładu nie zbudował ani nie zmierzył. Kolumnę [R5.1](../../R5.1) zrób na sprężynkach.

Wkład zastępuje sprężynki. To krążki zwinięte z dwóch pasków drobnej siatki, gładkiego i karbowanego, ustawione w rurze jeden na drugim. Para idzie w górę prostymi kanałami. Ciecz spływa **wewnątrz siatki**, jak w knocie, **i w narożnikach kanałów**, gdzie trzymają ją siły kapilarne. Środek kanału zostaje wolny dla pary, więc kanały mogą być węższe.

W obliczeniach dla rury 60 mm i 2,5 kW jedna półka teoretyczna ma **20–24 mm**, a gdy ciecz słabo miesza się w siatce, ok. 33 mm. Sprężynki ok. 4 mm mają 34–41 mm. Zapas do zalania jest niepewny: [próg wychodzi 2,5–3,6 kW](#zalewanie). Skrót jest też na stronie 40 [zeszytu warsztatowego](../../R5.1/dokumentacja/K63_R51_zeszyt_warsztatowy.pdf).

Opis jest publiczny po to, żeby każdy mógł z pomysłu skorzystać. Autor: Latajacy, 31 grudnia 2026. Licencja: [CC BY 4.0](../../LICENSE).

![Zwijanie, gotowy krążek, stos w rurze i droga pary oraz cieczy](wklad_budowa.jpg)

*Strzałki pokazują tylko kierunki, a nie wynik obliczeń przepływu.*

## Wymiary jednego krążka

| | |
|---|---|
| Wysokość | 50 mm |
| Średnica w modelu | 59,9 mm, do rury 60 mm w środku |
| Siatka | nierdzewna 304 lub 316L, tkana, splot płócienny |
| Drut i oczko | drut 0,15 mm, oczko ok. 0,2 mm, czyli ok. 72 oczka na cal |
| Grubość siatki | ok. 0,3 mm, jedna warstwa |
| Pasek gładki | 50 mm × ok. 1,45 m |
| Pasek na falę | 50 mm × ok. 1,6 m, mierzony przed karbowaniem |
| Fala | sinusoida, 2 mm wysokości razem z siatką, 4 mm długości, grzbiety równoległe do osi krążka |
| Środek | 5 ciasnych zwojów samego gładkiego paska na trzpieniu 2,5 mm |
| Zwoje z falą | 12,5 |
| Kanały | ok. 570, prawie trójkątne, średnica hydrauliczna ok. 1,4 mm |
| Siatka w przekroju | ok. 36% |

Na 134 cm złoża idzie 27 krążków, czyli ok. 39 m paska gładkiego i 43 m paska na falę.

**Rura kolumny K63 ma w środku ok. 60,5 mm, a nie 60.** Wtedy dowiń na zewnątrz jeszcze jeden gładki zwój, który dodaje ok. 0,6 mm średnicy. Zawsze mierz własną rurę.

## Jak go zrobić

1. **Potnij siatkę** na paski 50 mm, równo z drutem. Jedne druty mają iść wzdłuż osi krążka, bo wzdłuż nich spływa ciecz. Odtłuść paski.
2. **Zrób falę.** Przepuść pasek między dwiema jednakowymi zębatkami walcowymi o module 1,25 i szerokości co najmniej 50 mm. Podziałka takiej zębatki to 3,93 mm. Osie rozsuń o ok. 1 mm ponad normalny rozstaw, żeby siatka zmieściła się między zębami. Z geometrii wychodzi wtedy fala o wysokości 2,0–2,1 mm. Rozstaw dobierz na próbce, bo siatka trochę odsprężynuje.
3. **Zwiń środek.** Na trzpień 2,5 mm nawiń 5 ciasnych zwojów gładkiego paska.
4. **Dołóż pasek z falą** i zwijaj oba razem, bez luzu, ale tak, żeby nie zgnieść fali.
5. **Na pierwszym i ostatnim zwoju wysokość fali ma się płynnie zmieniać**, na pierwszym rosnąć od zera, a na ostatnim maleć do zera. Bez tego krążek nie będzie okrągły i nie dolegnie do rury. Falę zmniejsza się przez rozsunięcie zębatek.
6. **Zakończ gładkim zwojem** i złap koniec paska kilkoma małymi zgrzewami.
7. **Wyrównaj obie czołowe powierzchnie.** Mają być płaskie i bez zadziorów, bo przez nie ciecz przechodzi do następnego krążka.

## Jak go ułożyć w rurze

- **Co drugi krążek odwróć do góry dnem.** Jego zwoje biegną wtedy w drugą stronę, więc krawędzie siatek dwóch sąsiednich krążków krzyżują się i stykają. Tymi stykami ciecz przechodzi w dół, a para przy okazji dzieli się na nowe kanały.
- **Krążki muszą się naprawdę stykać.** W modelu opiera się na sobie ok. 38% siatki. Ze zgrubnego wzoru wynika, że przy 2,5 kW wystarczy, by naprawdę działała ok. jedna czwarta tych styków. Nikt tego nie zmierzył.
- **Krążek ma wchodzić w rurę z lekkim wciskiem.** To najważniejszy wymiar całego wkładu, co widać w tabeli niżej.
- **Ciecz na pierwszy krążek podaj równo na cały przekrój.**

**W kolumnie K63 trzeba jeszcze zaprojektować dwie rzeczy:** płaskie podparcie krążków zamiast sit stożkowych i miejsce na sondę T10, która w module Z1 (300 mm od dołu) wchodzi w krążek. W kominie bufora (Ø 73) zostają sprężynki.

## Dlaczego to ma działać

- **Ciecz w siatce.** Siatka z drutu 0,15 mm trzyma ciecz siłami kapilarnymi i przepuszcza ją w dół. Przy 2,5 kW płynie nią w obliczeniach ok. jedna trzecia cieczy. Reszta spływa wąskimi strużkami w narożnikach, tam gdzie fala dotyka gładkiego paska. Strużki mają łuk o promieniu ok. 0,2 mm, a para ma dla siebie ponad 90% kanału.
- **Wąskie kanały.** Im węższy kanał, tym bliżej para ma do cieczy. Jest za to bliżej zalania, co widać w [tabeli zalewania](#zalewanie).
- **Mieszanie co 50 mm.** Kanały nigdy nie są równe. Na każdym złączu strugi pary i cieczy dzielą się od nowa, więc różnice się wyrównują.
- **Nie ubija się.** Sprężynki układają się za każdym razem inaczej i z czasem osiadają, a wtedy kolumna zalewa się przy mniejszej mocy. W jednym amatorskim teście te same sprężynki zalewały się przy 2850 W zasypane luzem i przy 2550 W po opukaniu rury, czyli przy mocy niższej o ok. 10%. Krążki mają stały kształt, więc wkład powinien pracować tak samo za każdym razem, także po wyjęciu, umyciu i ponownym włożeniu. To przewidywanie, a nie pomiar. Przy wkładaniu trzeba uważać, żeby nie pognieść krawędzi.

## Trzy sposoby wykonania

![Porównanie rulonu, pakietu pasków i plastra miodu](wklady_porownanie.png)

1. **Rulon.** Opisany wyżej. Najmniej pracy.
2. **Pakiet prostych pasków.** Na przemian pasek gładki i pasek z falą trapezową (2,3 mm wysokości, 4,6 mm długości, boki pod kątem 70°). Razem 45 pasków, każdy docięty do innej długości, tak żeby złożyły się w koło. Całość ściska opaska z tej samej siatki. Na krążek idzie ok. 1,05 m pasków gładkich i 1,7 m pasków na falę.
3. **Plaster miodu.** Same paski z falą trapezową, bez gładkich: 1,3 mm wysokości, 3,8 mm długości, boki pod kątem 60°, płaskie odcinki 1,33 mm. Układa się je grzbiet do grzbietu, co drugi przesunięty o pół fali, i zgrzewa na stykach. Powstają sześciokąty 2 mm. Potrzeba 46 pasków, razem ok. 2,75 m, i ok. 540 zgrzewów na krążek.

## Wyniki

Rura 60 mm, stos krążków 1,35 m, moc 2,5 kW, cała ciecz zawracana, szczyt kolumny (ok. 96,5%). Liczby to wysokość półki teoretycznej w mm, im mniej, tym lepiej.

| Wykonanie | Staranny | Średni | Słabe mieszanie | 10% kanałów zatkanych | Szczelina 0,05 mm | Szczelina 0,07 mm | Szczelina 0,1 mm |
|---|---|---|---|---|---|---|---|
| Rulon, fala 2 × 4 mm | 20 | 24 | 33 | 24 | 22 | 28 | 59 |
| Pakiet pasków, trapez 2,3 × 4,6 mm | 20 | 25 | 34 | 26 | 24 | 31 | 63 |
| Plaster miodu, kanał 2 mm | 18 | 23 | 32 | 23 | 21 | 28 | 62 |

- **Staranny:** kanały różnią się o ok. 3%, ciecz dzieli się prawie równo.
- **Średni:** kanały różnią się o ok. 10%, ciecz o ok. 30%.
- **Słabe mieszanie:** ciecz miesza się w siatce dziesięć razy słabiej, niż daje wzór.
- **Szczelina:** odstęp między krążkiem a rurą na całym obwodzie, cały wypełniony cieczą, która nie wraca do siatki. To najgorszy przypadek.

**Szczelina decyduje o wszystkim.** Przepływ rośnie z trzecią potęgą jej szerokości. Przy 0,05 mm po rurze spływa ok. 1% cieczy i to prawie nie szkodzi. Przy 0,1 mm spływa ok. 8% i wkład może wypaść gorzej niż sprężynki.

Inne wymiary, które też policzono:

| Kształt | Średnica hydrauliczna kanału | Półka, staranny | Półka, słabe mieszanie |
|---|---|---|---|
| Pakiet pasków, trapez 2 × 4 mm | 1,61 mm | 18 mm | 32 mm |
| Rulon, fala 2,3 × 4,6 mm | 1,67 mm | 23 mm | 37 mm |
| Rulon, fala 2,6 × 5,2 mm | 1,92 mm | 28 mm | 42 mm |
| Rulon, fala 3 × 5 mm | 2,11 mm | 32 mm | 45 mm |
| Rulon, trapez 2,3 × 4,6 mm | 1,94 mm | 26 mm | 44 mm |
| Rulon, trapez 2,6 × 5,2 mm | 2,23 mm | 31 mm | 49 mm |
| Rulon, trapez 2,4 × 4,8 mm, drut 0,2 mm | 1,98 mm | 28 mm | 54 mm |

Wymiary fali to wysokość × długość. Drut ma 0,15 mm, chyba że podano inaczej.

Podniesienie fali pogarsza wynik, bo kanały robią się większe, ale odsuwa zalanie. Fali niższej niż 2 mm nie liczono. Pewnie dałaby lepszy wynik, ale trudniej ją zrobić i łatwiej zatkać.

## Zalewanie

**Z obliczeń rulon zaczyna się zalewać gdzieś między 2,5 a 3,6 kW, więc przy 2,5 kW pewnego zapasu nie ma.** Zacznij próby od ok. 2 kW i powoli zwiększaj moc.

| Wykonanie i siatka (oczko / drut) | Próg ostrożny | Próg, gdy ciecz trzyma się siatki i narożników | Półka: staranny, średni | Półka: słabe mieszanie |
|---|---|---|---|---|
| Rulon, siatka z projektu 0,20 / 0,15 | 2,5 kW | 3,6 kW | 20–24 mm | 33 mm |
| Rulon, siatka 0,25 / 0,16 | 2,4 kW | 3,5 kW | 19–24 mm | 34 mm |
| Rulon, siatka 0,25 / 0,20 | 2,1 kW | 3,0 kW | 20–26 mm | 38 mm |
| Rulon, siatka 0,20 / 0,125 | 2,7 kW | 3,9 kW | 19–24 mm | 31 mm |
| Rulon, fala 2,3 × 4,6 mm, siatka 0,20 / 0,15 | 2,8 kW | 4,1 kW | 23–27 mm | 37 mm |
| Pakiet pasków 2,3 × 4,6 mm, siatka 0,20 / 0,15 | 3,0 kW | 4,4 kW | 20–25 mm | 34 mm |
| Plaster miodu 2 mm, siatka 0,20 / 0,15 | 3,1 kW | 4,4 kW | 18–23 mm | 32 mm |

- **Próg ostrożny** zakłada, że cała ciecz płynie po ściankach kanałów, **drugi próg**, że cała trzyma się siatki i narożników. Oba pochodzą ze wzoru Wallisa ze stałą 0,725. Wzór zrobiono dla szerszych rur, więc to przybliżenie.
- **Najpierw zalewają się końce krążków i złącza, a nie siatka.** Tam ciecz może zawisnąć i zamknąć kanał. W pomiarach prostych kanałów 2,9 i 4,1 mm ([streszczenie](https://data.zhenzhi.com/details/1/895455672)) próg obniżały słaby odpływ na dole i mniejsze kanały, a sekcje przesunięte względem siebie obniżały go o ok. 15%. Tych 15% nie ma w tabeli.
- **Siatka** dobrana spośród tych czterech zmienia wynik mniej, niż wynosi niepewność obliczeń. Wyjątkiem jest grubszy drut 0,20 mm, który zwęża kanały.
- **Pakiet pasków i plaster miodu** mają szersze kanały niż rulon, więc zalewają się później przy podobnej półce. Są za to trudniejsze do zrobienia.
- **Przepływ w siatce** policzono między drutami w 3D. Dla siatki 100 oczek na cal wyszło 8–10 · 10⁻¹⁵ m³, a w [opublikowanym pomiarze](https://doi.org/10.1002/admi.202300326) ok. 8 · 10⁻¹⁵ m³.

## Czego nie wiadomo

- **Czy krążki będą się stykać tak dobrze jak w modelu.** Na złej krawędzi ciecz może zawisnąć i zatkać kanały. Model sprawdza 10% zatkanych kanałów, ale nie liczy, ile ich będzie.
- **Czy siatka po zwinięciu przepuści tyle cieczy, ile daje model.** Sprawdzono go na pomiarze innej siatki, płaskiej i drobniejszej.
- **Jaka będzie prawdziwa sprawność.** W najbliższych znanych pomiarach, opisanych niżej, wynik był co najmniej dziesięć razy gorszy od symulacji. Ten model jest ostrożniejszy, bo liczy nierówne kanały i ciecz w siatce, ale też może być za dobry.
- **Zalewanie.** Policzone, ale niezmierzone. Rozstrzygnie dopiero próba.
- **Porównanie ze sprężynkami.** Ich 34–41 mm przeliczono z pomiarów z literatury i danych sprzedawcy na warunki K63. W wysokim złożu sprężynki mogą wypaść gorzej, bo ciecz ucieka na ściankę.

**Pierwsza próba** nie wymaga kolumny. Ustaw dwa albo trzy krążki w szklanej rurze, podawaj od góry ciecz i patrz, czy przechodzi przez złącza, czy wisi w kanałach i ile spływa po szkle. Woda słabo zwilża stal, więc wynik na wodzie będzie gorszy niż na alkoholu. Alkohol jest łatwopalny: rób to na zimno, z dala od ognia i iskier.

## Inne odmiany tego samego pomysłu

Nie były liczone. Są tu po to, żeby opis obejmował cały pomysł, a nie jeden wymiar.

- **Materiał:** inne siatki i sploty, drut ok. 0,03–0,3 mm, kilka warstw zamiast jednej, włóknina lub spiek z włókien metalu, miedź, włókno szklane, ceramika albo tworzywo, które zwilża dana ciecz. Pasek gładki i pasek z falą mogą być z różnych materiałów.
- **Fala:** sinusoida, trójkąt, trapez lub prostokąt, wysokość ok. 0,5–5 mm. Grzbiety równoległe do osi albo lekko skośne, w sąsiednich krążkach w przeciwne strony.
- **Budowa:** współśrodkowe pierścienie zamiast spirali, kilka par pasków zwijanych jednocześnie, dwa paski z falą o różnej wysokości, zwijanie w kształt litery S, rdzeń z pręta zamiast ciasnych zwojów, druk 3D kanałów o porowatych ściankach.
- **Łączenie:** zgrzewanie punktowe, lutowanie, spiekanie albo samo ściśnięcie opaską.
- **Złącza:** krążki nawijane na przemian w lewo i w prawo, krążki obrócone o kąt, cienka przekładka z siatki lub włókniny między krążkami, ząbki albo wystające druty na dolnej krawędzi.
- **Uszczelnienie przy rurze:** sprężysty zewnętrzny zwój, kołnierz z siatki odgięty do ścianki, który zbiera z niej ciecz, albo miękka opaska.
- **Wymiary:** krążki wysokości ok. 10–300 mm i rury każdej średnicy.
- **Zastosowanie:** rektyfikacja, absorpcja, odpędzanie i inne procesy, w których gaz styka się z cieczą w przeciwprądzie, także deflegmator i odcinek nad odbiorem.

## Co było już znane

Sama zasada nie jest nowa. Nowością ma być raczej to konkretne wykonanie, ale nikt nie zrobił pełnego przeglądu patentów. To nie jest opinia prawna.

- **Patent Dixona, US 2 615 835 z 1952 r.:** kolumna z pionowymi arkuszami siatki, płaskimi lub falistymi, w których oczkach stoi ciecz, a para idzie między nimi ([Google Patents](https://patents.google.com/patent/US2615835A/en)).
- **Wypełnienia z siatki metalowej** są w sprzedaży, np. Sulzer BX, CY, DX i EX ([broszura](https://skoge.folk.ntnu.no/prost/proceedings/distillation10/DA2010%20Sponsor%20Information/Sulzer/Structured_Packings_20100217.pdf)).
- **Rdzenie zwijane z gładkiej i falistej taśmy** są znane z katalizatorów samochodowych, ale z litej blachy, bez cieczy w ściankach.
- **Kanały pary obok porowatych ścianek z cieczą** zbadało Pacific Northwest National Laboratory ([raport PNNL-38899, 2026](https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-38899.pdf)). W kolumnie 25 mm z kawałkami pianki z tlenku glinu zmierzono półkę 7,6–8,4 mm. Obciążenie cieczą było jednak ok. 16 razy mniejsze niż tutaj. Według autorów wynik rzeczywisty bywa co najmniej dziesięć razy gorszy od ich symulacji.

## Pliki

- `K63_wklad_z_knotem.FCStd`: model FreeCAD. Po otwarciu widać jeden krążek. Grupę „Trzy krążki w rurze” włącza się spacją.
- `K63_wklad_z_knotem.step`: sam krążek do otwarcia w dowolnym programie 3D.
- `programy/geometria.py`: kształt rulonu, tu zmienia się wymiary.
- `programy/wklad_freecad.py`: buduje model 3D.
- `programy/wklady.py` i `programy/licz.py`: obliczenia. `python licz.py` powtarza obie tabele wysokości półki w 1–3 minuty. Potrzebne są numpy, scipy, shapely i pillow.
- `programy/siatka.py` i `programy/zalewanie.py`: przepływ w siatce i tabela zalewania. `python zalewanie.py` liczy ok. 3 minuty.
- `programy/wyniki.json` i `programy/zalewanie.json`: wyniki w postaci liczb.

Żeby model był lżejszy, siatka jest w nim zwykłą ścianką o grubości 0,28 mm, a paski są podzielone na krótkie odcinki.

## Summary in English

Theoretical design, not built or tested. A distillation or gas-liquid contacting packing made of discs, each wound from one flat and one corrugated strip of fine woven wire mesh (0.15 mm wire, about 0.2 mm opening, about 0.3 mm thick, wave 2 mm high and 4 mm long, disc 50 mm high for a 60 mm tube). Vapour rises through the straight vertical channels, while the liquid flows down by gravity, held by capillarity inside the mesh walls and in the corners of the channels. The wave height tapers to zero over the first and last turn so that the disc is round and touches the tube. Every second disc is turned upside down, so that the mesh edges of adjacent discs cross, touch and pass the liquid on, and the vapour streams are redistributed. Unlike random packing, the discs should not settle or compact over time (expected, not measured). Variants: a pack of straight flat and corrugated strips held by a mesh band, and a honeycomb of spot-welded trapezoidal strips. Calculated HETP at 2.5 kW (ethanol-water, total reflux): 20–24 mm, about 33 mm with poor liquid mixing. Estimated flooding: 2.5–3.6 kW, so there is no assured margin at 2.5 kW. Author: Latajacy, 31 December 2026, CC BY 4.0.
