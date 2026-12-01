# Raport strategii: z szerokiego przeszukania

Run `20261201-172356` · silnik 0.15.0 · kod `0e48d96b398f1927` · dane `68c7d1f447671a36`

## Werdykt: 🟢 ZIELONY — wszystkie testy zaliczone

| test | wynik | wartość |
|---|---|---|
| expectancy netto OOS > 0 | ✔ | 15.58 |
| percentyl benchmarku ≥ 95 | ✔ | 100.00 |
| PBO < 0,3 | ✔ | 0.05 |
| DSR ≥ 0,95 | ✔ | 0.97 |
| dodatni przy spreadzie ×1,5 | ✔ | 49.31 |

## Hipoteza

Z szerokiego przeszukania (230 tys. reguł D1, ocena na miesięcznych wynikach portfela, przebiegi zerowe,
research/szukanie_d1/). Waluta silna od 2–12 miesięcy, która chwilowo mocno spadła poniżej swojej krótkiej średniej, częściej
wraca do średniej, niż spada dalej — i lustrzanie dla słabej waluty, która chwilowo wzrosła. Płatnik: krótkie ruchy przeciw
trendowi to głównie realizacja zysków i zamykanie pozycji; duzi gracze trzymający trend dokupują na cofnięciu.
Wyjście: cel = średnia z dnia sygnału (powrót do średniej), bez stopu cenowego, najwyżej 20 dni handlu.
Trend 20-dniowy w przeszukaniu NIE działał — tylko 60–250 dni. Wersje = środek płaskowyżu, wybrane przed testem 2022–2026.

## Dane i model wykonania

- Pary: AUDUSD, EURGBP, EURJPY, EURUSD, GBPUSD, USDCAD, USDCHF, USDJPY; świece D1 od 1996-10-30 do 2026-11-30; źródło: yahoo.

- In-sample do 2019-05-24, out-of-sample (ostatnie 25%) od tej daty. Ranking i wybór wariantu tylko po IS. OOS tego okresu widziało już 10 wersji kodu strategii i 15 kandydatów eksploracji; ta strategia: 1 wersji. To dużo — OOS traci czystość; prawdziwym testem jest forward od zamrożenia (W4).

- Świece dzienne (D-058): sygnał na zamknięciu dnia (północ w Londynie), wejście na open następnego dnia; okno B11 nie dotyczy; wyjście na dowolnej świecy, także po nocy i weekendzie (D-032). TP i SL w tej samej świecy: przyjęty SL (pesymistycznie — świece D1 nie mówią, co padło pierwsze; transakcja z flagą `ambiguous`, B5) — na świecach dziennych ten pesymizm jest większy niż na H1: ciasne TP/SL w ATR dziennym często mieszczą się w jednej świecy..

- Spread raz na transakcję (pips): EURUSD 0.9, USDJPY 1.4, GBPUSD 1.5, EURGBP 1.7, AUDUSD 1.7, USDCHF 1.9, USDCAD 2, EURJPY 2.1. Swapy pominięte (O5) — liczba nocy i stres „koszt nocy” w walidacji (D-054).

- Jedna pozycja na parę naraz (B8).

- Świece H1 Yahoo po warstwie czyszczenia (D8, D-039): AUDUSD: odrzucone 149, uzupełnione 0 (luki ≤ 3 h), 0 przerw w danych (0 h); EURGBP: odrzucone 69, uzupełnione 0 (luki ≤ 3 h), 0 przerw w danych (0 h); EURJPY: odrzucone 235, uzupełnione 0 (luki ≤ 3 h), 1 przerw w danych (17 h); EURUSD: odrzucone 131, uzupełnione 0 (luki ≤ 3 h), 3 przerw w danych (20 h); GBPUSD: odrzucone 106, uzupełnione 0 (luki ≤ 3 h), 1 przerw w danych (3 h); USDCAD: odrzucone 118, uzupełnione 0 (luki ≤ 3 h), 0 przerw w danych (0 h); USDCHF: odrzucone 106, uzupełnione 0 (luki ≤ 3 h), 0 przerw w danych (0 h); USDJPY: odrzucone 278, uzupełnione 0 (luki ≤ 3 h), 6 przerw w danych (29 h). Transakcja nachodząca na przerwę w danych albo na świecę uzupełnioną jest anulowana; weekendy, święta i godziny, których brakuje we wszystkich parach, nie są przerwą (B12).

- Kapitał 10,000 USD, dźwignia 30:1, depozyt na pozycję: 2%, 5%, 10%; suma depozytów ≤ 100% kapitału.

- Zasady portfela (D-075): najwyżej 3 pozycji w jedną stronę na walutę.

## Skala przeszukiwania

- **Przetestowane warianty: 6** (6 wejścia × 1 wyjść).

- Pominięte sygnały, średnio na wariant: 1,191 (limit otwartych pozycji w parze), 0.7 (brak danych do wyjścia); 0 wejść w rozgrzewce ATR, 0 sygnałów poza oknem 07:00–17:00 czasu polskiego (B11), anulowane transakcje, średnio na wariant: 1.8 (przerwa w dostępie do danych), 0.0 (sygnał, wejście lub wyjście na świecy uzupełnionej) — D-032.

## Top 10 wariantów (ranking po IS, min. 30 transakcji IS)

| # | wyjście | parametry | IS trans. | IS śr. R | IS śr. pips | IS win % | OOS trans. | OOS śr. R | OOS śr. pips |
|---|---|---|---|---|---|---|---|---|---|
| 1 | poziomy TP/SL ze strategii, max 20 | cfg=5 | 236 | 0.54 | 68.73 | 72.0 | 127 | 0.17 | 15.58 |
| 2 | poziomy TP/SL ze strategii, max 20 | cfg=1 | 183 | 0.52 | 71.23 | 69.9 | 93 | 0.45 | 26.65 |
| 3 | poziomy TP/SL ze strategii, max 20 | cfg=3 | 339 | 0.36 | 49.33 | 70.8 | 172 | 0.19 | 10.47 |
| 4 | poziomy TP/SL ze strategii, max 20 | cfg=0 | 407 | 0.27 | 33.73 | 82.6 | 210 | 0.17 | 9.97 |
| 5 | poziomy TP/SL ze strategii, max 20 | cfg=4 | 473 | 0.20 | 28.14 | 74.2 | 259 | 0.08 | 9.46 |
| 6 | poziomy TP/SL ze strategii, max 20 | cfg=2 | 643 | 0.19 | 28.03 | 78.7 | 361 | 0.21 | 15.16 |

## Najlepszy wariant IS: poziomy TP/SL ze strategii, max 20 (cfg=5)

### Według pary

| para | transakcje | śr. pips | suma pips | win % |
|---|---|---|---|---|
| AUDUSD | 39 | 7.1 | 275.1 | 61.5 |
| EURGBP | 55 | 15.5 | 853.8 | 72.7 |
| EURJPY | 47 | 63.7 | 2 995.6 | 74.5 |
| EURUSD | 40 | 176.4 | 7 056.2 | 75.0 |
| GBPUSD | 45 | 82.9 | 3 728.6 | 73.3 |
| USDCAD | 38 | -24.9 | -945.3 | 44.7 |
| USDCHF | 44 | 8.3 | 365.1 | 68.2 |
| USDJPY | 55 | 70.4 | 3 869.5 | 70.9 |

### Według roku

| rok | transakcje | śr. pips | suma pips | win % |
|---|---|---|---|---|
| 2000 | 1 | 143.0 | 143.0 | 100.0 |
| 2001 | 2 | 224.5 | 448.9 | 100.0 |
| 2002 | 7 | 78.4 | 548.8 | 85.7 |
| 2003 | 6 | 67.8 | 407.1 | 66.7 |
| 2004 | 4 | 65.2 | 260.6 | 100.0 |
| 2005 | 4 | 19.0 | 75.8 | 50.0 |
| 2006 | 6 | 23.8 | 142.7 | 66.7 |
| 2007 | 10 | -86.2 | -861.6 | 70.0 |
| 2008 | 19 | 373.6 | 7 099.3 | 89.5 |
| 2009 | 28 | 81.2 | 2 273.7 | 71.4 |
| 2010 | 9 | 49.0 | 440.8 | 66.7 |
| 2011 | 12 | -42.6 | -511.2 | 58.3 |
| 2012 | 16 | 31.0 | 496.8 | 62.5 |
| 2013 | 21 | 94.3 | 1 980.6 | 81.0 |
| 2014 | 19 | 50.9 | 967.1 | 84.2 |
| 2015 | 18 | -9.2 | -164.7 | 55.6 |
| 2016 | 23 | 68.6 | 1 576.8 | 65.2 |
| 2017 | 14 | 45.9 | 642.7 | 78.6 |
| 2018 | 13 | 34.2 | 444.1 | 69.2 |
| 2019 | 11 | 8.4 | 92.0 | 54.5 |
| 2020 | 18 | -8.5 | -152.4 | 55.6 |
| 2021 | 17 | 57.1 | 970.9 | 76.5 |
| 2022 | 23 | 95.6 | 2 199.5 | 78.3 |
| 2023 | 12 | -45.5 | -546.2 | 50.0 |
| 2024 | 18 | -98.3 | -1 769.2 | 38.9 |
| 2025 | 21 | 34.2 | 717.7 | 61.9 |
| 2026 | 11 | 25.0 | 274.9 | 63.6 |

### IS i OOS

| próba | transakcje | śr. pips | suma pips | win % |
|---|---|---|---|---|
| IS | 236 | 68.7 | 16 219.4 | 72.0 |
| OOS | 127 | 15.6 | 1 979.2 | 61.4 |

### Kapitał

| depozyt | kapitał końcowy | zwrot % | CAGR % | max obsunięcie % | obsunięcie z otwartymi (MAE) % | Sharpe | pominięte (depozyt) | pominięte (limit walut) | pominięte (hamulec) |
|---|---|---|---|---|---|---|---|---|---|
| 2.0% | 20 936 | 109.4 | 2.9 | -14.2 | -20.7 | 0.50 | 0 | 18 | 0 |
| 5.0% | 54 517 | 445.2 | 6.7 | -32.6 | -47.7 | 0.49 | 0 | 18 | 0 |
| 10.0% | 173 015 | 1 630.2 | 11.5 | -61.1 | -79.9 | 0.47 | 0 | 18 | 0 |

### Czas trwania transakcji i pozycje otwarte (D-062)

Dni = dni kalendarzowe od wejścia (open świecy) do wyjścia. Pozycja **OTWARTA** nie zamknęła się do końca danych (2026-11-11): jej „wyjście” to wycena po ostatnim close, a dni liczą się do tej daty. Zamknięte: **363**, otwarte: **0** (razem 363).

| grupa | transakcje | min | mediana | średnia | p90 | max | śr. pips netto | suma pips netto |
|---|---|---|---|---|---|---|---|---|
| zamknięte | 363 | 1 | 20 | 19 | 29 | 36 | 50.1 | 18 199 |
| OTWARTE na koniec danych | 0 | — | — | — | — | — | — | — |
| wszystkie | 363 | 1 | 20 | 19 | 29 | 36 | 50.1 | 18 199 |

| para | kier. | wejście | wyjście / stan na | dni | dni handlu | status | powód | pips netto |
|---|---|---|---|---|---|---|---|---|
| USDJPY | long | 2000-08-29 | 2000-09-14 | 16 | 12 | zamknięta | TP | 143.0 |
| USDJPY | long | 2001-04-18 | 2001-04-27 | 9 | 7 | zamknięta | TP | 204.6 |
| USDJPY | long | 2001-05-23 | 2001-06-15 | 23 | 17 | zamknięta | TP | 244.3 |
| USDJPY | long | 2002-02-05 | 2002-02-06 | 1 | 1 | zamknięta | TP | 170.8 |
| USDJPY | long | 2002-03-05 | 2002-04-01 | 28 | 20 | zamknięta | TP | 169.8 |
| EURGBP | short | 2002-03-08 | 2002-03-28 | 20 | 14 | zamknięta | TP | 58.6 |
| EURGBP | long | 2002-06-17 | 2002-06-20 | 3 | 3 | zamknięta | TP | 49.2 |
| EURGBP | long | 2002-07-23 | 2002-08-12 | 20 | 14 | zamknięta | TP | 65.5 |
| USDJPY | short | 2002-07-29 | 2002-08-14 | 16 | 12 | zamknięta | TP | 261.3 |
| USDJPY | short | 2002-09-15 | 2002-10-11 | 26 | 20 | zamknięta | czas | -226.4 |
| EURGBP | long | 2003-03-14 | 2003-03-29 | 15 | 11 | zamknięta | TP | 115.0 |
| USDJPY | short | 2003-06-01 | 2003-06-05 | 4 | 4 | zamknięta | TP | 190.5 |
| EURGBP | long | 2003-06-08 | 2003-07-04 | 26 | 20 | zamknięta | czas | -150.7 |
| EURGBP | long | 2003-07-31 | 2003-08-05 | 5 | 3 | zamknięta | TP | 98.1 |
| USDJPY | short | 2003-11-04 | 2003-11-08 | 4 | 4 | zamknięta | TP | 170.9 |
| EURGBP | short | 2003-11-17 | 2003-12-13 | 26 | 20 | zamknięta | czas | -16.7 |
| USDJPY | short | 2004-02-20 | 2004-03-19 | 28 | 20 | zamknięta | czas | 13.6 |
| EURGBP | short | 2004-03-11 | 2004-03-20 | 9 | 7 | zamknięta | TP | 83.7 |
| EURGBP | short | 2004-05-05 | 2004-05-07 | 2 | 2 | zamknięta | TP | 75.6 |
| EURGBP | long | 2004-12-03 | 2004-12-23 | 20 | 14 | zamknięta | TP | 87.7 |
| EURGBP | long | 2005-01-10 | 2005-02-05 | 26 | 20 | zamknięta | czas | -123.7 |
| EURGBP | short | 2005-06-30 | 2005-07-28 | 28 | 20 | zamknięta | czas | -160.7 |
| USDJPY | long | 2005-08-11 | 2005-08-30 | 19 | 13 | zamknięta | TP | 178.7 |
| EURJPY | short | 2005-09-01 | 2005-09-12 | 11 | 7 | zamknięta | TP | 181.5 |
| USDJPY | long | 2005-12-15 | 2006-01-13 | 29 | 20 | zamknięta | czas | -289.4 |
| EURJPY | long | 2005-12-16 | 2006-01-13 | 28 | 20 | zamknięta | czas | -118.1 |
| EURUSD | long | 2006-06-11 | 2006-07-03 | 22 | 16 | zamknięta | TP | 179.6 |
| EURGBP | short | 2006-08-17 | 2006-08-23 | 6 | 4 | zamknięta | TP | 53.1 |
| GBPUSD | long | 2006-09-10 | 2006-09-21 | 11 | 9 | zamknięta | TP | 275.8 |
| EURGBP | short | 2006-11-17 | 2006-12-02 | 15 | 11 | zamknięta | TP | 41.8 |
| EURJPY | long | 2007-01-08 | 2007-01-12 | 4 | 4 | zamknięta | TP | 196.0 |
| GBPUSD | long | 2007-01-08 | 2007-01-13 | 5 | 5 | zamknięta | TP | 259.5 |
| USDCAD | long | 2007-02-16 | 2007-03-03 | 15 | 11 | zamknięta | TP | 128.4 |
| EURJPY | long | 2007-02-28 | 2007-03-27 | 28 | 20 | zamknięta | czas | 100.9 |
| USDCAD | long | 2007-03-21 | 2007-04-17 | 28 | 20 | zamknięta | czas | -289.0 |
| EURJPY | long | 2007-07-24 | 2007-08-21 | 28 | 20 | zamknięta | czas | -1 266.1 |
| EURGBP | long | 2007-07-25 | 2007-07-27 | 2 | 2 | zamknięta | TP | 49.5 |
| USDCAD | short | 2007-07-29 | 2007-08-08 | 10 | 8 | zamknięta | TP | 171.5 |
| USDCAD | short | 2007-08-15 | 2007-08-17 | 2 | 2 | zamknięta | TP | 217.8 |
| USDCAD | short | 2007-11-13 | 2007-12-12 | 29 | 20 | zamknięta | czas | -430.0 |
| USDCHF | short | 2007-12-03 | 2008-01-03 | 31 | 20 | zamknięta | czas | 96.1 |
| EURUSD | long | 2007-12-06 | 2008-01-04 | 29 | 18 | zamknięta | TP | 162.3 |
| USDJPY | short | 2007-12-07 | 2008-01-03 | 27 | 16 | zamknięta | TP | 174.5 |
| EURGBP | long | 2008-01-18 | 2008-02-02 | 15 | 11 | zamknięta | TP | 74.5 |
| EURJPY | short | 2008-04-02 | 2008-04-30 | 28 | 20 | zamknięta | czas | -197.0 |
| USDJPY | short | 2008-04-02 | 2008-04-30 | 28 | 20 | zamknięta | czas | -165.7 |
| USDCHF | short | 2008-04-24 | 2008-05-23 | 29 | 20 | zamknięta | czas | 96.1 |
| USDJPY | short | 2008-05-07 | 2008-05-08 | 1 | 1 | zamknięta | TP | 341.6 |
| USDCAD | long | 2008-08-21 | 2008-08-29 | 8 | 6 | zamknięta | TP | 172.4 |
| EURUSD | short | 2008-09-07 | 2008-09-08 | 1 | 1 | zamknięta | TP | 376.4 |
| GBPUSD | short | 2008-09-17 | 2008-09-30 | 13 | 9 | zamknięta | TP | 375.1 |
| EURJPY | short | 2008-09-22 | 2008-09-29 | 7 | 5 | zamknięta | TP | 482.9 |
| EURUSD | short | 2008-09-22 | 2008-09-30 | 8 | 6 | zamknięta | TP | 523.3 |
| USDCAD | long | 2008-09-22 | 2008-09-30 | 8 | 6 | zamknięta | TP | 291.6 |
| USDCHF | long | 2008-09-22 | 2008-09-30 | 8 | 6 | zamknięta | TP | 398.8 |
| EURUSD | short | 2008-10-07 | 2008-10-08 | 1 | 1 | zamknięta | TP | 813.2 |
| USDCAD | long | 2008-11-04 | 2008-11-13 | 9 | 7 | zamknięta | TP | 566.2 |
| EURUSD | short | 2008-12-08 | 2008-12-09 | 1 | 1 | zamknięta | TP | 1 887.6 |
| AUDUSD | short | 2008-12-17 | 2009-01-14 | 28 | 18 | zamknięta | TP | 328.6 |
| GBPUSD | short | 2008-12-17 | 2008-12-19 | 2 | 2 | zamknięta | TP | 629.2 |
| USDCHF | long | 2008-12-17 | 2009-01-16 | 30 | 20 | zamknięta | czas | 19.1 |
| EURUSD | short | 2008-12-18 | 2009-01-07 | 20 | 12 | zamknięta | TP | 859.1 |
| USDCAD | long | 2008-12-18 | 2009-01-15 | 28 | 18 | zamknięta | TP | 512.1 |
| EURJPY | short | 2008-12-19 | 2009-01-10 | 22 | 14 | zamknięta | TP | 539.5 |
| EURGBP | long | 2009-01-06 | 2009-01-27 | 21 | 15 | zamknięta | TP | 251.2 |
| EURGBP | long | 2009-02-02 | 2009-02-28 | 26 | 20 | zamknięta | czas | -10.7 |
| USDJPY | short | 2009-02-19 | 2009-03-19 | 28 | 20 | zamknięta | czas | -278.3 |
| EURJPY | short | 2009-02-25 | 2009-03-25 | 28 | 20 | zamknięta | czas | -831.1 |
| AUDUSD | short | 2009-03-19 | 2009-04-15 | 28 | 20 | zamknięta | czas | -496.5 |
| EURUSD | short | 2009-03-19 | 2009-04-15 | 28 | 20 | zamknięta | czas | 260.1 |
| USDCAD | long | 2009-03-19 | 2009-04-15 | 28 | 20 | zamknięta | czas | -434.0 |
| GBPUSD | short | 2009-03-20 | 2009-04-16 | 28 | 20 | zamknięta | czas | -426.6 |
| EURJPY | short | 2009-03-25 | 2009-03-30 | 6 | 4 | zamknięta | TP | 381.1 |
| USDJPY | long | 2009-05-12 | 2009-06-05 | 24 | 18 | zamknięta | TP | 188.3 |
| USDJPY | long | 2009-07-08 | 2009-07-29 | 21 | 15 | zamknięta | TP | 269.2 |
| EURGBP | short | 2009-08-24 | 2009-09-23 | 30 | 20 | zamknięta | czas | -391.7 |
| EURGBP | short | 2009-09-23 | 2009-10-22 | 29 | 20 | zamknięta | czas | 94.3 |
| GBPUSD | long | 2009-09-23 | 2009-10-20 | 27 | 15 | zamknięta | TP | 402.5 |
| EURUSD | long | 2009-09-30 | 2009-10-05 | 5 | 3 | zamknięta | TP | 133.1 |
| USDCHF | short | 2009-09-30 | 2009-10-05 | 5 | 3 | zamknięta | TP | 90.6 |
| USDCAD | short | 2009-10-26 | 2009-11-21 | 26 | 20 | zamknięta | czas | -154.0 |
| EURUSD | long | 2009-10-28 | 2009-11-10 | 13 | 9 | zamknięta | TP | 113.5 |
| USDCHF | short | 2009-10-28 | 2009-11-05 | 8 | 6 | zamknięta | TP | 70.5 |
| AUDUSD | long | 2009-10-29 | 2009-11-07 | 9 | 7 | zamknięta | TP | 211.0 |
| EURJPY | long | 2009-10-29 | 2009-10-30 | 1 | 1 | zamknięta | TP | 237.6 |
| AUDUSD | long | 2009-11-27 | 2009-12-02 | 5 | 3 | zamknięta | TP | 190.0 |
| AUDUSD | long | 2009-12-09 | 2009-12-11 | 2 | 2 | zamknięta | TP | 145.2 |
| USDJPY | long | 2010-05-06 | 2010-06-03 | 28 | 20 | zamknięta | czas | 174.1 |
| USDCHF | long | 2010-06-17 | 2010-07-15 | 28 | 20 | zamknięta | czas | -695.4 |
| EURGBP | short | 2010-09-21 | 2010-10-19 | 28 | 20 | zamknięta | czas | -263.6 |
| USDCHF | short | 2010-10-27 | 2010-11-05 | 8 | 6 | zamknięta | TP | 201.2 |
| USDJPY | short | 2010-11-16 | 2010-12-15 | 29 | 20 | zamknięta | czas | -64.7 |
| AUDUSD | long | 2010-11-17 | 2010-12-15 | 28 | 19 | zamknięta | TP | 239.1 |
| USDCHF | short | 2010-11-17 | 2010-12-07 | 20 | 14 | zamknięta | TP | 227.6 |
| GBPUSD | long | 2010-11-29 | 2010-12-15 | 16 | 12 | zamknięta | TP | 277.0 |
| EURUSD | long | 2010-11-30 | 2010-12-15 | 15 | 11 | zamknięta | TP | 345.6 |
| USDJPY | long | 2011-04-20 | 2011-05-19 | 29 | 20 | zamknięta | czas | -74.7 |
| EURJPY | long | 2011-05-05 | 2011-06-03 | 29 | 20 | zamknięta | czas | 63.4 |
| USDCHF | short | 2011-05-11 | 2011-05-25 | 14 | 10 | zamknięta | TP | 146.7 |
| EURGBP | long | 2011-07-10 | 2011-08-05 | 26 | 20 | zamknięta | czas | -155.7 |
| USDCHF | short | 2011-08-14 | 2011-09-09 | 26 | 20 | zamknięta | czas | -1 043.6 |
| AUDUSD | short | 2011-10-12 | 2011-11-11 | 29 | 20 | zamknięta | czas | 4.0 |
| EURJPY | short | 2011-10-12 | 2011-11-10 | 28 | 20 | zamknięta | czas | 122.9 |
| EURUSD | short | 2011-10-12 | 2011-11-11 | 29 | 20 | zamknięta | czas | 175.9 |
| USDCAD | long | 2011-10-12 | 2011-11-11 | 29 | 20 | zamknięta | czas | -16.1 |
| GBPUSD | short | 2011-10-16 | 2011-11-12 | 26 | 20 | zamknięta | czas | -267.7 |
| AUDUSD | short | 2011-12-01 | 2011-12-15 | 14 | 10 | zamknięta | TP | 344.7 |
| USDCAD | long | 2011-12-02 | 2011-12-14 | 12 | 8 | zamknięta | TP | 189.0 |
| EURUSD | short | 2012-01-24 | 2012-01-28 | 4 | 4 | zamknięta | TP | 213.4 |
| GBPUSD | short | 2012-01-26 | 2012-01-28 | 2 | 2 | zamknięta | TP | 194.2 |
| EURGBP | short | 2012-02-27 | 2012-03-01 | 3 | 3 | zamknięta | TP | 90.4 |
| EURJPY | long | 2012-04-08 | 2012-05-08 | 30 | 20 | zamknięta | czas | -263.7 |
| USDJPY | long | 2012-04-10 | 2012-05-08 | 28 | 20 | zamknięta | czas | -81.3 |
| EURGBP | short | 2012-05-21 | 2012-05-23 | 2 | 2 | zamknięta | TP | 68.2 |
| USDJPY | long | 2012-06-03 | 2012-06-07 | 4 | 4 | zamknięta | TP | 131.7 |
| AUDUSD | short | 2012-06-10 | 2012-07-09 | 29 | 20 | zamknięta | czas | -223.7 |
| GBPUSD | short | 2012-07-19 | 2012-07-23 | 4 | 2 | zamknięta | TP | 145.8 |
| AUDUSD | short | 2012-07-29 | 2012-08-24 | 26 | 20 | zamknięta | czas | 59.1 |
| EURGBP | short | 2012-08-05 | 2012-08-10 | 5 | 5 | zamknięta | TP | 97.1 |
| EURUSD | short | 2012-08-05 | 2012-08-31 | 26 | 20 | zamknięta | czas | -149.4 |
| USDCHF | long | 2012-08-05 | 2012-08-31 | 26 | 20 | zamknięta | czas | -118.9 |
| EURGBP | short | 2012-09-09 | 2012-09-27 | 18 | 14 | zamknięta | TP | 62.8 |
| USDCHF | long | 2012-09-13 | 2012-10-11 | 28 | 20 | zamknięta | czas | -5.9 |
| EURJPY | short | 2012-09-16 | 2012-09-26 | 10 | 8 | zamknięta | TP | 277.1 |
| EURUSD | long | 2013-01-04 | 2013-01-11 | 7 | 5 | zamknięta | TP | 161.3 |
| EURGBP | long | 2013-02-11 | 2013-02-13 | 2 | 2 | zamknięta | TP | 123.1 |
| EURJPY | long | 2013-02-26 | 2013-03-08 | 10 | 8 | zamknięta | TP | 356.5 |
| EURUSD | long | 2013-02-26 | 2013-03-27 | 29 | 20 | zamknięta | czas | -205.6 |
| EURGBP | long | 2013-03-20 | 2013-04-16 | 28 | 20 | zamknięta | czas | 55.6 |
| GBPUSD | short | 2013-03-25 | 2013-04-04 | 11 | 9 | zamknięta | TP | 177.7 |
| USDJPY | long | 2013-04-01 | 2013-04-04 | 3 | 3 | zamknięta | TP | 134.9 |
| GBPUSD | short | 2013-04-28 | 2013-05-13 | 15 | 11 | zamknięta | TP | 175.0 |
| USDCAD | long | 2013-04-28 | 2013-05-17 | 19 | 15 | zamknięta | TP | 70.6 |
| USDJPY | long | 2013-04-30 | 2013-05-03 | 3 | 3 | zamknięta | TP | 139.3 |
| USDJPY | long | 2013-06-03 | 2013-07-01 | 28 | 20 | zamknięta | czas | -8.6 |
| GBPUSD | short | 2013-06-05 | 2013-06-28 | 23 | 17 | zamknięta | TP | 204.7 |
| USDCAD | long | 2013-06-09 | 2013-06-20 | 11 | 9 | zamknięta | TP | 105.4 |
| EURJPY | long | 2013-06-16 | 2013-06-20 | 4 | 4 | zamknięta | TP | 346.2 |
| USDCAD | long | 2013-07-10 | 2013-08-09 | 30 | 20 | zamknięta | czas | -96.2 |
| EURUSD | long | 2013-09-01 | 2013-09-13 | 12 | 10 | zamknięta | TP | 130.7 |
| USDCHF | short | 2013-09-05 | 2013-09-12 | 7 | 5 | zamknięta | TP | 150.5 |
| AUDUSD | short | 2013-09-08 | 2013-10-10 | 32 | 20 | zamknięta | czas | -266.8 |
| AUDUSD | short | 2013-10-17 | 2013-10-31 | 13 | 9 | zamknięta | TP | 138.9 |
| EURUSD | long | 2013-11-01 | 2013-11-30 | 29 | 20 | zamknięta | czas | 5.9 |
| USDCHF | short | 2013-11-04 | 2013-12-04 | 30 | 20 | zamknięta | czas | 81.2 |
| USDCHF | short | 2014-01-08 | 2014-01-25 | 17 | 13 | zamknięta | TP | 118.1 |
| GBPUSD | long | 2014-02-04 | 2014-02-13 | 9 | 7 | zamknięta | TP | 197.6 |
| USDCAD | long | 2014-03-28 | 2014-04-24 | 28 | 20 | zamknięta | czas | -11.4 |
| USDCAD | long | 2014-05-06 | 2014-06-03 | 28 | 20 | zamknięta | czas | 24.4 |
| AUDUSD | long | 2014-05-20 | 2014-06-06 | 17 | 13 | zamknięta | TP | 108.5 |
| USDCAD | short | 2014-07-29 | 2014-08-26 | 28 | 20 | zamknięta | czas | -99.5 |
| USDJPY | short | 2014-07-30 | 2014-08-08 | 9 | 7 | zamknięta | TP | 110.7 |
| EURGBP | short | 2014-08-03 | 2014-08-05 | 2 | 2 | zamknięta | TP | 59.3 |
| EURGBP | short | 2014-08-10 | 2014-08-13 | 3 | 3 | zamknięta | TP | 48.9 |
| EURGBP | short | 2014-08-13 | 2014-08-25 | 12 | 8 | zamknięta | TP | 47.9 |
| EURGBP | short | 2014-09-09 | 2014-09-11 | 2 | 2 | zamknięta | TP | 60.0 |
| EURJPY | short | 2014-09-18 | 2014-09-25 | 7 | 5 | zamknięta | TP | 206.7 |
| GBPUSD | short | 2014-09-18 | 2014-09-29 | 11 | 7 | zamknięta | TP | 193.9 |
| EURGBP | short | 2014-10-13 | 2014-11-01 | 18 | 14 | zamknięta | TP | 64.2 |
| EURUSD | short | 2014-10-15 | 2014-10-22 | 7 | 5 | zamknięta | TP | 139.4 |
| USDCHF | long | 2014-10-15 | 2014-10-22 | 7 | 5 | zamknięta | TP | 108.3 |
| EURJPY | short | 2014-11-03 | 2014-12-09 | 36 | 20 | zamknięta | czas | -755.2 |
| USDCHF | long | 2014-12-17 | 2014-12-18 | 1 | 1 | zamknięta | TP | 97.5 |
| USDJPY | long | 2014-12-17 | 2014-12-19 | 2 | 2 | zamknięta | TP | 248.0 |
| USDJPY | long | 2015-01-16 | 2015-01-21 | 5 | 3 | zamknięta | TP | 254.6 |
| GBPUSD | short | 2015-02-06 | 2015-03-06 | 28 | 20 | zamknięta | czas | 71.6 |
| EURUSD | short | 2015-03-23 | 2015-04-09 | 18 | 13 | zamknięta | TP | 112.0 |
| USDCHF | long | 2015-03-23 | 2015-04-17 | 26 | 20 | zamknięta | czas | -260.9 |
| AUDUSD | short | 2015-03-24 | 2015-03-30 | 7 | 5 | zamknięta | TP | 168.1 |
| EURGBP | short | 2015-03-24 | 2015-04-14 | 22 | 16 | zamknięta | TP | 135.2 |
| USDCAD | long | 2015-04-15 | 2015-05-13 | 28 | 20 | zamknięta | czas | -352.7 |
| AUDUSD | short | 2015-04-16 | 2015-05-14 | 28 | 20 | zamknięta | czas | -298.3 |
| EURUSD | short | 2015-04-26 | 2015-05-22 | 26 | 20 | zamknięta | czas | -125.6 |
| GBPUSD | short | 2015-04-26 | 2015-05-25 | 29 | 20 | zamknięta | czas | -301.4 |
| EURJPY | short | 2015-04-29 | 2015-05-27 | 28 | 20 | zamknięta | czas | -262.0 |
| EURGBP | short | 2015-04-30 | 2015-05-11 | 11 | 7 | zamknięta | TP | 110.7 |
| EURJPY | short | 2015-06-02 | 2015-06-26 | 24 | 17 | zamknięta | TP | 315.7 |
| EURGBP | short | 2015-06-03 | 2015-06-17 | 14 | 10 | zamknięta | TP | 186.5 |
| EURUSD | short | 2015-06-03 | 2015-07-07 | 34 | 20 | zamknięta | TP | 250.4 |
| USDCAD | long | 2015-10-04 | 2015-10-31 | 26 | 20 | zamknięta | czas | -101.9 |
| AUDUSD | short | 2015-10-14 | 2015-10-22 | 8 | 5 | zamknięta | TP | 121.8 |
| EURGBP | long | 2015-10-22 | 2015-11-20 | 28 | 20 | zamknięta | czas | -188.6 |
| EURJPY | short | 2015-12-04 | 2016-01-01 | 28 | 18 | zamknięta | TP | 295.5 |
| USDCHF | long | 2015-12-04 | 2016-01-05 | 32 | 20 | zamknięta | czas | 87.2 |
| USDCAD | long | 2016-01-28 | 2016-02-27 | 30 | 20 | zamknięta | czas | -549.6 |
| EURJPY | short | 2016-02-01 | 2016-02-10 | 9 | 7 | zamknięta | TP | 263.6 |
| USDJPY | short | 2016-02-01 | 2016-02-04 | 3 | 3 | zamknięta | TP | 296.3 |
| GBPUSD | short | 2016-02-04 | 2016-02-17 | 13 | 9 | zamknięta | TP | 250.2 |
| EURGBP | long | 2016-04-19 | 2016-05-17 | 28 | 20 | zamknięta | czas | -70.5 |
| USDCHF | short | 2016-04-24 | 2016-04-28 | 4 | 4 | zamknięta | TP | 122.6 |
| USDJPY | short | 2016-04-24 | 2016-04-28 | 4 | 4 | zamknięta | TP | 236.8 |
| AUDUSD | long | 2016-05-04 | 2016-06-01 | 28 | 20 | zamknięta | czas | -216.7 |
| EURGBP | long | 2016-05-18 | 2016-06-03 | 16 | 12 | zamknięta | TP | 166.6 |
| EURUSD | long | 2016-05-18 | 2016-06-06 | 19 | 13 | zamknięta | TP | 129.0 |
| USDCHF | short | 2016-05-18 | 2016-06-06 | 19 | 13 | zamknięta | TP | 126.5 |
| EURGBP | long | 2016-06-20 | 2016-06-24 | 4 | 4 | zamknięta | TP | 143.7 |
| EURUSD | long | 2016-06-26 | 2016-07-25 | 29 | 20 | zamknięta | czas | -46.0 |
| USDCHF | short | 2016-06-27 | 2016-07-25 | 28 | 20 | zamknięta | czas | -77.3 |
| USDJPY | short | 2016-07-12 | 2016-08-01 | 20 | 14 | zamknięta | TP | 254.5 |
| EURJPY | short | 2016-07-14 | 2016-08-02 | 19 | 13 | zamknięta | TP | 313.0 |
| USDJPY | short | 2016-09-01 | 2016-09-21 | 20 | 14 | zamknięta | TP | 210.8 |
| GBPUSD | short | 2016-11-04 | 2016-12-02 | 28 | 20 | zamknięta | czas | -125.5 |
| EURGBP | long | 2016-11-10 | 2016-12-09 | 29 | 20 | zamknięta | czas | -354.5 |
| AUDUSD | long | 2016-11-17 | 2016-12-15 | 28 | 20 | zamknięta | czas | -87.1 |
| GBPUSD | short | 2016-12-06 | 2016-12-16 | 10 | 8 | zamknięta | TP | 207.8 |
| USDJPY | long | 2017-01-18 | 2017-02-17 | 30 | 20 | zamknięta | czas | 43.0 |
| EURJPY | long | 2017-02-27 | 2017-03-02 | 3 | 3 | zamknięta | TP | 166.0 |
| USDJPY | long | 2017-03-22 | 2017-04-18 | 28 | 20 | zamknięta | czas | -303.0 |
| EURJPY | long | 2017-04-11 | 2017-04-21 | 10 | 8 | zamknięta | TP | 185.3 |
| USDCHF | short | 2017-07-30 | 2017-08-25 | 26 | 20 | zamknięta | czas | 135.7 |
| EURJPY | long | 2017-08-10 | 2017-08-16 | 6 | 4 | zamknięta | TP | 168.7 |
| GBPUSD | long | 2017-08-15 | 2017-09-05 | 21 | 15 | zamknięta | TP | 158.1 |
| EURJPY | long | 2017-08-17 | 2017-08-25 | 8 | 5 | zamknięta | TP | 131.9 |
| USDCAD | short | 2017-09-27 | 2017-10-25 | 28 | 20 | zamknięta | czas | -313.0 |
| GBPUSD | long | 2017-10-02 | 2017-11-01 | 29 | 20 | zamknięta | czas | 15.3 |
| AUDUSD | long | 2017-10-25 | 2017-11-25 | 30 | 20 | zamknięta | czas | -97.3 |
| USDCAD | short | 2017-10-25 | 2017-11-25 | 30 | 20 | zamknięta | czas | 78.9 |
| EURUSD | long | 2017-10-26 | 2017-11-15 | 19 | 12 | zamknięta | TP | 136.1 |
| EURJPY | long | 2017-10-31 | 2017-11-03 | 3 | 3 | zamknięta | TP | 137.2 |
| AUDUSD | short | 2018-01-19 | 2018-02-03 | 15 | 10 | zamknięta | TP | 98.1 |
| GBPUSD | long | 2018-02-06 | 2018-02-17 | 11 | 9 | zamknięta | TP | 185.6 |
| GBPUSD | long | 2018-03-01 | 2018-03-14 | 13 | 9 | zamknięta | TP | 203.7 |
| GBPUSD | long | 2018-04-22 | 2018-05-22 | 30 | 20 | zamknięta | czas | -560.5 |
| EURGBP | short | 2018-04-29 | 2018-05-16 | 17 | 13 | zamknięta | TP | 74.4 |
| EURJPY | short | 2018-06-06 | 2018-06-15 | 9 | 7 | zamknięta | TP | 196.5 |
| EURJPY | short | 2018-07-16 | 2018-07-25 | 9 | 6 | zamknięta | TP | 187.0 |
| EURUSD | short | 2018-08-21 | 2018-09-18 | 28 | 20 | zamknięta | czas | -103.4 |
| USDCHF | long | 2018-08-27 | 2018-09-25 | 29 | 20 | zamknięta | czas | -141.4 |
| AUDUSD | short | 2018-09-20 | 2018-10-02 | 12 | 8 | zamknięta | TP | 110.2 |
| GBPUSD | short | 2018-09-20 | 2018-09-21 | 1 | 1 | zamknięta | TP | 177.4 |
| USDJPY | long | 2018-10-10 | 2018-11-08 | 28 | 19 | zamknięta | TP | 136.5 |
| AUDUSD | short | 2018-11-02 | 2018-11-30 | 28 | 20 | zamknięta | czas | -120.0 |
| USDCAD | long | 2019-01-07 | 2019-02-02 | 26 | 20 | zamknięta | czas | -274.1 |
| USDCHF | long | 2019-03-21 | 2019-04-11 | 22 | 16 | zamknięta | TP | 126.3 |
| EURJPY | short | 2019-04-15 | 2019-04-24 | 9 | 7 | zamknięta | TP | 129.0 |
| EURGBP | short | 2019-05-15 | 2019-06-13 | 29 | 20 | zamknięta | czas | -173.1 |
| GBPUSD | short | 2019-08-22 | 2019-09-02 | 11 | 7 | zamknięta | TP | 134.3 |
| EURJPY | short | 2019-09-09 | 2019-09-27 | 18 | 14 | zamknięta | TP | 106.1 |
| USDJPY | short | 2019-09-09 | 2019-10-08 | 29 | 20 | zamknięta | czas | 35.2 |
| GBPUSD | short | 2019-09-15 | 2019-09-27 | 12 | 10 | zamknięta | TP | 209.0 |
| USDJPY | short | 2019-10-13 | 2019-11-09 | 26 | 20 | zamknięta | czas | -76.6 |
| EURJPY | short | 2019-10-14 | 2019-11-12 | 28 | 20 | zamknięta | czas | -86.9 |
| USDCAD | short | 2019-11-08 | 2019-12-07 | 29 | 20 | zamknięta | czas | -37.2 |
| EURGBP | short | 2019-12-20 | 2020-01-22 | 33 | 20 | zamknięta | czas | 48.3 |
| GBPUSD | long | 2019-12-24 | 2020-01-01 | 8 | 5 | zamknięta | TP | 214.9 |
| EURJPY | long | 2020-01-27 | 2020-02-25 | 29 | 20 | zamknięta | czas | 28.4 |
| AUDUSD | long | 2020-01-31 | 2020-03-03 | 32 | 20 | zamknięta | czas | -164.6 |
| USDCAD | short | 2020-02-03 | 2020-02-29 | 26 | 20 | zamknięta | czas | -166.0 |
| USDJPY | long | 2020-02-03 | 2020-02-06 | 3 | 3 | zamknięta | TP | 106.1 |
| EURGBP | short | 2020-03-02 | 2020-03-28 | 26 | 20 | zamknięta | czas | -310.5 |
| EURJPY | long | 2020-03-09 | 2020-03-25 | 16 | 11 | zamknięta | TP | 154.5 |
| EURUSD | long | 2020-03-18 | 2020-04-16 | 30 | 20 | zamknięta | czas | -157.6 |
| USDCHF | short | 2020-03-18 | 2020-04-16 | 30 | 20 | zamknięta | czas | -95.7 |
| AUDUSD | short | 2020-03-29 | 2020-04-24 | 26 | 20 | zamknięta | czas | -226.6 |
| GBPUSD | long | 2020-09-08 | 2020-10-06 | 28 | 20 | zamknięta | czas | -84.7 |
| EURJPY | long | 2020-09-20 | 2020-10-16 | 26 | 20 | zamknięta | czas | -33.1 |
| AUDUSD | long | 2020-09-23 | 2020-10-23 | 30 | 20 | zamknięta | czas | 58.7 |
| USDCHF | short | 2020-09-23 | 2020-10-09 | 16 | 12 | zamknięta | TP | 103.8 |
| EURJPY | long | 2020-10-30 | 2020-11-10 | 11 | 7 | zamknięta | TP | 164.2 |
| EURUSD | long | 2020-11-02 | 2020-11-06 | 4 | 4 | zamknięta | TP | 133.5 |
| USDCHF | short | 2020-11-02 | 2020-11-05 | 3 | 3 | zamknięta | TP | 74.1 |
| EURUSD | long | 2021-01-18 | 2021-02-16 | 29 | 20 | zamknięta | czas | 64.2 |
| EURJPY | long | 2021-01-19 | 2021-01-23 | 4 | 4 | zamknięta | TP | 116.2 |
| AUDUSD | long | 2021-03-05 | 2021-03-19 | 14 | 10 | zamknięta | TP | 118.8 |
| AUDUSD | long | 2021-03-24 | 2021-04-15 | 23 | 17 | zamknięta | TP | 131.1 |
| EURJPY | long | 2021-03-24 | 2021-03-31 | 8 | 5 | zamknięta | TP | 125.0 |
| GBPUSD | long | 2021-03-24 | 2021-04-05 | 13 | 9 | zamknięta | TP | 160.2 |
| EURGBP | short | 2021-04-07 | 2021-05-06 | 29 | 20 | zamknięta | czas | -44.8 |
| USDCHF | long | 2021-04-08 | 2021-05-06 | 28 | 20 | zamknięta | czas | -166.6 |
| USDJPY | long | 2021-04-13 | 2021-05-12 | 29 | 20 | zamknięta | czas | 79.2 |
| EURJPY | long | 2021-06-21 | 2021-07-20 | 29 | 20 | zamknięta | czas | -198.1 |
| USDJPY | long | 2021-07-15 | 2021-08-11 | 27 | 18 | zamknięta | TP | 87.6 |
| USDCHF | long | 2021-07-29 | 2021-08-09 | 11 | 7 | zamknięta | TP | 100.9 |
| AUDUSD | short | 2021-09-01 | 2021-09-20 | 19 | 13 | zamknięta | TP | 108.1 |
| AUDUSD | short | 2021-10-14 | 2021-11-12 | 28 | 19 | zamknięta | TP | 110.0 |
| GBPUSD | short | 2021-10-17 | 2021-11-03 | 16 | 11 | zamknięta | TP | 125.3 |
| USDCHF | long | 2021-12-01 | 2021-12-30 | 29 | 20 | zamknięta | czas | -57.8 |
| USDJPY | long | 2021-12-01 | 2021-12-24 | 23 | 16 | zamknięta | TP | 111.5 |
| GBPUSD | short | 2021-12-24 | 2022-01-21 | 28 | 20 | zamknięta | czas | -192.6 |
| EURUSD | short | 2022-01-13 | 2022-01-19 | 6 | 4 | zamknięta | TP | 100.9 |
| USDJPY | long | 2022-01-14 | 2022-01-28 | 14 | 10 | zamknięta | TP | 124.7 |
| EURUSD | short | 2022-02-04 | 2022-02-25 | 21 | 15 | zamknięta | TP | 163.2 |
| USDCHF | long | 2022-05-19 | 2022-06-13 | 25 | 16 | zamknięta | TP | 208.6 |
| USDJPY | long | 2022-05-19 | 2022-06-02 | 14 | 9 | zamknięta | TP | 168.8 |
| EURUSD | short | 2022-05-23 | 2022-06-10 | 18 | 14 | zamknięta | TP | 169.5 |
| GBPUSD | short | 2022-05-23 | 2022-06-10 | 18 | 14 | zamknięta | TP | 194.9 |
| USDCHF | long | 2022-06-21 | 2022-07-11 | 20 | 14 | zamknięta | TP | 146.8 |
| EURGBP | long | 2022-07-07 | 2022-08-04 | 28 | 20 | zamknięta | czas | -26.2 |
| GBPUSD | short | 2022-07-27 | 2022-08-18 | 22 | 16 | zamknięta | TP | 176.0 |
| USDJPY | long | 2022-07-28 | 2022-08-22 | 25 | 15 | zamknięta | TP | 263.4 |
| EURJPY | long | 2022-07-31 | 2022-08-30 | 30 | 20 | zamknięta | czas | 289.4 |
| USDCHF | long | 2022-09-11 | 2022-09-22 | 11 | 9 | zamknięta | TP | 152.1 |
| EURGBP | long | 2022-10-03 | 2022-10-11 | 8 | 5 | zamknięta | TP | 154.0 |
| GBPUSD | short | 2022-10-03 | 2022-10-10 | 7 | 5 | zamknięta | TP | 271.3 |
| EURUSD | short | 2022-10-04 | 2022-10-07 | 3 | 3 | zamknięta | TP | 210.5 |
| GBPUSD | short | 2022-10-26 | 2022-11-04 | 8 | 6 | zamknięta | TP | 291.4 |
| USDJPY | long | 2022-10-26 | 2022-11-01 | 5 | 3 | zamknięta | TP | 234.4 |
| AUDUSD | short | 2022-11-11 | 2022-12-09 | 28 | 20 | zamknięta | czas | -171.3 |
| USDCAD | long | 2022-11-11 | 2022-11-30 | 19 | 13 | zamknięta | TP | 223.9 |
| USDJPY | long | 2022-11-11 | 2022-12-09 | 28 | 20 | zamknięta | czas | -513.4 |
| GBPUSD | short | 2022-11-14 | 2022-12-10 | 26 | 20 | zamknięta | czas | -440.8 |
| AUDUSD | long | 2023-02-07 | 2023-03-08 | 29 | 20 | zamknięta | czas | -298.5 |
| USDJPY | short | 2023-05-01 | 2023-05-03 | 2 | 2 | zamknięta | TP | 294.0 |
| USDJPY | short | 2023-05-18 | 2023-06-16 | 29 | 20 | zamknięta | czas | -326.1 |
| AUDUSD | long | 2023-06-25 | 2023-07-13 | 18 | 14 | zamknięta | TP | 113.4 |
| USDJPY | long | 2023-07-10 | 2023-08-03 | 24 | 17 | zamknięta | TP | 252.8 |
| EURGBP | short | 2023-07-19 | 2023-07-25 | 6 | 4 | zamknięta | TP | 86.2 |
| GBPUSD | long | 2023-07-24 | 2023-07-27 | 3 | 3 | zamknięta | TP | 159.6 |
| EURUSD | long | 2023-07-25 | 2023-08-23 | 29 | 20 | zamknięta | czas | -185.6 |
| EURJPY | long | 2023-07-27 | 2023-07-31 | 4 | 2 | zamknięta | TP | 331.8 |
| USDCAD | short | 2023-08-08 | 2023-09-05 | 28 | 20 | zamknięta | czas | -215.9 |
| USDCHF | short | 2023-09-05 | 2023-10-04 | 29 | 20 | zamknięta | czas | -274.1 |
| EURJPY | long | 2023-11-30 | 2023-12-29 | 29 | 20 | zamknięta | czas | -483.7 |
| USDJPY | short | 2024-01-05 | 2024-02-06 | 32 | 20 | zamknięta | czas | -388.9 |
| USDJPY | short | 2024-03-20 | 2024-04-17 | 29 | 20 | zamknięta | czas | -332.1 |
| EURGBP | short | 2024-03-22 | 2024-03-30 | 8 | 6 | zamknięta | TP | 33.9 |
| GBPUSD | long | 2024-03-22 | 2024-04-18 | 28 | 20 | zamknięta | czas | -226.7 |
| USDCAD | short | 2024-04-10 | 2024-05-08 | 28 | 20 | zamknięta | czas | -42.2 |
| AUDUSD | long | 2024-04-15 | 2024-04-26 | 11 | 9 | zamknięta | TP | 99.9 |
| EURGBP | short | 2024-04-21 | 2024-04-26 | 5 | 5 | zamknięta | TP | 47.9 |
| EURGBP | short | 2024-05-08 | 2024-05-17 | 9 | 7 | zamknięta | TP | 33.9 |
| USDCHF | long | 2024-06-03 | 2024-07-01 | 28 | 20 | zamknięta | czas | 79.5 |
| USDCHF | long | 2024-07-17 | 2024-08-15 | 29 | 20 | zamknięta | czas | -177.3 |
| AUDUSD | long | 2024-07-29 | 2024-08-20 | 22 | 14 | zamknięta | TP | 99.1 |
| EURJPY | short | 2024-09-22 | 2024-10-21 | 29 | 20 | zamknięta | czas | -217.0 |
| EURGBP | short | 2024-10-03 | 2024-10-15 | 12 | 8 | zamknięta | TP | 55.9 |
| EURUSD | long | 2024-10-06 | 2024-11-02 | 26 | 20 | zamknięta | czas | -131.8 |
| GBPUSD | long | 2024-10-06 | 2024-11-02 | 26 | 20 | zamknięta | czas | -205.3 |
| USDCHF | short | 2024-10-06 | 2024-11-02 | 26 | 20 | zamknięta | czas | -109.0 |
| AUDUSD | long | 2024-10-07 | 2024-11-05 | 28 | 20 | zamknięta | czas | -172.7 |
| USDCAD | short | 2024-10-07 | 2024-11-06 | 29 | 20 | zamknięta | czas | -216.2 |
| EURJPY | short | 2024-12-27 | 2025-01-03 | 7 | 4 | zamknięta | TP | 254.2 |
| EURUSD | short | 2025-01-27 | 2025-02-04 | 8 | 6 | zamknięta | TP | 123.7 |
| USDCAD | long | 2025-02-14 | 2025-02-27 | 13 | 9 | zamknięta | TP | 136.0 |
| EURUSD | short | 2025-03-05 | 2025-04-01 | 28 | 20 | zamknięta | czas | -175.4 |
| GBPUSD | short | 2025-03-06 | 2025-04-02 | 28 | 20 | zamknięta | czas | -117.5 |
| USDCHF | long | 2025-03-11 | 2025-04-07 | 28 | 20 | zamknięta | czas | -207.4 |
| USDCAD | long | 2025-04-03 | 2025-04-07 | 4 | 2 | zamknięta | TP | 205.4 |
| USDCAD | long | 2025-04-09 | 2025-05-09 | 30 | 20 | zamknięta | czas | -166.3 |
| AUDUSD | short | 2025-04-14 | 2025-05-14 | 30 | 20 | zamknięta | czas | -111.6 |
| EURUSD | long | 2025-05-13 | 2025-05-21 | 8 | 6 | zamknięta | TP | 101.3 |
| USDCHF | short | 2025-05-13 | 2025-05-20 | 7 | 5 | zamknięta | TP | 113.8 |
| USDJPY | short | 2025-05-13 | 2025-05-20 | 7 | 5 | zamknięta | TP | 292.5 |
| USDJPY | short | 2025-07-13 | 2025-08-11 | 29 | 20 | zamknięta | czas | -90.9 |
| GBPUSD | long | 2025-07-14 | 2025-08-11 | 28 | 20 | zamknięta | czas | 5.2 |
| EURUSD | long | 2025-07-30 | 2025-08-06 | 7 | 5 | zamknięta | TP | 224.2 |
| USDCHF | short | 2025-07-30 | 2025-08-27 | 28 | 20 | zamknięta | czas | 113.1 |
| USDCAD | short | 2025-07-31 | 2025-08-28 | 28 | 20 | zamknięta | czas | 103.7 |
| AUDUSD | long | 2025-09-25 | 2025-09-30 | 5 | 3 | zamknięta | TP | 82.8 |
| USDCAD | short | 2025-09-25 | 2025-10-23 | 28 | 20 | zamknięta | czas | -49.0 |
| EURJPY | long | 2025-10-01 | 2025-10-06 | 5 | 2 | zamknięta | TP | 156.3 |
| USDCAD | long | 2025-12-01 | 2025-12-31 | 30 | 20 | zamknięta | czas | -276.4 |
| GBPUSD | short | 2025-12-04 | 2026-01-06 | 33 | 20 | zamknięta | czas | -187.5 |
| USDJPY | long | 2026-01-26 | 2026-02-24 | 29 | 20 | zamknięta | czas | -53.0 |
| AUDUSD | long | 2026-03-27 | 2026-04-07 | 12 | 7 | zamknięta | TP | 122.8 |
| AUDUSD | long | 2026-06-07 | 2026-07-06 | 29 | 20 | zamknięta | czas | -85.0 |
| GBPUSD | short | 2026-07-15 | 2026-07-21 | 6 | 4 | zamknięta | TP | 145.8 |
| EURGBP | short | 2026-07-28 | 2026-08-25 | 28 | 20 | zamknięta | czas | 13.6 |
| EURUSD | short | 2026-07-30 | 2026-08-28 | 29 | 20 | zamknięta | czas | -62.3 |
| USDCHF | long | 2026-08-19 | 2026-09-01 | 13 | 9 | zamknięta | TP | 118.8 |
| EURGBP | short | 2026-09-24 | 2026-09-28 | 4 | 2 | zamknięta | TP | 29.5 |
| USDCAD | long | 2026-10-21 | 2026-11-11 | 20 | 12 | zamknięta | TP | 148.1 |
| USDCHF | long | 2026-10-22 | 2026-10-28 | 5 | 3 | zamknięta | TP | 84.2 |

## Walidacja

- **Benchmark losowych wejść** (1000 losowań, te same pary, kierunki i wyjście): wynik 50.13 pips/transakcję, percentyl **100.0** (losowe: 5%=-22.07, mediana=0.72, 95%=22.51).

- **Deflated Sharpe Ratio**: 0.967 (Sharpe na transakcję 0.242, próg przy 6 próbach 0.091).

- **PBO** (CSCV, 16 bloków, 6 wariantów): 0.053 — szansa, że najlepszy wariant IS wypada poniżej mediany poza próbą.

- **Walk-forward** (okna kotwiczone, wybór najlepszego wariantu przed każdym oknem): 250 transakcji, śr. 34.23 pips, 0.44 R.

- **Bootstrap 95%** średnich pipsów: całość [23.46; 76.39], OOS [-16.26; 45.72].

- **Spread**: ×1 50.13, ×1,5 49.31, ×2 48.48 pips/transakcję.

- TP i SL w tej samej świecy bez rozstrzygnięcia: 0.00% transakcji.

- **Noce (swap pominięty, O5)**: średnio 18.6 nocy na transakcję, 100% transakcji przez 21:00 UTC; wynik netto przy koszcie nocy 0,5 pipsa: 40.86, 1 pips: 31.58 pips/transakcję.

- **Korelacja z innymi strategiami** (D-075, tygodniowe sumy R najlepszego wariantu, min. 26 wspólnych tygodni): z szerokiego przeszukania +1.00, RSI jedna para -0.23, daily -0.21, 2 -0.21, Alma v.1 -0.21, simple -0.20, RSI 3 -0.18, Powrót -0.17 (zamrożona). Niska (|r| < 0,3) = dobry składnik księgi.

## Forward test od zamrożenia (W4, D-056)

- Zamrożona 2026-11-30; oceniany wariant: poziomy TP/SL ze strategii, max 20 (zamrożony, nie ranking); oczekiwanie sprzed zamrożenia: 50.13 pips / 0.41 R na transakcję (363 transakcji).
- Jeszcze żadnej transakcji od zamrożenia.

## Znane ograniczenia

- Dane: świece dzienne Yahoo (D-058) — historia od ok. 2003; stara historia Yahoo ma pojedyncze brakujące dni i świece płaskie (odrzucone w warstwie czyszczenia). Yahoo nie podaje bid/ask ani wolumenu.

- Swapy: tabela 0 (O5: swapy = 0, tabela niewypełniona) (D-075; przy 0 — pominięte, O5). Spread stały z tabeli. TP i SL w tej samej świecy D1 — przyjmowany SL (brak danych wewnątrz świecy).

- Kapitał: zwrot liczony na nominale w walucie kwotowanej (dla EUR/GBP, EUR/JPY, USD/JPY, USD/CHF, USD/CAD przybliżenie — pomija zmianę kursu przeliczenia w trakcie transakcji).

- Benchmark losowy nie stosuje reguły jednej pozycji na parę.

## Kod strategii

```python

TIMEFRAME = "D1"   # 20 lat świec dziennych, 8 par

HYPOTHESIS = """Z szerokiego przeszukania (230 tys. reguł D1, ocena na miesięcznych wynikach portfela, przebiegi zerowe,
research/szukanie_d1/). Waluta silna od 2–12 miesięcy, która chwilowo mocno spadła poniżej swojej krótkiej średniej, częściej
wraca do średniej, niż spada dalej — i lustrzanie dla słabej waluty, która chwilowo wzrosła. Płatnik: krótkie ruchy przeciw
trendowi to głównie realizacja zysków i zamykanie pozycji; duzi gracze trzymający trend dokupują na cofnięciu.
Wyjście: cel = średnia z dnia sygnału (powrót do średniej), bez stopu cenowego, najwyżej 20 dni handlu.
Trend 20-dniowy w przeszukaniu NIE działał — tylko 60–250 dni. Wersje = środek płaskowyżu, wybrane przed testem 2022–2026."""

# (miara trendu, próg percentyla trendu, miara cofnięcia, próg cofnięcia)
CONFIGS = [
    ("ret60", 80, "dsma20", 30),
    ("sila60", 70, "dsma20", 10),
    ("sila250", 80, "dsma10", 20),
    ("ret250", 90, "ret3", 10),
    ("ret60", 80, "rsi3", 25),
    ("ret120", 70, "dsma10", 5),
]
PARAMS = {"cfg": list(range(len(CONFIGS)))}   # 6 wersji

EXITS = [{"kind": "level", "cap": 20}]   # TP = średnia z dnia sygnału, bez SL, zamknięcie po 20 dniach handlu
SIZING = [2, 5, 10]                      # % kapitału jako depozyt — bez stopu, więc ostrożnie
MAX_CCY = 3                              # najwyżej 3 pozycje w jedną stronę na walutę (skupiska USD)
EXPLORE = False                          # reguła z dużego przeszukania — eksploracja tylko dokładałaby prób


def _trend(df, kind, ind):
    if kind.startswith("sila"):
        s = ind.strength(df, int(kind[4:]))
        p = df.attrs.get("pair", "")
        if s is None or p[:3] not in s or p[3:] not in s:
            return pd.Series(np.nan, index=df.index)
        x = s[p[:3]] - s[p[3:]]
    else:
        x = np.log(df.close).diff(int(kind[3:]))
    return ind.pct_rank(x, 500)


def _pullback(df, kind, ind):
    if kind.startswith("dsma"):
        n = int(kind[4:])
        return ind.pct_rank((df.close - ind.sma(df.close, n)) / ind.atr(df, 20), 250)
    if kind.startswith("rsi"):
        return ind.rsi(df.close, int(kind[3:]))            # już 0–100
    return ind.pct_rank(np.log(df.close).diff(int(kind[3:])), 250)


def _dir(df, p, ind):
    tk, qt, pk, qp = CONFIGS[p["cfg"]]
    tr, pb = _trend(df, tk, ind), _pullback(df, pk, ind)
    long_ = (tr >= qt) & (pb <= qp)
    short = (tr <= 100 - qt) & (pb >= 100 - qp)
    return long_.fillna(False).astype("int8") - short.fillna(False).astype("int8")


def signals(df, p, ind):
    return _dir(df, p, ind)


def levels(df, p, ind):
    pk = CONFIGS[p["cfg"]][2]
    n = int(pk[4:]) if pk.startswith("dsma") else 20
    target = ind.sma(df.close, n)
    d = _dir(df, p, ind)
    ok = ((target - df.close) * d) > 0                  # cel po właściwej stronie ceny
    return pd.DataFrame({"tp": target.where(ok & (d != 0)), "sl": np.nan}, index=df.index)

```

## Pytania do recenzenta

1. Czy OOS i walk-forward potwierdzają IS, czy najlepszy wariant to efekt przeszukania?

2. Czy sąsiednie warianty (podobne TP/SL) dają podobny wynik — płaskowyż czy pojedynczy pik?

3. Czy wynik nie opiera się na jednej parze lub jednym roku?

4. Co w kodzie wejścia może być dopasowane do historii?
