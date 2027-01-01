# K63: kolumna rektyfikacyjna 63,5 mm z buforem i OLM

Projekt kolumny do wykonania w warsztacie z TIG-iem: rysunki, model 3D do FreeCAD i symulacja procesu. Grudzień 2026.

**Są dwie wersje:**

| | [R5.1](R5.1), aktualna | [R4.9](R4.9_nizsza), niższy wariant |
|---|---|---|
| Wysokość z prostym OLM | **2793 mm** | 2653 mm |
| Wysokość z pełnym OLM | 2827 mm | 2681 mm |
| Złoże pod OLM | 134 cm, dwa moduły po 690 mm | 120 cm, dwa moduły po 620 mm |
| Sita między modułami | stożkowe 50°, kierują ciecz do środka | płaskie, a ciecz kierują trzy stożki z blachy |
| Palce parowe w buforze | nie ma | są, lepiej je pominąć** |
| Ryzyko za dużej ilości fuzli* | **5%** | 8% |
| Serce* | **6,3 l** | 5,8 l z palcami, 6,6 l bez nich |

*Z obliczeń dla 2,5 kW i 20 ml/min, gdy kończysz serce na pierwszym z dwóch sygnałów: T10 wyżej o 1°C albo 84°C w buforze. R5.1 odbiera 0,5 l przedgonu, a R4.9 0,3 l. Kolumna jest dobrze ocieplona.*

*\*\*Palce parowe przegrzewają bufor. Z R5.1 są już usunięte, a rysunki i zeszyt R4.9 jeszcze je mają i podają starsze, zawyżone liczby.*

**Jeśli masz miejsce, wybierz R5.1.** R4.9 zostaje dla niższych pomieszczeń. Wymiary obu wersji są w osobnych zeszytach, więc ich nie mieszaj. Reszta tej strony opisuje R5.1.

> [!WARNING]
> **To są obliczenia, a nie pomiary.** Nikt jeszcze tej kolumny nie zbudował. Wydajność, czas i czystość podane niżej pochodzą z symulacji, a wymiary sprawdzono tylko w modelu 3D.

> [!CAUTION]
> **Nie uruchamiaj kolumny bez automatycznego odcięcia grzania przy braku wody.** Z obliczeń wynika, że po zaniku wody para zaczyna uciekać już po ok. 15 sekundach, a pary alkoholu są łatwopalne. Człowiek nie zdąży zareagować. Odcięcie trzeba dobrać, podłączyć i sprawdzić próbą na wodzie, zanim do kotła trafi alkohol.

![Kolumna R5.1, widok z przodu](R5.1/dokumentacja/rzuty/K63-00_kolumna_widok_z_przodu.png)

## Dane R5.1 w skrócie

| | |
|---|---|
| Kocioł | 70 l, wsad 35–55 l, w kotle zawsze co najmniej 25 l |
| Grzałka | dwie sekcje na osobnych obwodach, 2,5 + 2 kW: obie do rozgrzewania, praca tylko na 2,5 kW |
| Rura kolumny | 63,5 × 1,5 mm, złącza clamp 2,5 cala |
| Wysokość | 2793 mm z prostym OLM, 2827 mm z pełnym |
| Moduły | Z1 i Z2 po 690 mm, Z4 320 mm |
| Bufor | ok. 2,8 l, na kotle, z wypełnieniem w kominie, bez palców parowych |
| Wypełnienie | sprężynki pryzmatyczne, ok. 5,9 l |
| Sita | 4 stożkowe pod kątem 50°, z siatki o oczku 3 mm. Szablon jest na stronie 26 zeszytu |
| Skraplacz | rura karbowana DN12, jeden kawałek 6 m |
| Ocieplenie | kauczuk EPDM 25 mm: straty ok. 180 W zamiast ok. 730 W. Szczegóły są na stronie 27 zeszytu |
| Materiał | stal nierdzewna 304 lub 316L |

OLM to moduł, z którego odbiera się ciecz z półki pod górnym odcinkiem wypełnienia. Są dwie wersje: prosta na rurze 63,5 (80 mm wysokości) i pełna na rurze 104 (114,5 mm). Do pierwszej kolumny polecana jest prosta, bo w symulacji pełna nie daje mierzalnego zysku.

**Sita stożkowe** leżą na dole każdego modułu, czubkiem w dół. Ciecz, która spływa po ściance, schodzi po nich na środek. Mają więcej otworów niż płaskie, więc trudniej je zatkać. Pierścień sita musi dolegać do rury, szczelina do 0,10 mm.

**Opcja do sprawdzenia: pierścienie na ściance.** Podstawowa kolumna ich nie ma i pierwszy przebieg zrób bez nich. Pięć niespawanych pierścieni w sprężynkach ma zawracać do środka ciecz, która spływa po ściance, ale z nimi łatwiej zalać kolumnę. Są trzy wersje: obręcz z ząbkami (zawraca najwięcej cieczy), pasek i drut. Wymiary, szablon obręczy i sposób sprawdzenia są na stronie 35 zeszytu, a obliczenia, zrobione dla R4.9, w [osobnym opisie](symulacja/3_pierscienie/WYNIKI.md).

**Opcja do rozważenia: [bufor z pompą gazową](opcje/bufor_z_pompa).** Para sama podnosi ciecz z dna bufora na środek sprężynek, więc w buforze zostaje mniej alkoholu. W obliczeniach daje 6,7 l serca zamiast 6,3 l, przy tej samej czystości. Jest policzona i narysowana, ale niezbudowana. Prawie tyle samo, 6,6 l, daje zwykły bufor 1,5 l z osłoną dna. Pierwszą kolumnę zrób ze zwykłym buforem.

**Pomysł do sprawdzenia: [wkład z knotem zamiast sprężynek](opcje/wklad_z_knotem).** To krążki zwijane z gładkiego i karbowanego paska drobnej siatki. Ciecz spływa w siatce i w narożnikach kanałów, a para idzie ich środkiem. W obliczeniach półka ma 20–24 mm, przy słabym mieszaniu cieczy ok. 33 mm, a dla sprężynek ok. 4 mm 34–41 mm. Próg zalania wychodzi 2,5–3,6 kW, więc pewnego zapasu przy 2,5 kW nie ma. Nikt go jeszcze nie zbudował, a wszystko zależy od tego, czy krążki dobrze przylegają do rury i do siebie. Pierwszą kolumnę zrób na sprężynkach.

## Co się zmieniło w R5.1

R5.1 zastępuje R5.0. To poprawki po uwagach z forum:

- **Prosty OLM na rurze 63,5** zamiast 104, z kominem 40 × 1. Z obliczeń [nie powinien się zalać](symulacja/4_kolumna_2800/OLM_63.md) przy pracy na 2,5 kW.
- **Jeziorko w OLM głębokie na 12 mm** w obu wersjach. Wcześniej w prostym OLM nad otworem odbioru stało tylko ok. 2 mm cieczy.
- **Zaworek serca za chłodnicą**, na zimnej cieczy.
- **Puszka w środku zwojów skraplacza**, żeby para szła między zwojami, a nie prosto do odpowietrzenia.
- **Króciec na manometr wodny w kotle.** Skok ciśnienia ostrzega, że kolumna się zalewa.
- **Płynowskaz na własnym króćcu**, niezależny od spustu.
- **Bez palców parowych w buforze** (zmiana z 30 grudnia). Dokładniejsze obliczenia pokazały, że palce przegrzewają bufor: ciecz przestaje się przelewać, a sprężynki w kominie wysychają. Z palcami serca wychodzi 5,5 l, a bez nich 6,3 l. Pozostałe wymiary bufora się nie zmieniły.

**Jeśli masz pliki R5.1 pobrane przed tą zmianą, pobierz je jeszcze raz.** Wcześniej były w nich cztery palce i 6,2 l serca. Części z R5.0 nie mieszaj z rysunkami R5.1. Poprzednia wersja jest w historii repozytorium.

## Co jest w repozytorium

**Zacznij od [zeszytu warsztatowego R5.1](R5.1/dokumentacja/K63_R51_zeszyt_warsztatowy.pdf).** Ma wszystko, co potrzebne do budowy.

| Folder lub plik | Zawartość |
|---|---|
| **[R5.1](R5.1)** | **aktualna wersja** |
| [Zeszyt warsztatowy](R5.1/dokumentacja/K63_R51_zeszyt_warsztatowy.pdf) | 41 stron A4. Strony 2–27: wymiary, lista cięcia, zakupy, montaż, próby, szablon sita i ocieplenie. Strony 28–34: założenia i wyniki obliczeń. Strona 35: opcja z pierścieniami. Strony 36–39: bufor z pompą gazową, jak działa, rysunki i budowa. Strona 40: opcja z wkładem z siatki. Strona 41: źródła |
| [Rysunki techniczne](R5.1/dokumentacja/K63_R51_rysunki_techniczne.pdf) | 6 arkuszy A3 |
| [Rzuty i przekroje](R5.1/dokumentacja/rzuty) | te same rysunki jako osobne obrazki PNG |
| [Model 3D](R5.1/model/K63_R51.FCStd) | gotowy plik FreeCAD z kolorami i przekrojem. Obok jest [makro](R5.1/model/K63_R51_kompletna.py), które buduje całą kolumnę |
| **[opcje/bufor_z_pompa](opcje/bufor_z_pompa)** | **opcja do rozważenia:** opis, rysunki, budowa krok po kroku i model 3D bufora z pompą gazową |
| **[opcje/wklad_z_knotem](opcje/wklad_z_knotem)** | **pomysł do sprawdzenia:** opis, rysunki, model 3D i obliczenia wkładu zwijanego z siatki |
| **[R4.9_nizsza](R4.9_nizsza)** | **niższy wariant** |
| [Zeszyt warsztatowy R4.9](R4.9_nizsza/dokumentacja/K63_R49_zeszyt_warsztatowy.pdf) | 33 strony A4. Obok są [rysunki techniczne](R4.9_nizsza/dokumentacja/K63_R49_rysunki_techniczne.pdf), [rzuty](R4.9_nizsza/dokumentacja/rzuty) i [model 3D](R4.9_nizsza/model/K63_R49_kompletna.py) |
| **[symulacja](symulacja/README.md)** | **obliczenia dla obu wersji, spis i uruchomienie** |
| [5_bufor](symulacja/5_bufor/WYNIKI.md) | aktualne wyniki dla R5.1 bez palców, porównanie buforów i pompa gazowa |
| [4_kolumna_2800](symulacja/4_kolumna_2800/WYNIKI.md) | starsze wyniki, wysokość złoża, sito stożkowe i OLM |
| [2_gotowanie](symulacja/2_gotowanie/RAPORT.md) | raport i kod modelu gotowania, liczby dla R4.9 |
| [3_pierscienie](symulacja/3_pierscienie/WYNIKI.md) | pierścienie na ściance, liczby dla R4.9 |
| [1_pierwsza](symulacja/1_pierwsza) | prosty model, liczby dla R4.9 |

Szablony z zeszytu drukuj w skali 100% i sprawdź linijkę kontrolną.

## Bezpieczeństwo

Zasady dotyczą obu wersji, a numery stron zeszytu R5.1.

1. **Brak wody oznacza brak grzania.** Czujnik przepływu (próg ok. 0,7 l/min) i termostat w pokrywie głowicy (60°C) mają rozłączać styczniki obu sekcji grzałki. Po powrocie wody grzanie nie może włączyć się samo. Schemat jest na stronie 23 zeszytu, próby odcięcia na stronie 24. Progi pochodzą z obliczeń, więc potwierdź je próbą.
2. **Odpowietrzenie głowicy jest zawsze otwarte.** Bez zaworu, korka i zagięć, z wężem wyprowadzonym na zewnątrz budynku.
3. **Grzałka zawsze pod cieczą.** W kotle ma zostać co najmniej 25 l.
4. **Bez ognia i iskier.** Działająca wentylacja, gaśnica proszkowa lub CO₂ pod ręką. Pracującej kolumny nie zostawia się samej.
5. **Elektrykę podłącza osoba z uprawnieniami.** Dwa osobne obwody 16 A, po jednym na sekcję grzałki, różnicówki 30 mA, uziemiony kocioł i każdy moduł kolumny.
6. **Nie otwieraj spustu kotła ani bufora na gorąco.** Poczekaj, aż T0 i TB spadną poniżej 40°C.
7. **Przy wrzeniu może grzać tylko jedna sekcja.** Termostat w kotle odcina przy 80°C tę sekcję, która nie pracuje, zwykle 2 kW. Sprawdź za każdym razem, czy naprawdę zgasła. Na obu sekcjach, czyli 4,5 kW, kolumna się zaleje, a skraplacz nie skropli całej pary.
8. **Pierwszy rozruch tylko na wodzie.** Alkohol dopiero wtedy, gdy wszystkie próby ze strony 24 wyjdą dobrze.

Pełna lista zasad jest na stronie 2 zeszytu. Części do odcięcia grzania są na liście zakupów na stronie 6.

## Prawo

W Polsce wyrób alkoholu etylowego wymaga wpisu do rejestru prowadzonego przez KOWR. Destylacja na własny użytek też nie jest z tego zwolniona ([informacja ministerstwa](https://www.gov.pl/web/rolnictwo/rejestr-przedsiebiorcow2)). Przed użyciem sprawdź aktualne przepisy, a poza Polską prawo swojego kraju.

## Wyniki z symulacji dla R5.1

Wsad 55 l o mocy 16%, praca na sekcji 2,5 kW, przedgon 0,5 l przez 100 minut, odbiór serca 20 ml/min, bez pierścieni i bez palców parowych, kolumna dobrze ocieplona. Policzono 300 wariantów założeń, ze spływem po ściance. **To obliczenia, a nie pomiary.**

**Kiedy kończyć serce:** gdy termometr T10 w dolnym module wzrośnie o 1°C albo bufor dojdzie do 84°C. Liczy się pierwszy sygnał.

| Koniec serca | Serce | Czas od zagotowania | Ryzyko ponad 5 mg fuzli na litr alkoholu |
|---|---|---|---|
| **pierwszy z dwóch sygnałów** | **6,3 l (5,5–7,1)** | **7,9 h (7,0–9,0)** | **5%** |
| T10 wyżej o 1°C | 7,0 l (6,2–7,8) | 8,5 h (7,5–9,6) | 9% |

W nawiasach jest zakres dla 9 na 10 wariantów. Średnia moc serca to 96,7% (96,3–97,0%).

**Zalewanie:** na 2,5 kW kolumna zalewa się w 10–13% wariantów, już z sitami stożkowymi. To więcej niż w poprzednich wynikach, bo dobrze ocieplona kolumna dostaje więcej pary. Na 2 kW jest to poniżej 1%. Płaskie sita u góry Z2 i Z4 muszą mieć pod sobą 4 mm wolnego. Gdyby sprężynki je zatkały, zalanie mogłoby w najgorszym razie dojść do 94%. Gdy kolumna zacznie pluć albo ciśnienie na manometrze szybko rośnie, wyłącz grzanie, odczekaj 5 minut i przełącznikiem ustaw pracę na 2 kW (strona 23 zeszytu). Przewodów grzałki nie przepinaj. Ryzyko fuzli rośnie wtedy z 5% do 11%.

**Przedgony:** aldehyd octowy wychodzi zwykle 3,8 mg/l przy granicy 5 mg/l, a octan etylu 12,6 mg/l przy granicy 13 mg/l. Granice są przekroczone w 34% i 47% wariantów. Skład nastawu jest założony, więc to niepewne liczby.

Szczegóły i porównanie buforów są w [wynikach dla R5.1](symulacja/5_bufor/WYNIKI.md).

Czego nie wiadomo:

- **Wysokość półki** dla tych sprężynek w rurze 63,5 mm. To najważniejsza niewiadoma dla tempa odbioru.
- **Ilość fuzli i przedgonów.** Bardzo zależy od założeń, więc symulacja nie dowodzi czystości. Pokaże ją dopiero chromatograf.
- **Ile ciepła bufor bierze z dna i ze ścianki komina.** Jest policzone ze wzoru na wrzenie, a nie zmierzone. Osłona dna przed parą dałaby jeszcze ok. 0,1 l serca.
- **Spływ po ściance** i to, ile cieczy sito stożkowe naprawdę kieruje na środek. Z obliczeń ok. 70%. Sprawdzisz to próbą z wodą ze strony 12 zeszytu.
- **Czy sprężynki zatkają sita.**
- **Równość zraszania** w OLM i pod głowicą oraz pienienie w buforze.

Pełna lista jest na stronie 34 zeszytu.

## Jak uruchomić

**Model 3D.** Najprościej otworzyć w FreeCAD plik `R5.1/model/K63_R51.FCStd`. Jest w nim cała kolumna oraz ukryta grupa „Przekrój”: zaznacz ją i naciśnij spację, a potem tak samo ukryj grupę „Kolumna K63”.

![Przekrój bufora R5.1](R5.1/model/K63_R51_bufor.png)

Żeby zmieniać wymiary, użyj makra: otwórz `R5.1/model/K63_R51_kompletna.py` i wybierz Makro → Wykonaj. Domyślnie powstaje wersja z prostym OLM. Żeby zbudować pełny, wpisz wcześniej w konsoli Pythona w FreeCAD `OLM = "PELNY"`. Model nie ma pierścieni. Żeby je dodać, zmień w pliku `PIER_TYP = "BRAK"` na `"ZABKI"` (obręcz z ząbkami), `"PASEK"` albo `"DRUT"`.

**Symulacje.** Są w Pythonie. Pakiety instaluje się raz, z folderu `symulacja`, a polecenia do każdego programu są w [spisie symulacji](symulacja/README.md).

```
cd symulacja
pip install -r requirements.txt
cd 5_bufor
python bufor.py 300 0
```

## Licencja

Całe repozytorium, czyli opisy, zeszyty, rysunki, modele i programy, jest na licencji [Creative Commons Uznanie autorstwa 4.0 (CC BY 4.0)](LICENSE). Możesz je kopiować, zmieniać i wykorzystywać, także zarobkowo. Podaj autora (Latajacy), link do tego repozytorium i licencji oraz zaznacz, co zmieniono.

Licencja nie obejmuje cudzych prac, patentów, kart producentów i pakietów, do których są tu tylko odnośniki. Zasada bufora z pompą pochodzi z [cudzego patentu](opcje/bufor_z_pompa/README.md#patent).

## Uwagi i wyniki

Uwagi do projektu zgłaszaj w zakładce Issues, najlepiej zanim ktoś zacznie ciąć blachę. Jeśli zbudujesz kolumnę, przydadzą się: moc z licznika, przepływ i temperatury wody, temperatury T10, OLM i bufora co 15 minut, ciśnienie z manometru, tempo odbioru, ilość serca przy 83 i 84°C oraz wynik z chromatografu.

Bufor nad kotłem nie jest nowym pomysłem, na forach opisywano go co najmniej od 2014 r. Podziękowania dla osób, które podzieliły się tam pomiarami.
