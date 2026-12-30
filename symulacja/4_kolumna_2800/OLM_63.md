# K63 R5.1: czy OLM na rurze 63,5 się nie zaleje

Grudzień 2026. **To obliczenia, a nie pomiary.**

**Wniosek.** Przy pracy na 2,5 kW wąski OLM nie powinien się zalać. Sprężynki zalewają się wcześniej, zwykle przy ok. 2,75 kW. Podczas wrzenia nie może jednak grzać 4,5 kW.

Od R5.1 prosty OLM jest z tej samej rury co kolumna. Ma komin 40 × 1, daszek Ø 46 i jeziorko głębokie na 12 mm. W R5.0 był na rurze 104, a nad otworem odbioru stało tylko ok. 2 mm cieczy, więc do odbioru mogła dostawać się para.

| Moc grzałki | Para w kominie | Para obok daszka | Opór pary | Wskaźnik zalewania |
| --- | --- | --- | --- | --- |
| **2500 W** | 1,4 m/s | 1,3 m/s | 0,6 mm cieczy | **0,48** |
| 4500 W | 2,7 m/s | 2,5 m/s | 2,3 mm cieczy | 0,67 |

- **Wskaźnik zalewania** to liczba Wallisa w najciaśniejszym miejscu, czyli obok daszka. Ciecz przestaje spływać zwykle przy 0,7–0,8, a ostrożnie licząc przy 0,6.
- **Moc graniczna:** 3,7 kW przy ostrożnej granicy 0,6 i 4,9 kW przy 0,7.
- **Dla porównania OLM na rurze 104** miał wskaźnik 0,30, więc nowy ma mniejszy zapas.
- **Straty ciepła kolumny** przyjęto na 350 W.
- **Opór pary** jest dużo mniejszy niż głębokość jeziorka, więc para nie powinna wypychać cieczy.

Czy ciecz rozlewa się równo i czy stoi na właściwej wysokości, sprawdzisz próbą 4 ze strony 24 zeszytu.

Kod: `python olm63.py`. Program pokazuje też komin 42 × 1 i poprzedni OLM.
