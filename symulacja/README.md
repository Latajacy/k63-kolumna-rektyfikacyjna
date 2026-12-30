# Symulacje K63

**To obliczenia, a nie pomiary.** Aktualna wersja kolumny to R5.1, a R4.9 jest niższym wariantem.

| Folder | Co zawiera | Której wersji dotyczy |
|---|---|---|
| [1_pierwsza](1_pierwsza) | prosty model półkowy, strony 26–29 zeszytu R4.9 | R4.9, 2200 W pary, czyli trochę ponad 2,5 kW z gniazdka |
| [2_gotowanie](2_gotowanie/RAPORT.md) | dokładniejszy model całego gotowania i raport | R4.9. Tabele dla 2,5 kW są na początku raportu, dalsza część liczy 2 kW i jest tak oznaczona |
| [3_pierscienie](3_pierscienie/WYNIKI.md) | pierścienie na ściance, opcja do sprawdzenia | R4.9 |
| [4_kolumna_2800](4_kolumna_2800/WYNIKI.md) | wyniki dla nowej kolumny, [wysokość złoża](4_kolumna_2800/WYSOKOSC.md), [sito stożkowe](4_kolumna_2800/SITO_STOZKOWE.md) i [OLM na rurze 63,5](4_kolumna_2800/OLM_63.md) | **R5.1** i R5.0, z porównaniem do R4.9 |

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

cd ../4_kolumna_2800
python r50.py 300                # wyniki dla R5.1, ok. 6 minut
python dogrzewacze.py 300        # ciepło palców w buforze, zakresy, ok. 4 minuty
python olm63.py                  # przepływ pary w OLM, kilka sekund
```

Liczby w folderach 1, 2 i 3 powstały bez ciepła, które palce parowe oddają cieczy w buforze, więc ilość serca jest tam zawyżona o ok. 0,2 l. W wynikach dla R5.1 to ciepło jest wliczone.

Czasy podano dla 4 rdzeni. Sprawdzono z numpy 2.5, scipy 1.18.1, thermo 0.6.1 i numba 0.68.1.
