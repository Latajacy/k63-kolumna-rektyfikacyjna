# Symulacje K63

**To obliczenia, a nie pomiary.** Aktualny projekt pracuje na 2,5 kW, bez pierścieni na ściance.

| Folder | Co zawiera | Czy aktualne |
|---|---|---|
| [1_pierwsza](1_pierwsza) | prosty model półkowy, strony 26–29 zeszytu | tak. Liczy 2200 W pary, czyli trochę ponad 2,5 kW z gniazdka |
| [2_gotowanie](2_gotowanie/RAPORT.md) | dokładniejszy model całego gotowania i raport | tak. Tabele dla 2,5 kW są na początku raportu, dalsza część liczy 2 kW i jest tak oznaczona |
| [3_pierscienie](3_pierscienie/WYNIKI.md) | pierścienie na ściance: pasek, drut i obręcz z ząbkami | tak, ale to tylko opcja do sprawdzenia |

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
python moc.py 300                # wyniki dla 2 i 2,5 kW, kilka minut
python tabela_szczeliny.py 300   # skuteczność pierścieni, ok. 3 minuty
```

Czasy podano dla 4 rdzeni. Sprawdzono z numpy 2.5, scipy 1.18.1, thermo 0.6.1 i numba 0.68.1.
