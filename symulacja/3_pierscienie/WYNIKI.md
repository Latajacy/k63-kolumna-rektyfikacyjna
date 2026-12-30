# Pierścienie na ściance: opcja do sprawdzenia

Grudzień 2026. Liczby dotyczą niższej kolumny K63 R4.9, ze 120 cm złoża pod OLM. Dla R5.0 pierścieni nie policzono. **To obliczenia, a nie pomiary.** Podstawowy projekt nie ma pierścieni.

Część cieczy spływa w kolumnie po ściance zamiast po sprężynkach i psuje rozdział. Pięć niespawanych pierścieni w złożu ma ją zawracać do środka. Policzono trzy wersje: pasek, drut i obręcz z ząbkami.

- **Pierścień musi dolegać do rury.** Przy szczelinie 0,2 mm zawraca już tylko 11–25% cieczy.
- **Najlepiej wypada obręcz z ząbkami.** Zawraca najwięcej cieczy, a parze zostawia tyle samo miejsca co pasek.
- **Każdy pierścień przybliża zalanie.** Na 2,5 kW szansa zalania rośnie z 5% do 17–24%, na 2 kW zostaje poniżej 1%.
- **Trzy stożki zostają.** Pierścienie są dodatkiem do nich, a nie zamiast nich.
- **Pierwszy przebieg zrób bez pierścieni,** drugi z nimi, na tej samej mocy i z tym samym tempem odbioru.

![Przekroje paska i obręczy z ząbkami, rozwinięcie paska z ząbkami i szansa zalania zależnie od mocy](pierscien_z_zabkami.png)

## Trzy wersje

| | Pasek | Drut | Obręcz z ząbkami |
| --- | --- | --- | --- |
| Materiał | stal 304, 3 × 1,5 mm | sprężynowy 1.4310, Ø 2 mm | blacha 304, 0,5 mm |
| Długość | 183 mm | 182 mm | 186 mm, szerokość 6,5 mm |
| Zwinięty na zewnątrz | Ø 61,5 mm | Ø 61–61,5 mm | Ø 61,5 mm |
| Zostaje dla pary | 90% | 87% | 90% |

Miejsca: Z1 i Z2 na 210 i 410 mm od dołu modułu, Z4 na 150 mm. Wszystkie trzy wersje, szablon obręczy 1:1 i sposób sprawdzenia są na stronie 33 [zeszytu R4.9](../../R4.9_nizsza/dokumentacja/K63_R49_zeszyt_warsztatowy.pdf). W modelu 3D wybiera je ustawienie `PIER_TYP`: `"ZABKI"`, `"PASEK"` albo `"DRUT"`.

**Jak zrobić obręcz z ząbkami:**

- 30 ząbków co 6,2 mm. Wcięcia mają 3 mm i kończą się 0,5 mm przed linią gięcia.
- Najpierw zwiń pasek, potem odegnij ząbki do środka, 60° od poziomu. Końce spadają 3 mm poniżej obręczy, 2,2 mm od ścianki.
- Do rury dolega sama obręcz wysokości 3 mm. Cały pasek pochylony dotykałby jej tylko krawędzią blachy i łatwiej by przeciekał.
- Docisk do rury jest ok. 28 razy słabszy niż paska 1,5 mm, razem ok. 0,35 N. Pierścień utrzyma się pod własnym ciężarem, ale wkładaj go ostrożnie i dosypuj sprężynki garściami.

## Ile cieczy ze ścianki zawraca pierścień

Praca na 2,5 kW. Pierwsza liczba to mediana z 300 wariantów, w nawiasie zakres dla 90% z nich.

| Największa szczelina | Pasek | Drut | Obręcz z ząbkami |
| --- | --- | --- | --- |
| 0,05 mm | 57% (35–74) | 50% (29–66) | 80% (69–88) |
| 0,10 mm | 48% (30–64) | 34% (19–52) | 68% (59–78) |
| 0,15 mm | 31% (15–45) | 17% (4–32) | 46% (26–58) |
| 0,20 mm | 17% (3–30) | 11% (2–24) | 25% (4–38) |
| 0,30 mm | 11% (3–23) | 8% (2–19) | 17% (3–29) |

Na 2 kW i przy szczelinie 0,10 mm wychodzi trochę mniej: pasek 44%, drut 30%, ząbki 64%.

**Dlaczego szczelina decyduje.** Film cieczy na ściance ma ok. 0,07–0,10 mm grubości, a przepływ przez szczelinę rośnie z trzecią potęgą jej szerokości.

**Dlaczego nawet dolegający pasek nie zbiera wszystkiego.** Ciecz schodzi z niego tylko tam, gdzie dotyka go sprężynka. Reszta zawija pod spód i wraca na ściankę: przy pasku 16–59%, najczęściej 34%, a przy ząbkach 3–15%, najczęściej 9%.

**Owalna rura psuje pasek i obręcz tak samo.** Gdy średnica różni się o 0,2 mm w dwóch kierunkach, szczelina rośnie z 0,05 do ok. 0,12 mm, a przy 0,4 mm do ok. 0,22 mm.

## Zalewanie

| Moc z gniazdka | Bez pierścieni: obciążenie | Bez pierścieni: szansa zalania | Z pierścieniami: obciążenie | Z pierścieniami: szansa zalania |
| --- | --- | --- | --- | --- |
| 2000 W | 60% | 0,1% | 67–69% | poniżej 1% |
| 2200 W | 67% | 0,5% | 74–77% | 3–5% |
| **2500 W** | 78% | **5%** | 86–89% | **17–24%** |
| 2700 W | 85% | 15% | 94–97% | 35–44% |

Obciążenie to procent mocy, przy której kolumna się zalewa. Pasek i ząbki wypadają tak samo. Niższa liczba obejmuje samo zwężenie, wyższa także ciecz skupioną pod krawędzią pierścienia.

To raczej ostrożny szacunek, bo zwężenie ma 3–6 mm wysokości, mniej więcej tyle co jedna sprężynka.

**Tabela nie obejmuje sit:** płaskie sita pod sprężynkami mają ok. 65% otworów i gdy sprężynki zatkają oczka, zalanie na 2,5 kW może w najgorszym razie dojść do 86%. To najgorsza granica, a nie wynik oczekiwany.

## Ile to daje w sercu

Wsad 55 l o mocy 16%, trzy stożki, szczelina 0,10 mm, odbiór 20 ml/min. Ryzyko oznacza ponad 5 mg fuzli na litr alkoholu.

| Kończysz, gdy | 2,5 kW, same stożki | 2,5 kW, + pasek | 2,5 kW, + ząbki | 2 kW, same stożki | 2 kW, + pasek |
| --- | --- | --- | --- | --- | --- |
| TB = 84°C | 16% | 11% | 8% | 29% | 22% |
| T10 wzrośnie o 1°C | 13% | 10% | 9% | 20% | 17% |
| pierwszy z tych dwóch sygnałów | 13% | 9% | 7% | 20% | 16% |
| TB = 85°C | 21% | 15% | 11% | 45% | 36% |

Litrów i czasu pierścienie nie zmieniają: 6,8 l w 7,7 h na 2,5 kW i 6,7 l w 7,6 h na 2 kW. Przy szybszym odbiorze, 25 ml/min z paskami na 2,5 kW, serce trwa 6,5 h od zagotowania, a ryzyko rośnie do 19%. Bez pierścieni byłoby to 24%. Te zyski liczą się tylko wtedy, gdy kolumna się nie zaleje.

## Ile pierścieni i gdzie

Porównanie układów na 2,5 kW i 20 ml/min, koniec serca przy 84°C w buforze. Pierścienie to obręcze z ząbkami przy szczelinie do 0,10 mm.

| Układ | Ryzyko ponad 5 mg/l fuzli | Szansa zalania |
| --- | --- | --- |
| **trzy stożki, bez pierścieni (podstawa)** | **16%** | **5%** |
| trzy stożki i 5 pierścieni w złożu | 8% | 17–24% |
| dwa stożki, na złączu Z1/Z2 nic | 22% | 5% |
| dwa stożki i pierścień na złączu Z1/Z2 | 18% | 5% |
| to samo i jeden pierścień w środku Z1 | 14% | 17–24% |
| dwa stożki, 5 pierścieni w złożu i jeden na złączu | 8% | 17–24% |

Dwa stożki to te w głowicy i pod OLM.

- **Środkowego stożka nie warto usuwać.** Leży w pustym miejscu między modułami, więc nie dławi kolumny, o ile sprężynki go nie dotykają. Bez niego ryzyko rośnie z 16% do 22%, a z pierścieniem w jego miejscu do 18%.
- **Jeden pierścień w złożu zalewa kolumnę tak samo jak pięć,** bo decyduje najwęższe miejsce.
- **Cieńszy pierścień pomaga tylko częściowo.** Obręcz z blachy 0,3 mm z krótszymi ząbkami daje 13–18% szans zalania.

Różnice rzędu 2 punktów to szum losowania.

## Czego nie wiadomo

- **Ile cieczy naprawdę płynie po ściance.** Przyjęto 10–45%. Pokaże to próba z wodą ze strony 12 zeszytu R4.9, z pierścieniami i bez.
- **Jak ciecz schodzi z pierścienia na sprężynki.** Przyjęto styki co 3,8–7,6 mm i zasięg każdego 0,8–2,3 mm, z napięcia powierzchniowego etanolu. Dla ząbków przyjęto do 8% ucieczki przez dna wcięć i do 10% zawijania na czubkach.
- **Granica zalania.** Przyjęto 2750 W z rozrzutem 13%, przeliczone z danych producenta sprężynek.

Skąd pomysł: takich pierścieni użyto w [kolumnie etanol–woda o średnicy 213 mm, co 200 mm](https://bcc.bas.bg/BCC_Volumes/Volume_42_Number_3_2010/Volume_42_Number_3_2010_PDF/BCC2010-42-3-new.pdf). W kolumnie 150 mm z innym wypełnieniem blaszki z ząbkami [poprawiły wymianę masy nawet o 60%](https://www.aidic.it/cet/18/69/009.pdf), ale ta praca nic nie podaje o zalewaniu. Dla rury 60 mm ze sprężynkami pomiaru nie znaleziono.

## Jak to policzyć

| Program | Co liczy |
| --- | --- |
| `python tabela_szczeliny.py` | ile cieczy zawraca pasek, drut i obręcz z ząbkami |
| `python moc.py` | serce, czas i ryzyko fuzli na 2 i 2,5 kW, z pierścieniami i bez |
| `python uklady.py` | porównanie układów stożków i pierścieni na 2,5 kW |
| `python licz.py` | geometria ząbków, przyleganie, zalewanie i ryzyko fuzli przy różnych szczelinach |
| `python kontakt.py` | przyleganie idealnie okrągłego paska |

Po nazwie programu można dopisać liczbę wariantów, na przykład `python moc.py 40`. Przy małej liczbie wyniki są zgrubne. Pasek i obręcz z ząbkami wychodzą z `tabela_szczeliny.py` tak jak w tabeli powyżej, z dokładnością do 1 punktu procentowego. Dla drutu program liczy powrót cieczy prościej i daje o 1–5 punktów mniej niż tabela. Programy korzystają z modelu gotowania z folderu [2_gotowanie](../2_gotowanie), więc pobierz cały folder `symulacja`.
