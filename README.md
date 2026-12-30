# K63: kolumna rektyfikacyjna 63,5 mm z buforem i OLM

Projekt kolumny do wykonania w warsztacie z TIG-iem: rysunki, model 3D do FreeCAD i symulacja procesu. Wersja R4.9, grudzień 2026.

> [!WARNING]
> **To są obliczenia, a nie pomiary.** Nikt jeszcze tej kolumny nie zbudował. Wydajność, czas i czystość podane niżej pochodzą z symulacji, a wymiary sprawdzono tylko w modelu 3D.

> [!CAUTION]
> **Nie uruchamiaj kolumny bez automatycznego odcięcia grzania przy braku wody.** Z obliczeń wynika, że po zaniku wody para zaczyna uciekać już po ok. 20 sekundach, a pary alkoholu są łatwopalne. Człowiek nie zdąży zareagować. Odcięcie trzeba dobrać, podłączyć i sprawdzić próbą na wodzie, zanim do kotła trafi alkohol.

![Kolumna, widok z przodu](dokumentacja/rzuty/K63-00_kolumna_widok_z_przodu.png)

## Dane w skrócie

| | |
|---|---|
| Kocioł | 70 l, wsad 35–55 l, w kotle zawsze co najmniej 25 l |
| Grzałka | 3500 W do rozgrzewania, praca do 2700 W |
| Rura kolumny | 63,5 × 1,5 mm, złącza clamp 2,5 cala |
| Wysokość | 2671 mm z prostym OLM, 2699 mm z pełnym |
| Bufor | ok. 2,6 l, na kotle, z wypełnieniem w kominie |
| Wypełnienie | sprężynki pryzmatyczne, ok. 5,5 l |
| Skraplacz | rura karbowana DN12, jeden kawałek 7 m |
| Materiał | stal nierdzewna 304 lub 316L |

OLM to moduł, z którego odbiera się ciecz z półki pod górnym odcinkiem wypełnienia. Są dwie wersje: prosta (80 mm) i pełna (108 mm). Do pierwszej kolumny polecana jest prosta.

## Co jest w repozytorium

| Plik | Zawartość |
|---|---|
| [Zeszyt warsztatowy](dokumentacja/K63_R49_zeszyt_warsztatowy.pdf) | 31 stron A4. **Zacznij tutaj.** Strony 2–25: wymiary, lista cięcia, zakupy, montaż i próby. Strony 26–31: założenia, wyniki obliczeń, źródła |
| [Rysunki techniczne](dokumentacja/K63_R49_rysunki_techniczne.pdf) | 5 arkuszy A3 |
| [Rzuty i przekroje](dokumentacja/rzuty) | te same rysunki jako osobne obrazki PNG |
| [Model 3D](model/K63_R49_kompletna.py) | makro FreeCAD, które buduje całą kolumnę |
| [Symulacja](symulacja/K63_symulacja_R49.py) | przebieg procesu w Pythonie |

Szablony z zeszytu drukuj w skali 100% i sprawdź linijkę kontrolną.

## Bezpieczeństwo

1. **Brak wody oznacza brak grzania.** Czujnik przepływu (próg ok. 0,7 l/min) i termostat w pokrywie głowicy (60°C) mają rozłączać stycznik grzałki. Po powrocie wody grzanie nie może włączyć się samo. Schemat jest na stronie 23 zeszytu, próby odcięcia na stronie 24. Progi pochodzą z obliczeń, więc potwierdź je próbą.
2. **Odpowietrzenie głowicy jest zawsze otwarte.** Bez zaworu, korka i zagięć, z wężem wyprowadzonym na zewnątrz budynku.
3. **Grzałka zawsze pod cieczą.** W kotle ma zostać co najmniej 25 l.
4. **Bez ognia i iskier.** Działająca wentylacja, gaśnica proszkowa lub CO₂ pod ręką. Pracującej kolumny nie zostawia się samej.
5. **Elektrykę podłącza osoba z uprawnieniami.** Osobny obwód, różnicówka 30 mA, uziemiony kocioł i każdy moduł kolumny.
6. **Nie otwieraj spustu kotła ani bufora na gorąco.**
7. **Pierwszy rozruch tylko na wodzie.** Alkohol dopiero wtedy, gdy wszystkie próby ze strony 24 wyjdą dobrze.

Pełna lista zasad jest na stronie 2 zeszytu. Części do odcięcia grzania są na liście zakupów na stronie 6.

## Prawo

W Polsce wyrób alkoholu etylowego wymaga wpisu do rejestru prowadzonego przez KOWR. Destylacja na własny użytek też nie jest z tego zwolniona ([informacja ministerstwa](https://www.gov.pl/web/rolnictwo/rejestr-przedsiebiorcow2)). Przed użyciem sprawdź aktualne przepisy, a poza Polską prawo swojego kraju.

## Wyniki z symulacji

Wsad 55 l o mocy 16%, 2200 W do pary, wysokość półki 55 mm. Serce ma moc 96,5% i jest zbierane do chwili, gdy bufor osiągnie 84°C.

| Tempo odbioru | Serce | Czas od zagotowania |
|---|---|---|
| 15 ml/min | 7,1 l | 9,8 h |
| 20 ml/min | 7,0 l | 7,8 h |
| 24 ml/min | 6,8 l | 6,7 h |

Czego nie wiadomo:

- **Wysokość półki** dla tych sprężynek w rurze 63,5 mm. To najważniejsza niewiadoma dla tempa odbioru.
- **Ilość fuzli.** Zmiana ich lotności o 20% zmienia wynik kilkanaście razy i więcej, więc symulacja nie dowodzi czystości. Pokaże ją dopiero chromatograf.
- **Równość zraszania** w OLM i pod głowicą oraz pienienie w buforze.

Pełna lista jest na stronie 31 zeszytu.

## Jak uruchomić

**Model 3D.** Otwórz `model/K63_R49_kompletna.py` w FreeCAD i wybierz Makro → Wykonaj. Domyślnie powstaje wersja z prostym OLM. Żeby zbudować pełny, wpisz wcześniej w konsoli Pythona w FreeCAD `OLM = "PELNY"`.

**Symulacja.**

```
cd symulacja
pip install -r requirements.txt
python K63_symulacja_R49.py
```

Program wypisuje siedem wariantów dla 83 i 84°C w buforze. Sprawdzono z numpy 2.6.0, scipy 1.18.1 i thermo 0.6.1.

## Uwagi i wyniki

Uwagi do projektu zgłaszaj w zakładce Issues, najlepiej zanim ktoś zacznie ciąć blachę. Jeśli zbudujesz kolumnę, przydadzą się: moc z licznika, przepływ i temperatury wody, temperatury OLM i bufora co 15 minut, tempo odbioru, ilość serca przy 83 i 84°C oraz wynik z chromatografu.

Bufor nad kotłem nie jest nowym pomysłem, na forach opisywano go co najmniej od 2014 r. Podziękowania dla osób, które podzieliły się tam pomiarami.
