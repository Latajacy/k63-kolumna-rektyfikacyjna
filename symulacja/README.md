# Symulacje K63

**To obliczenia, a nie pomiary.** Aktualna wersja kolumny to R5.1, a R4.9 jest niższym wariantem.

| Folder | Co zawiera | Której wersji dotyczy |
|---|---|---|
| [1_pierwsza](1_pierwsza) | prosty model półkowy, strony 26–29 zeszytu R4.9 | R4.9, 2200 W pary, czyli trochę ponad 2,5 kW z gniazdka |
| [2_gotowanie](2_gotowanie/RAPORT.md) | dokładniejszy model całego gotowania i raport | R4.9. Tabele dla 2,5 kW są na początku raportu, dalsza część liczy 2 kW i jest tak oznaczona |
| [3_pierscienie](3_pierscienie/WYNIKI.md) | pierścienie na ściance, opcja do sprawdzenia | R4.9 |
| [5_bufor](5_bufor/WYNIKI.md) | **aktualne wyniki**, bufor bez palców parowych, porównanie buforów i pompa gazowa | **R5.1**, z porównaniem do R4.9 |
| [4_kolumna_2800](4_kolumna_2800/WYNIKI.md) | starsze wyniki, jeszcze z palcami parowymi, [wysokość złoża](4_kolumna_2800/WYSOKOSC.md), [sito stożkowe](4_kolumna_2800/SITO_STOZKOWE.md) i [OLM na rurze 63,5](4_kolumna_2800/OLM_63.md) | R5.0 i pierwsze pliki R5.1, z porównaniem do R4.9 |

## Uruchomienie

```
cd symulacja
pip install -r requirements.txt

cd 1_pierwsza
python K63_symulacja_R49.py      # siedem wariantów, 83 i 84°C w buforze

cd ../2_gotowanie
python uruchom.py                # pojedyncze gotowania, kilkanaście sekund
python tabele.py 300             # spływ po ściance na 2 kW, ok. 10 minut

cd ../3_pierscienie
python moc.py 300                # wyniki dla R4.9 na 2 i 2,5 kW, kilka minut
python tabela_szczeliny.py 300   # skuteczność pierścieni, ok. 3 minuty

cd ../5_bufor
python bufor.py 300 0            # wyniki dla R5.1, ok. minuty
python bufor.py 300              # wszystkie 14 układów, ok. 10 minut
python proby.py                  # model pompy porównany z próbami z forum

cd ../4_kolumna_2800
python r50.py 300                # wyniki dla R5.1, ok. 6 minut
python dogrzewacze.py 300        # ciepło palców w buforze, zakresy, ok. 4 minuty
python olm63.py                  # przepływ pary w OLM, kilka sekund
```

Ilość serca w folderach 1–4 jest starsza. W folderach 1, 2 i 3 model nie liczył ciepła, które bufor dostaje z pary, a w folderze 4 przyjmował je z góry. Dokładnie liczy je dopiero folder 5. Dla R4.9 z palcami wychodzi tam 5,8 l, a bez palców 6,6 l.

Czasy podano dla 4 rdzeni. Sprawdzono z numpy 2.5, scipy 1.18.1, thermo 0.6.1 i numba 0.68.1.
