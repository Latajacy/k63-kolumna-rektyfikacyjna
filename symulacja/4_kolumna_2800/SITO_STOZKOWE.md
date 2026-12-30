# K63: sito podpierające, które kieruje ciecz do środka

Grudzień 2026. **To obliczenia, a nie pomiary.** Liczby dotyczą 120 cm złoża pod OLM, czyli R4.9. Wyniki dla R5.0 są w [osobnym pliku](WYNIKI.md). Wsad 55 l 16%, 2500 W, odbiór 20 ml/min. Ciepło, które palce parowe oddają cieczy w buforze, nie jest tu wliczone.

**Wniosek.** Sito wygięte w stożek czubkiem w dół może zastąpić środkowy stożek. Ryzyko fuzli wychodzi 18% zamiast 16%. Większy zysk jest gdzie indziej: stożek z siatki ma więcej otworów niż płaskie sito, a płaskie sito może być najciaśniejszym miejscem kolumny R4.9. Potrzebny kąt to 45–50°, płytkie wygięcie nie wystarczy.

## Czy ciecz spłynie po drutach

- **Od ok. 25–30° tak.** Druty siatki 3/0,5 falują ze spadkiem do ok. 13°, więc przy mniejszym kącie tworzą się dołki, w których ciecz stoi i kapie. Druty biegną w kratkę, a nie do czubka, dlatego najgorszy z nich ma spadek mniejszy niż sam stożek: 22° przy stożku 30° i 35° przy stożku 45°.
- **Struga utrzyma się pod drutem.** Jej ciężar to ok. 4% siły, z jaką trzyma ją napięcie powierzchniowe.
- **Wcześniejsze kapanie nie szkodzi**, jeśli kropla spadnie z dala od ścianki.
- **Sama siatka nie zbierze cieczy ze ścianki.** Robi to brzeg: pierścień z ząbkami albo gładki pierścień wchodzący pod sito, ze szczeliną do 0,10 mm.

## Ryzyko fuzli

| Układ | TB 84°C | TB 84°C albo T10 +1°C |
| --- | --- | --- |
| Trzy stożki z blachy | 16% | 13% |
| Dwa stożki i sito stożkowe na złączu, szczelina 0,10 mm | 18% | 14% |
| To samo, szczelina 0,30 mm | 21% | 17% |
| Dwa stożki, na złączu nic | 22% | 16% |

Serce i czas bez zmian: 6,8 l w 7,7 h. Sito przy szczelinie 0,10 mm kieruje do środka 71% cieczy ze ścianki (56–83%).

## Zalewanie na podporze

Nie wiadomo, jak mocno sprężynki zatykają oczka, dlatego podaję dwie granice. Lepsza: sprężynki nie wchodzą w oczka i sito nie przeszkadza (szansa zalania 5% przy 2500 W i 15% przy 2700 W). Gorsza: sito działa jak zwężenie samego złoża.

| Sito 3/0,5 z pierścieniem o otworze Ø57 | Otwory względem rury | Głębokość | Gorsza granica 2500 W | Gorsza granica 2700 W |
| --- | --- | --- | --- | --- |
| Płaskie | 65% | 0 | 86% | 95% |
| Stożek 30° | 75% | 16 mm | 58% | 77% |
| **Stożek 45°** | **92%** | **28 mm** | **14%** | **30%** |
| **Stożek 50°** | **100%** | **34 mm** | **5%** | **15%** |

- Kąt jest liczony od poziomu.
- Same oczka bez sprężynek są daleko od zalania, ok. jednej trzeciej granicy.
- Krzyżak pod sitem nie jest odjęty, więc każdy wariant wyjdzie trochę gorzej.
- Dotyczy to każdego płaskiego sita w kolumnie, nie tylko tego na złączu Z1/Z2.

## Co to zmienia w budowie

- Czubek sita nie może dotykać sprężynek niższego modułu. Dlatego górne sito niższego modułu dostaje ten sam kształt i leży równolegle pod spodem. Odstęp między modułami zostaje wtedy taki jak w R4.9 i nie ubywa złoża.
- Szew i czubek trzeba zrobić tak, żeby nie zasłaniały oczek.

## Czego nie wiem

Spływ po drutach to szacunek z teorii. Łatwo go sprawdzić bez grzania: wygiąć kawałek siatki, wstawić do rury i lać po ściance ok. 45 ml/min alkoholu. Woda ma większe napięcie powierzchniowe, więc pokaże to tylko w przybliżeniu.

Ryzyko fuzli policzyłem tym samym modelem co w [uklady.py](../3_pierscienie/uklady.py), a przekrój i kąt drutów w `sito.py`.
