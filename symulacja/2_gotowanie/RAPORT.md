# K63: dokładniejsza symulacja gotowania

Grudzień 2026. Dotyczy niższej kolumny K63 R4.9, 2653 mm. Wyniki dla wersji R5.1 są w [osobnym pliku](../4_kolumna_2800/WYNIKI.md). **To obliczenia, a nie pomiary, nikt jeszcze tej kolumny nie zbudował.**

Na 2,5 kW i 20 ml/min z 55 l nastawu 16% wychodzi ok. **6,8 l serca o mocy 96,6% w 7,7 h** od zagotowania.

- **Koniec serca pokazuje T10 albo TB, a nie TOLM.** Kończ, gdy T10 wzrośnie o 1°C lub TB dojdzie do 84°C, zależnie od tego, co będzie pierwsze.
- **Trzy stożki z ząbkami wystarczą na start.** Kolejnych w złożu nie dawaj, bo zalałyby kolumnę. Pierścienie na ściance są opcją do sprawdzenia, opisaną [osobno](../3_pierscienie/WYNIKI.md).
- **Bufor to zapas bezpieczeństwa,** a nie sposób na więcej serca lub krótszy czas.
- **Pełny OLM nie daje mierzalnego zysku** nad prostym.
- **Przy wrzeniu może grzać tylko jedna sekcja grzałki.** Na 3,5 kW kolumna najpewniej się zalewa, a obie sekcje mają razem 4,5 kW.

Litry i czas są dość pewne, ilość fuzli nie.

## R4.9: praca na 2,5 kW

Grzałka 2,5 + 2 kW, trzy stożki, bez pierścieni, spływ po ściance włączony. 300 wariantów założeń, koniec serca przy 84°C w buforze.

| | Najczęściej | 9 na 10 wariantów |
| --- | --- | --- |
| serce | 6,8 l | 6,1–7,6 l |
| czas od zagotowania | 7,7 h | 6,8–8,7 h |
| średnia moc serca | 96,6% | 96,2–96,9% |
| napełnianie bufora i złoża | 34 min | 29–40 min |

| Kończysz, gdy | Ryzyko ponad 5 mg fuzli na litr alkoholu |
| --- | --- |
| TB = 84°C | 16% |
| T10 wzrośnie o 1°C | 13% |
| pierwszy z tych dwóch sygnałów | 13% |
| TB = 85°C | 21% |
| TOLM wzrośnie o 0,15°C | 100% |

| Moc z gniazdka | Obciążenie względem zalania | Szansa zalania |
| --- | --- | --- |
| 2000 W | 60% | 0,1% |
| 2200 W | 67% | 0,5% |
| 2500 W | 78% | 5% |
| 2700 W | 85% | 15% |

**Szansa zalania nie obejmuje sit:** płaskie sita pod sprężynkami mają ok. 65% otworów i gdy sprężynki zatkają oczka, zalanie na 2,5 kW może w najgorszym razie dojść do 86%. To najgorsza granica, a nie wynik oczekiwany.

Gdy na 2,5 kW kolumna pluje, można pracować na sekcji 2 kW. Serca jest wtedy tyle samo (6,7 l w 7,6 h), ale ryzyko fuzli przy końcu na TB 84°C rośnie z 16% do 29%.

Serce, czas i ryzyko fuzli liczy `python moc.py` z folderu [3_pierscienie](../3_pierscienie), a szansę zalania `python licz.py` z tego samego folderu, dla 2000 i 2700 W.

> [!NOTE]
> **Dalsza część raportu powstała wcześniej, dla pracy na 2 kW** i grzałki 1,5 + 2 kW. Porównania między układami i wnioski nadal obowiązują, ale same liczby dotyczą 2 kW. Dla pracy na 2,5 kW bierz liczby z tabel powyżej.

## Przebieg gotowania na 2 kW

Do złoża dociera ok. 1700 W pary, reszta to straty i podgrzewanie wsadu. To wystarcza na stałe 20 ml/min aż do 84°C w buforze, bez przymykania zaworu.

- **Pierwsze 40 minut** schodzi na napełnianie bufora i zwilżanie złoża. Dopiero po ok. 42 minutach ciecz zaczyna wracać do kotła, więc z godzinnej stabilizacji na układanie się kolumny zostaje niecałe 20 minut.
- **Od 2. do 6. godziny** nic się nie dzieje: bufor ma 79–80°C, a fuzli prawie nie ma.
- **Po 7,6 h** bufor dochodzi do 84°C. Masz wtedy 6,7 l serca, a w buforze zostaje 0,95 l alkoholu, w kotle 0,4 l.
- **Ok. 25 minut później** T10 skacze o kilkanaście stopni i zaraz potem idą fuzle.

![Trzy wykresy w czasie: zebrane serce, temperatury T0, TB, T10 i TOLM oraz fuzle płynące z OLM z buforem i bez, HETP 55 mm](rys1_przebieg.png)

Z przyjętego składu nastawu do serca trafia 0,2 mg aldehydu octowego, 3 mg octanu etylu i 22 mg metanolu na litr alkoholu. Normy to 5, 13 i 300 mg. Stabilizacja 90 minut zamiast 60 zmniejsza aldehyd ok. trzy razy.

**Uwaga:** te liczby nie uwzględniają spływu po ściance. Ze spływem i przedgonem 0,3 l wychodzi zwykle 8 mg aldehydu i 27 mg octanu, czyli ponad normy. Dlatego lepiej odebrać [0,5 l przedgonu](../4_kolumna_2800/WYSOKOSC.md).

## Ile daje bufor

Do 84°C w buforze przy 20 ml/min bufor nie zmienia ani ilości serca, ani czasu: bez niego wychodzi tyle samo litrów w tym samym czasie. Zysk widać dopiero wtedy, gdy zbierasz do granicy, czyli do 5 mg fuzli na litr alkoholu.

| Serce do granicy, HETP 55 mm | 20 ml/min | 25 ml/min | 30 ml/min |
| --- | --- | --- | --- |
| z buforem | 7,4 l | 7,0 l | 6,5 l |
| bez bufora | 7,1 l | 6,6 l | 5,8 l |
| bez bufora, 300 mm złoża więcej | 7,3 l | 6,8 l | nie liczone |

Bufor działa więc jak zapas bezpieczeństwa: opóźnia fuzle i wybacza szybszy odbiór. Dodatkowe 300 mm złoża daje mniej więcej połowę tego zysku.

## Na który termometr patrzeć

Najlepszym sygnałem końca jest T10, a nie TOLM. T10 siedzi 290 mm nad dołem złoża, więc widzi nadchodzącą wodę i fuzle, zanim dojdą do odbioru.

| Kończysz, gdy | Serce | Fuzle średnio | Ryzyko przekroczenia 5 mg/l |
| --- | --- | --- | --- |
| TB = 84°C | 6,7 l | 0,04 mg/l | 9% |
| T10 wzrośnie o 1°C | 7,0 l | 0,06 mg/l | 10% |
| TB = 85°C | 7,0 l | 0,09 mg/l | 14% |
| TOLM wzrośnie o 0,15°C | 7,6 l | 230 mg/l | 100% |

To mediany z 1500 wariantów założeń, przy stałych 20 ml/min.

Ta tabela nie uwzględnia spływu po ściance. Gdy go dodać, T10 rusza zwykle wcześniej, przy TB ok. 83°C, i ostrzega lepiej niż TB: ryzyko wynosi 20% zamiast 28%. Dlatego najbezpieczniej kończyć na pierwszym z tych dwóch sygnałów.

TOLM drgnie o 0,1–0,2°C dopiero wtedy, gdy z OLM leci już ok. 93–94%. Tyle samo potrafi go przesunąć zwykła zmiana ciśnienia powietrza w ciągu dnia (to moje oszacowanie: ok. 0,025°C na hPa). Reguła „TOLM drgnie, to przymknij” reaguje więc za późno.

## Prosty czy pełny OLM

W modelu pełny OLM nie daje zysku, który dałoby się zmierzyć. Podzieliłem złoże pod OLM na trzy sektory i wpuściłem do nich ciecz tak, jak dzieli ją każdy OLM przy odchyłce wykonania ±0,25 mm.

| Podział cieczy na 3 sektory | HETP, typowe mieszanie | HETP, słabe mieszanie |
| --- | --- | --- |
| idealnie równy | 55,0 mm | 55,0 mm |
| pełny OLM, 35/33/31% | 55,0 mm | 55,2 mm |
| prosty OLM, 39/33/28% | 55,3 mm | 56,3 mm |
| źle zrobiony, 45/33/22% | 56,3 mm | 60,1 mm |

Nawet w gorszym wariancie prosty OLM traci ok. 1 mm na wysokości półki, czyli mniej niż 0,05 l serca. W tak wąskiej rurze ciecz i para mieszają się na boki, zanim nierówność zdąży zaszkodzić. Zalecenie z zeszytu zostaje: do pierwszej kolumny prosty OLM.

To, jak szybko ciecz rozchodzi się na boki, przyjąłem z ogólnych zależności dla wypełnień, a nie z pomiaru tych sprężynek. Spływ po ściance liczę osobno, w następnej części.

## Spływ po ściance: czy warto walczyć

Warto, ale stożkami z ząbkami, które są już w projekcie. Ciecz na ściance prawie nie styka się z parą, więc psuje rozdział na złożu. Litrów do 84°C prawie to nie zmienia, zmienia czystość i zapas.

Nie znalazłem pomiaru, ile cieczy spływa po ściance przy tych sprężynkach w rurze 60,5 mm. Policzyłem więc 300 wariantów, w których po ściance płynie docelowo 10–45% cieczy, a ustala się to na drodze 50–300 mm.

| Układ stożków | Serce do granicy 5 mg/l fuzli | Ryzyko ponad 5 mg/l przy końcu na TB 84°C |
| --- | --- | --- |
| bez stożków | 6,3 l | 56% |
| dwa: pod głowicą i pod OLM | 6,9 l | 38% |
| trzy, jak w zeszycie (jeszcze między Z2 a Z1) | 7,0 l | 28% |
| pięć: co 300 mm złoża | 7,2 l | 18% |
| zero spływu po ściance (ideał) | 7,4 l | 6% |

Każdy kolejny stożek daje mniej:

- **Dwa górne są konieczne.** W wariancie bez nich przyjąłem, że ciecz z głowicy i z OLM zaczyna drogę od razu po ściance.
- **Trzeci opłaca się,** choć daje zwykle tylko ok. 0,1 l.
- **Czwartego i piątego w środku złoża nie dawaj.** Rozdział by poprawiły, ale stożek zostawia parze tylko 44% przekroju. W pustym miejscu między modułami to nie szkodzi, a w sprężynkach obciążenie wzrosłoby z ok. 60% do ok. 140% granicy zalania. Mniej zwężają ją wąskie pierścienie, opisane niżej.

Pomaga też wolniejszy odbiór: 15 zamiast 20 ml/min zmniejsza ryzyko z 28% do 15%, ale wydłuża gotowanie o ok. 2 h.

**Próba z wodą.** Zasyp moduł Z1, ustaw go pionowo i lej na środek ok. 150 ml wody na minutę, czyli mniej więcej tyle, ile płynie w kolumnie na 2,5 kW. Pod spodem postaw na środku naczynie o średnicy 55 mm. Przy równym spływie obok naczynia trafi ok. 17% wody, a wynik ponad 40% znaczy, że po ściance idzie ok. 28% lub więcej. Powtórz to z pierścieniami i bez nich, wtedy widać, ile naprawdę dają. Woda zwilża stal inaczej niż alkohol, więc to próba orientacyjna.

Szkodliwość ścianki może być tu zawyżona, bo HETP zmierzone w prawdziwej rurze zawiera już część tego efektu. Zakres 10–45% to moje założenie. Kierunek potwierdza literatura: w rurze 40 mm z wypełnieniem 5 mm [rozdzielanie cieczy co ok. 0,3 m zmniejszyło spływ po ściance o ponad połowę](https://www.sciencedirect.com/science/article/abs/pii/S0149197018300738).

## Czy są lepsze sposoby na centrowanie flegmy

W środku złoża mniej miejsca niż stożek zabiera wąski pierścień na ściance. Podstawowy projekt go nie ma: na 2,5 kW szansa zalania rosłaby z 5% do 17–24%. Aktualne wyniki dla paska, drutu i obręczy z ząbkami są w [osobnym opisie](../3_pierscienie/WYNIKI.md).

Drobniejsze sprężynki, ok. 3,5 zamiast 3,8 mm, też pomagają: na 2 kW ryzyko fuzli spada z 28% do 21%, ale zalewanie jest bliżej o ok. 8%.

**Czego nie warto robić:**

- **Celować dokładnie w środek.** Czy ciecz trafia na złoże sześcioma strużkami, równo czy w jeden punkt pośrodku, HETP w module 600 mm wychodzi prawie to samo: 54–55 mm. Liczy się tylko, żeby nie zaczynała na ściance, bo wtedy wychodzi 84 mm.
- **Kłaść blachę z otworami na złoże.** W kolumnie 82 mm jeden z hobbystów [podejrzewał ją o zalewanie i nie widział poprawy](https://homedistiller.org/forum/viewtopic.php?p=7792559).
- **Budować osobny zbieracz z rozdzielaczem między modułami.** Zabiera wysokość złożu, a robi to samo co stożek.

Darmowe i ważne: kolumna w pionie i sprężynki sypane garściami, bez ubijania. W przechylonym złożu ciecz [zbiera się przy dolnej ściance](https://vufind.katalog.k.utb.cz/SummonRecord/FETCH-LOGICAL-c334t-351d6e95167496a38220062a5cf70b62e0ffb0873d1d295aebf8293f68c5214a3).

## Jak pewne są te liczby

Policzyłem 1500 gotowań na 2 kW, bez spływu po ściance, za każdym razem losując to, czego nie znamy: HETP, straty ciepła, lotność fuzli, skład i moc nastawu, granicę zalania i błędy termometrów. Dziewięć na dziesięć wyników mieści się w tych widełkach:

| Do 84°C w buforze | Najczęściej | Widełki |
| --- | --- | --- |
| serce | 6,7 l | 5,9–7,5 l |
| czas od zagotowania | 7,6 h | 6,7–8,6 h |
| średnia moc serca | 96,7% | 96,3–97,0% |
| fuzle | 0,03 mg/l | od prawie zera do 11 mg/l |

- **Litry i czas** są dość pewne. Rządzi nimi moc nastawu i tempo odbioru.
- **Fuzle są niepewne** o kilka rzędów wielkości, bo zależą od HETP i od lotności, której nie sprawdziłem na pomiarach. Można ufać porównaniom, a nie samej liczbie.
- **Bufor pomaga w 98 wariantach na 100**, zwykle o 0,45 l serca do granicy (0,2–0,7 l). Bez niego ryzyko przekroczenia 5 mg/l przy tym samym odzysku rośnie z 9% do 28%.

## Jak liczone, sprawdzenia i źródła

Wobec symulacji z zeszytu doszły: bilans ciepła ze stratami, wymiana masy liczona osobno dla każdego składnika w warstwach po 25 mm, przedgon i metanol, zapas do zalania oraz operator, który patrzy na termometr i przymyka zawór.

**Co sprawdziłem**

- Przy założeniach z zeszytu nowy model daje 7,04, 6,93 i 6,82 l dla 15, 20 i 24 ml/min. W zeszycie jest 7,1, 7,0 i 6,8 l, a czasy zgadzają się do 0,1 h. To dwa osobno napisane programy.
- Azeotrop etanolu z wodą wychodzi przy ułamku molowym 0,894, tak jak w tablicach. Dla 1-propanolu z wodą model daje 87,8°C i 70,8% masy, a [tablice](https://en.wikipedia.org/wiki/Azeotrope_tables) 87,7°C i 71,7%.
- Bilans etanolu, wody i domieszek zamyka się z błędem poniżej 0,01%. Dwa razy cieńsze warstwy i krótszy krok zmieniają ilość serca o 0,01 l.

**Skąd dane o sprężynkach**

- HETP: w pomiarach na wodzie sprężynki pryzmatyczne miały [26 mm w rurze 80 mm i 43 mm w rurze 150 mm](https://www.osti.gov/biblio/196830). Sprzedawca podaje [ok. 25 mm](https://sprezynkipryzmatyczne.pl/blog/polki-teoretyczne-i-hetp-prosto-o-tym-co-decyduje-o-czystosci-destylatu-b17.html) dla 3,8 mm. Zeszytowe 55 mm jest więc ostrożne.
- Zalewanie: producent podaje dla rury 48 mm [1,59 kW dla sprężynek 3,5 mm i 1,99 kW dla 4 mm](https://xn----8sbahnce1ajwbvri.xn--p1ai/%D1%8D%D1%84%D1%84%D0%B5%D0%BA%D1%82%D0%B8%D0%B2%D0%BD%D0%BE%D1%81%D1%82%D1%8C-%D1%81%D0%BF%D0%BD-%D0%B8-%D1%80%D0%B0%D0%B7%D0%BC%D0%B5%D1%80%D1%8B/). Po przeliczeniu na rurę 60,5 mm daje to 2,5–3,2 kW, przyjąłem 2,75 kW.
- Powierzchnia sprężynek, potrzebna do ilości cieczy na złożu: [1,7–1,9 m² na litr](https://destylatorymiedziane.pl/en/116-spiral-prismatic-packing.html).

**Czego model nie obejmuje:** pienienia, zwężenia przekroju przez stożki, aldehydu powstającego w kotle w trakcie grzania i innych domieszek niż sześć liczonych. Spływ po ściance jest tylko w swojej części, pozostałe tabele go nie zawierają. Przyjęty skład nastawu na litr czystego alkoholu: fuzle 4500 mg, aldehyd octowy 300 mg, octan etylu 150 mg, metanol 50 mg. Fuzle są jak w zeszycie, resztę założyłem sam.

**Jak to odtworzyć:** `python uruchom.py` liczy pojedyncze gotowania, `python tabele.py 300` tabele ze spływem po ściance (pierścienie mają tam założoną skuteczność 50 i 80%, dokładniej liczy je folder 3_pierscienie), `python promien.py` porównanie sposobów podania cieczy na złoże.
