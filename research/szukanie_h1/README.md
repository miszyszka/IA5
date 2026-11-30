# Szerokie przeszukanie H1 — 2026-11-30

Ta sama metoda co `research/szukanie_d1/`, na świecach H1 Yahoo (2024-10 → 2026-11, warstwa czyszczenia silnika), 8 par,
wejście tylko na świecy otwartej 07–16 czasu polskiego (B11), R = ruch / ATR24, po spreadzie, przerwy i świece
uzupełnione anulują transakcję (B12).

## 1. Przeszukanie na ślepo — wynik: szum
`search_h1.py`: 145 warunków (zmiany ceny 1–120 h, odległość od SMA 6–240 h, RSI, IBS, zakres, zmienność, ER, serie,
wybicia, poziomy dnia i wczoraj, zakres Azji, godzina wejścia 7–16, dzień tygodnia, siła walut 6–120 h, **tło D1**:
siła/zmiana 60 i 250 dni, odległość od SMA20 D1) pojedynczo i parami × trzymanie 1–24 h × long/short/symetrycznie
= **186 696 reguł**, ocena na tygodniowym wyniku portfela. `h1_thresh.py` — przy każdym progu prawdziwe dane dają tyle
„zwycięzców”, co 45–50% przebiegów zerowych (np. t ≥ 2/1,5: 8 vs mediana 6, p90 47). Ocalałe reguły są rozproszone
(godzina 9, RSI6, …) — nie tworzą rodziny. **2 lata H1 nie wystarczą, by przeszukanie na ślepo odróżniło przewagę od
przypadku.**

## 2. Testy ustalone z góry — `h1_prereg.py` (28 testów, Bonferroni |t| ≥ 3,12)

| test   | regula                                            | wejscie   |    n |   sr_R |     t |
|:-------|:--------------------------------------------------|:----------|-----:|-------:|------:|
| A      | ret60≥0.8 & dsma20≤0.3                            | 8:00      |   49 |   0.36 |  1.58 |
| A      | ret60≥0.8 & dsma20≤0.3                            | 12:00     |   50 |   0.38 |  1.46 |
| A      | ret60≥0.8 & dsma20≤0.3                            | 16:00     |   50 |   0.38 |  1.61 |
| A      | sila60≥0.7 & dsma20≤0.1                           | 8:00      |   25 |   0.26 |  0.5  |
| A      | sila60≥0.7 & dsma20≤0.1                           | 12:00     |   25 |   0.36 |  0.71 |
| A      | sila60≥0.7 & dsma20≤0.1                           | 16:00     |   25 |   0.31 |  0.66 |
| A      | sila250≥0.8 & dsma10≤0.2                          | 8:00      |   96 |   0.42 |  2.44 |
| A      | sila250≥0.8 & dsma10≤0.2                          | 12:00     |   97 |   0.47 |  2.92 |
| A      | sila250≥0.8 & dsma10≤0.2                          | 16:00     |   92 |   0.54 |  3.26 |
| A      | ret250≥0.9 & ret3≤0.1                             | 8:00      |   31 |   0.15 |  0.52 |
| A      | ret250≥0.9 & ret3≤0.1                             | 12:00     |   28 |   0.15 |  0.54 |
| A      | ret250≥0.9 & ret3≤0.1                             | 16:00     |   28 |   0.15 |  0.58 |
| A      | ret60≥0.8 & rsi3≤0.25                             | 8:00      |   64 |   0.15 |  0.74 |
| A      | ret60≥0.8 & rsi3≤0.25                             | 12:00     |   64 |   0.13 |  0.62 |
| A      | ret60≥0.8 & rsi3≤0.25                             | 16:00     |   58 |   0.11 |  0.52 |
| A      | ret120≥0.7 & dsma10≤0.05                          | 8:00      |   31 |   0.18 |  0.38 |
| A      | ret120≥0.7 & dsma10≤0.05                          | 12:00     |   31 |   0.24 |  0.49 |
| A      | ret120≥0.7 & dsma10≤0.05                          | 16:00     |   31 |   0.2  |  0.44 |
| B      | dsila60≥0.7 & dsma24(H1)≤0.1                      | 7–16      |  585 |  -0.27 | -1.44 |
| B      | dsila60≥0.7 & dsma24(H1)≤0.2                      | 7–16      | 1019 |  -0.15 | -1.08 |
| B      | dsila60≥0.7 & dsma48(H1)≤0.1                      | 7–16      |  433 |  -0.21 | -0.93 |
| B      | dsila60≥0.7 & dsma48(H1)≤0.2                      | 7–16      |  755 |  -0.2  | -1.21 |
| B      | dret60≥0.7 & dsma24(H1)≤0.1                       | 7–16      |  626 |  -0.25 | -1.35 |
| B      | dret60≥0.7 & dsma24(H1)≤0.2                       | 7–16      | 1059 |  -0.14 | -1.07 |
| B      | dret60≥0.7 & dsma48(H1)≤0.1                       | 7–16      |  460 |  -0.06 | -0.27 |
| B      | dret60≥0.7 & dsma48(H1)≤0.2                       | 7–16      |  804 |  -0.11 | -0.75 |
| C      | zakres Azji — wybicie, TP=SL=1 ATR24, max 12 h    | 8–10      | 3712 |  -0.14 | -7.62 |
| C      | zakres Azji — odwrocenie, TP=SL=1 ATR24, max 12 h | 8–10      | 3712 |  -0.17 | -8.28 |

- **A** — reguła D1 z wejściem na H1 o 8/12/16: 18/18 dodatnich, godzina prawie bez znaczenia; najmocniejsza
  (siła roczna + cofnięcie pod SMA10) t 2,4–3,3. Uwaga: ten okres pokrywa się z latami 2022–2026 badania D1, więc to
  dowód, że wykonanie na H1 nie zjada przewagi, a nie niezależne potwierdzenie.
- **B** — ten sam mechanizm w skali godzin: 8/8 ujemnych — na krótkich ruchach spread zjada przewagę.
- **C** — zakres Azji na otwarciu Londynu (wybicie i odwrócenie): wyraźnie ujemne (t ≈ −8).

## Wniosek
Przewaga jest w ruchach kilkudniowych; H1 służy do wyboru momentu wejścia. Strategia:
`strategies/examples/cofniecie_w_trendzie_waluty_h1.py` (`EXECUTE = "H1"`, `ENTRY_HOUR = 12`).
