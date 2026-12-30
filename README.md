# K63: kolumna rektyfikacyjna 63,5 mm z buforem i OLM

Projekt kolumny do wykonania w warsztacie z TIG-iem: rysunki, model 3D do FreeCAD i symulacja procesu. Wersja R4.9, grudzień 2026.

> [!WARNING]
> **To są obliczenia, a nie pomiary.** Nikt jeszcze tej kolumny nie zbudował. Wydajność, czas i czystość podane niżej pochodzą z symulacji, a wymiary sprawdzono tylko w modelu 3D.

> [!CAUTION]
> **Nie uruchamiaj kolumny bez automatycznego odcięcia grzania przy braku wody.** Z obliczeń wynika, że po zaniku wody para zaczyna uciekać już po ok. 15 sekundach, a pary alkoholu są łatwopalne. Człowiek nie zdąży zareagować. Odcięcie trzeba dobrać, podłączyć i sprawdzić próbą na wodzie, zanim do kotła trafi alkohol.

![Kolumna, widok z przodu](dokumentacja/rzuty/K63-00_kolumna_widok_z_przodu.png)

## Dane w skrócie

| | |
|---|---|
| Kocioł | 70 l, wsad 35–55 l, w kotle zawsze co najmniej 25 l |
| Grzałka | dwie sekcje na osobnych obwodach, 2,5 + 2 kW: obie do rozgrzewania, praca tylko na 2,5 kW |
| Rura kolumny | 63,5 × 1,5 mm, złącza clamp 2,5 cala |
| Wysokość | 2653 mm z prostym OLM, 2681 mm z pełnym |
| Bufor | ok. 2,6 l, na kotle, z wypełnieniem w kominie |
| Wypełnienie | sprężynki pryzmatyczne, ok. 5,5 l |
| Skraplacz | rura karbowana DN12, jeden kawałek 6 m |
| Materiał | stal nierdzewna 304 lub 316L |

OLM to moduł, z którego odbiera się ciecz z półki pod górnym odcinkiem wypełnienia. Są dwie wersje: prosta (80 mm) i pełna (108 mm). Do pierwszej kolumny polecana jest prosta, bo w symulacji pełna nie daje mierzalnego zysku.

**Opcja do sprawdzenia: pierścienie na ściance.** Podstawowa kolumna ich nie ma. Pięć niespawanych pierścieni w sprężynkach ma zawracać do środka ciecz, która spływa po ściance, ale zwęża kolumnę i łatwiej ją wtedy zalać. Pierwszy przebieg zrób bez nich. Są dwie wersje: pasek 3 × 1,5 mm (polecany na początek) i drut sprężynowy Ø 2 mm. **Pierścień musi dolegać do rury na całym obwodzie:** szczelina może mieć najwyżej 0,10 mm przy pasku i 0,05 mm przy drucie. Wymiary i sposób sprawdzenia są na stronie 33 zeszytu.

## Co jest w repozytorium

| Plik | Zawartość |
|---|---|
| [Zeszyt warsztatowy](dokumentacja/K63_R49_zeszyt_warsztatowy.pdf) | 33 strony A4. **Zacznij tutaj.** Strony 2–25: wymiary, lista cięcia, zakupy, montaż i próby. Strony 26–32: założenia, wyniki obliczeń, źródła. Strona 33: opcja z pierścieniami na ściance |
| [Rysunki techniczne](dokumentacja/K63_R49_rysunki_techniczne.pdf) | 5 arkuszy A3 |
| [Rzuty i przekroje](dokumentacja/rzuty) | te same rysunki jako osobne obrazki PNG |
| [Model 3D](model/K63_R49_kompletna.py) | makro FreeCAD, które buduje całą kolumnę |
| [Raport z drugiej symulacji](symulacja/symulacja_2/RAPORT.md) | liczony dla pracy na 2 kW: koniec serca, zalewanie, spływ po ściance i pierścienie |
| [Druga symulacja](symulacja/symulacja_2) | kod w Pythonie do tego raportu |
| [Szczelina przy pierścieniach](symulacja/pierscienie_szczelina/SKUTECZNOSC.md) | obliczenie i kod do tabeli ze strony 33 zeszytu |
| [Pierwsza symulacja](symulacja/K63_symulacja_R49.py) | prostszy model w Pythonie, strony 26–29 zeszytu |

Szablony z zeszytu drukuj w skali 100% i sprawdź linijkę kontrolną.

## Bezpieczeństwo

1. **Brak wody oznacza brak grzania.** Czujnik przepływu (próg ok. 0,7 l/min) i termostat w pokrywie głowicy (60°C) mają rozłączać styczniki obu sekcji grzałki. Po powrocie wody grzanie nie może włączyć się samo. Schemat jest na stronie 23 zeszytu, próby odcięcia na stronie 24. Progi pochodzą z obliczeń, więc potwierdź je próbą.
2. **Odpowietrzenie głowicy jest zawsze otwarte.** Bez zaworu, korka i zagięć, z wężem wyprowadzonym na zewnątrz budynku.
3. **Grzałka zawsze pod cieczą.** W kotle ma zostać co najmniej 25 l.
4. **Bez ognia i iskier.** Działająca wentylacja, gaśnica proszkowa lub CO₂ pod ręką. Pracującej kolumny nie zostawia się samej.
5. **Elektrykę podłącza osoba z uprawnieniami.** Dwa osobne obwody 16 A, po jednym na sekcję grzałki, różnicówki 30 mA, uziemiony kocioł i każdy moduł kolumny.
6. **Nie otwieraj spustu kotła ani bufora na gorąco.**
7. **Przy wrzeniu może grzać tylko jedna sekcja.** Termostat w kotle odcina sekcję 2 kW przy 80°C. Sprawdź za każdym razem, czy naprawdę zgasła. Na obu sekcjach, czyli 4,5 kW, kolumna się zaleje, a skraplacz nie skropli całej pary.
8. **Pierwszy rozruch tylko na wodzie.** Alkohol dopiero wtedy, gdy wszystkie próby ze strony 24 wyjdą dobrze.

Pełna lista zasad jest na stronie 2 zeszytu. Części do odcięcia grzania są na liście zakupów na stronie 6.

## Prawo

W Polsce wyrób alkoholu etylowego wymaga wpisu do rejestru prowadzonego przez KOWR. Destylacja na własny użytek też nie jest z tego zwolniona ([informacja ministerstwa](https://www.gov.pl/web/rolnictwo/rejestr-przedsiebiorcow2)). Przed użyciem sprawdź aktualne przepisy, a poza Polską prawo swojego kraju.

## Wyniki z symulacji

Wsad 55 l o mocy 16%, praca na sekcji 2,5 kW (ok. 2150 W pary po stratach), odbiór 20 ml/min, koniec serca przy 84°C w buforze, kolumna bez pierścieni. Policzono 300 wariantów założeń, ze spływem po ściance. **To obliczenia, a nie pomiary.**

| | Najczęściej | 9 na 10 wariantów |
|---|---|---|
| Serce | 6,8 l | 6,1–7,6 l |
| Czas od zagotowania | 7,7 h | 6,8–8,7 h |
| Średnia moc serca | 96,6% | 96,2–96,9% |

**Kiedy kończyć serce:** gdy termometr T10 w dolnym module wzrośnie o 1°C albo bufor dojdzie do 84°C. Liczy się pierwszy sygnał.

**Zalewanie:** na 2,5 kW kolumna zalewa się w ok. 5% wariantów. Gdy zacznie pluć, wyłącz grzanie, zamień przewody sekcji i pracuj na 2 kW. Serca będzie tyle samo, ale ryzyko, że trafi do niego ponad 5 mg fuzli na litr alkoholu, rośnie z 16% do 29%.

**Pierścienie:** zmniejszają to ryzyko na 2,5 kW z 16% do 11%, ale zalanie zdarza się wtedy w 17–24% wariantów zamiast w 5%. Dlatego są tylko opcją. To wynik dla paska, który dolega do rury ze szczeliną do 0,10 mm i zawraca ok. 48% cieczy ze ścianki. Przy szczelinie 0,2 mm zawraca już tylko ok. 17%. Nikt tego nie zmierzył. Sprawdzisz to próbą z wodą ze strony 12 zeszytu.

Pierwsza symulacja liczyła 2200 W pary, czyli trochę ponad 2,5 kW z gniazdka, i dawała 7,1, 7,0 i 6,8 l serca przy 15, 20 i 24 ml/min. Druga przy tych samych założeniach daje prawie to samo.

Czego nie wiadomo:

- **Wysokość półki** dla tych sprężynek w rurze 63,5 mm. To najważniejsza niewiadoma dla tempa odbioru.
- **Ilość fuzli.** Zależnie od założeń wychodzi od prawie zera do ok. 20 mg/l, więc symulacja nie dowodzi czystości. Pokaże ją dopiero chromatograf.
- **Spływ po ściance** i to, ile naprawdę dają pierścienie.
- **Równość zraszania** w OLM i pod głowicą oraz pienienie w buforze.

Pełna lista jest na stronie 31 zeszytu.

## Jak uruchomić

**Model 3D.** Otwórz `model/K63_R49_kompletna.py` w FreeCAD i wybierz Makro → Wykonaj. Domyślnie powstaje wersja z prostym OLM. Żeby zbudować pełny, wpisz wcześniej w konsoli Pythona w FreeCAD `OLM = "PELNY"`. Model nie ma pierścieni. Żeby je dodać, zmień w pliku `PIER_TYP = "BRAK"` na `"PASEK"` albo `"DRUT"`.

**Druga symulacja.** Pojedyncze gotowania liczą się kilkanaście sekund, tabele z raportu ok. 10 minut na 4 rdzeniach.

```
cd symulacja/symulacja_2
pip install -r requirements.txt
python uruchom.py
python tabele.py 300
```

**Pierwsza symulacja.** Wypisuje siedem wariantów dla 83 i 84°C w buforze.

```
cd symulacja
pip install -r requirements.txt
python K63_symulacja_R49.py
```

Sprawdzono z numpy 2.5 (druga) i 2.6 (pierwsza), scipy 1.18.1, thermo 0.6.1 i numba 0.68.1.

## Uwagi i wyniki

Uwagi do projektu zgłaszaj w zakładce Issues, najlepiej zanim ktoś zacznie ciąć blachę. Jeśli zbudujesz kolumnę, przydadzą się: moc z licznika, przepływ i temperatury wody, temperatury T10, OLM i bufora co 15 minut, tempo odbioru, ilość serca przy 83 i 84°C oraz wynik z chromatografu.

Bufor nad kotłem nie jest nowym pomysłem, na forach opisywano go co najmniej od 2014 r. Podziękowania dla osób, które podzieliły się tam pomiarami.
