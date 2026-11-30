# Raport strategii: daily

Run `20261130-175940` · silnik 0.15.0 · kod `a8cff598e55e37e0` · dane `45a42787bd6103ca`

## Werdykt: 🟡 ŻÓŁTY — zaliczone 3 z 5 testów

| test | wynik | wartość |
|---|---|---|
| expectancy netto OOS > 0 | ✔ | 9.23 |
| percentyl benchmarku ≥ 95 | ✔ | 99.10 |
| PBO < 0,3 | ✘ | 0.42 |
| DSR ≥ 0,95 | ✘ | 0.47 |
| dodatni przy spreadzie ×1,5 | ✔ | 6.71 |

## Hipoteza

Wersja 3 strategii „mały TP bez stopu”. Mały cel bez stopu zarabia tylko wtedy, gdy cena ma skłonność do
powrotu; traci, gdy cena jedzie w jedną stronę. v2 wchodziła z trendem (SMA rośnie → long), czyli najczęściej na końcu ruchu
i seriami w złą stronę. Tu wchodzimy odwrotnie: tylko gdy cena odjechała od krótkiej średniej (z-score z 10 dni ≤ −próg →
long, ≥ +próg → short), a płatnikiem jest ten, kto musi zamknąć pozycję po gwałtownym ruchu (płynność). Dwie odmiany:
„spokój” — tylko gdy rynek nie trenduje (Efficiency Ratio z 20 dni < 0,3), „cofnięcie” — tylko w stronę długiego trendu
(SMA100 rośnie → tylko long na spadku, maleje → tylko short na wzroście). Mały TP w pipsach, bez stopu cenowego,
zamknięcie po cenie rynkowej po 5 / 10 / 20 dniach handlu.

## Dane i model wykonania

- Pary: AUDUSD, EURGBP, EURJPY, EURUSD, GBPUSD, USDCAD, USDCHF, USDJPY; świece D1 od 1996-10-30 do 2026-11-27; źródło: yahoo.

- In-sample do 2019-05-21, out-of-sample (ostatnie 25%) od tej daty. Ranking i wybór wariantu tylko po IS. OOS tego okresu widziało już 7 wersji kodu strategii i 15 kandydatów eksploracji; ta strategia: 1 wersji. To dużo — OOS traci czystość; prawdziwym testem jest forward od zamrożenia (W4).

- Świece dzienne (D-058): sygnał na zamknięciu dnia (północ w Londynie), wejście na open następnego dnia; okno B11 nie dotyczy; wyjście na dowolnej świecy, także po nocy i weekendzie (D-032). TP i SL w tej samej świecy: przyjęty SL (pesymistycznie — świece D1 nie mówią, co padło pierwsze; transakcja z flagą `ambiguous`, B5) — na świecach dziennych ten pesymizm jest większy niż na H1: ciasne TP/SL w ATR dziennym często mieszczą się w jednej świecy..

- Spread raz na transakcję (pips): EURUSD 0.9, USDJPY 1.4, GBPUSD 1.5, EURGBP 1.7, AUDUSD 1.7, USDCHF 1.9, USDCAD 2, EURJPY 2.1. Swapy pominięte (O5) — liczba nocy i stres „koszt nocy” w walidacji (D-054).

- Dokładanie (D-034): do 25 pozycji naraz w parze, tylko w jednym kierunku; każda pozycja ma własne TP i limit czasu, wyjście wskaźnikowe zamyka wszystkie naraz. Waga pozycji (|sygnał|) mnoży depozyt w symulacji kapitału; pipsy, R, ranking, DSR, PBO i benchmark losowy liczone są na pozycję, bez wag.

- Świece H1 Yahoo po warstwie czyszczenia (D8, D-039): AUDUSD: odrzucone 149, uzupełnione 0 (luki ≤ 3 h), 0 przerw w danych (0 h); EURGBP: odrzucone 69, uzupełnione 0 (luki ≤ 3 h), 0 przerw w danych (0 h); EURJPY: odrzucone 235, uzupełnione 0 (luki ≤ 3 h), 1 przerw w danych (17 h); EURUSD: odrzucone 130, uzupełnione 0 (luki ≤ 3 h), 3 przerw w danych (20 h); GBPUSD: odrzucone 105, uzupełnione 0 (luki ≤ 3 h), 1 przerw w danych (3 h); USDCAD: odrzucone 118, uzupełnione 0 (luki ≤ 3 h), 0 przerw w danych (0 h); USDCHF: odrzucone 105, uzupełnione 0 (luki ≤ 3 h), 0 przerw w danych (0 h); USDJPY: odrzucone 278, uzupełnione 0 (luki ≤ 3 h), 6 przerw w danych (29 h). Transakcja nachodząca na przerwę w danych albo na świecę uzupełnioną jest anulowana; weekendy, święta i godziny, których brakuje we wszystkich parach, nie są przerwą (B12).

- Kapitał 10,000 USD, dźwignia 30:1, depozyt na pozycję: 0.4%; suma depozytów ≤ 100% kapitału.

- Zasady portfela: bez limitu walut, hamulca i celu zmienności.

## Skala przeszukiwania

- **Przetestowane warianty: 24** (8 wejścia × 3 wyjść).

- Pominięte sygnały, średnio na wariant: 26 (limit otwartych pozycji w parze), 0.5 (brak danych do wyjścia); 0 wejść w rozgrzewce ATR, 0 sygnałów poza oknem 07:00–17:00 czasu polskiego (B11), anulowane transakcje, średnio na wariant: 1.5 (przerwa w dostępie do danych), 0.0 (sygnał, wejście lub wyjście na świecy uzupełnionej) — D-032.

## Top 10 wariantów (ranking po IS, min. 30 transakcji IS)

| # | wyjście | parametry | IS trans. | IS śr. R | IS śr. pips | IS win % | OOS trans. | OOS śr. R | OOS śr. pips |
|---|---|---|---|---|---|---|---|---|---|
| 1 | poziomy TP/SL ze strategii, max 20 | cfg=5 | 778 | 0.07 | 6.10 | 91.0 | 397 | 0.11 | 9.23 |
| 2 | poziomy TP/SL ze strategii, max 10 | cfg=5 | 793 | 0.07 | 4.65 | 86.5 | 426 | 0.04 | 3.65 |
| 3 | poziomy TP/SL ze strategii, max 20 | cfg=6 | 396 | 0.06 | 6.42 | 95.2 | 219 | 0.08 | 5.42 |
| 4 | poziomy TP/SL ze strategii, max 20 | cfg=7 | 395 | 0.05 | 4.80 | 90.6 | 216 | 0.10 | 6.39 |
| 5 | poziomy TP/SL ze strategii, max 10 | cfg=6 | 399 | 0.05 | 5.09 | 94.0 | 230 | 0.04 | 2.52 |
| 6 | poziomy TP/SL ze strategii, max 5 | cfg=5 | 794 | 0.04 | 3.27 | 80.2 | 431 | -0.02 | -0.37 |
| 7 | poziomy TP/SL ze strategii, max 10 | cfg=7 | 399 | 0.04 | 3.01 | 86.7 | 230 | 0.08 | 5.28 |
| 8 | poziomy TP/SL ze strategii, max 20 | cfg=2 | 668 | 0.04 | 4.16 | 94.6 | 307 | 0.02 | 3.24 |
| 9 | poziomy TP/SL ze strategii, max 10 | cfg=4 | 794 | 0.04 | 3.01 | 92.7 | 428 | 0.02 | 1.75 |
| 10 | poziomy TP/SL ze strategii, max 5 | cfg=6 | 399 | 0.04 | 2.86 | 91.5 | 230 | 0.01 | 0.79 |

## Najlepszy wariant IS: poziomy TP/SL ze strategii, max 20 (cfg=5)

### Według pary

| para | transakcje | śr. pips | suma pips | win % |
|---|---|---|---|---|
| EURUSD | 1175 | 7.2 | 8 408.9 | 88.3 |

### Według roku

| rok | transakcje | śr. pips | suma pips | win % |
|---|---|---|---|---|
| 2004 | 33 | 39.1 | 1 290.3 | 100.0 |
| 2005 | 57 | 28.4 | 1 620.7 | 94.7 |
| 2006 | 44 | 12.2 | 537.5 | 90.9 |
| 2007 | 47 | 29.4 | 1 380.5 | 93.6 |
| 2008 | 38 | 39.1 | 1 485.8 | 100.0 |
| 2009 | 45 | -1.1 | -49.5 | 91.1 |
| 2010 | 74 | -74.8 | -5 532.3 | 79.7 |
| 2011 | 42 | 12.7 | 534.3 | 97.6 |
| 2012 | 73 | -13.0 | -947.1 | 89.0 |
| 2013 | 55 | 17.7 | 975.7 | 92.7 |
| 2014 | 42 | 6.4 | 268.0 | 83.3 |
| 2015 | 50 | 17.1 | 853.5 | 90.0 |
| 2016 | 44 | 37.3 | 1 640.3 | 97.7 |
| 2017 | 55 | 35.3 | 1 939.3 | 92.7 |
| 2018 | 56 | -38.4 | -2 152.3 | 80.4 |
| 2019 | 58 | 34.2 | 1 981.1 | 94.8 |
| 2020 | 46 | -15.5 | -711.3 | 69.6 |
| 2021 | 55 | 7.6 | 416.5 | 83.6 |
| 2022 | 44 | 29.8 | 1 313.0 | 97.7 |
| 2023 | 63 | 18.7 | 1 179.5 | 87.3 |
| 2024 | 69 | -14.9 | -1 028.7 | 72.5 |
| 2025 | 47 | 35.0 | 1 646.6 | 95.7 |
| 2026 | 38 | -6.1 | -232.4 | 71.1 |

### IS i OOS

| próba | transakcje | śr. pips | suma pips | win % |
|---|---|---|---|---|
| IS | 778 | 6.1 | 4 744.1 | 91.0 |
| OOS | 397 | 9.2 | 3 664.8 | 83.1 |

### Kapitał

| depozyt | kapitał końcowy | zwrot % | CAGR % | max obsunięcie % | obsunięcie z otwartymi (MAE) % | Sharpe | pominięte (depozyt) | pominięte (limit walut) | pominięte (hamulec) |
|---|---|---|---|---|---|---|---|---|---|
| 0.4% | 10 916 | 9.2 | 0.4 | -6.0 | -7.7 | 0.40 | 0 | 0 | 0 |

### Czas trwania transakcji i pozycje otwarte (D-062)

Dni = dni kalendarzowe od wejścia (open świecy) do wyjścia. Pozycja **OTWARTA** nie zamknęła się do końca danych (2026-11-07): jej „wyjście” to wycena po ostatnim close, a dni liczą się do tej daty. Zamknięte: **1175**, otwarte: **0** (razem 1175).

| grupa | transakcje | min | mediana | średnia | p90 | max | śr. pips netto | suma pips netto |
|---|---|---|---|---|---|---|---|---|
| zamknięte | 1175 | 1 | 2 | 7 | 28 | 33 | 7.2 | 8 409 |
| OTWARTE na koniec danych | 0 | — | — | — | — | — | — | — |
| wszystkie | 1175 | 1 | 2 | 7 | 28 | 33 | 7.2 | 8 409 |

| para | kier. | wejście | wyjście / stan na | dni | dni handlu | status | powód | pips netto |
|---|---|---|---|---|---|---|---|---|
| EURUSD | short | 2004-05-25 | 2004-06-09 | 15 | 11 | zamknięta | TP | 39.1 |
| EURUSD | short | 2004-05-26 | 2004-06-09 | 14 | 10 | zamknięta | TP | 39.1 |
| EURUSD | short | 2004-05-31 | 2004-06-09 | 9 | 7 | zamknięta | TP | 39.1 |
| EURUSD | short | 2004-07-05 | 2004-07-21 | 16 | 12 | zamknięta | TP | 39.1 |
| EURUSD | short | 2004-07-06 | 2004-07-21 | 15 | 11 | zamknięta | TP | 39.1 |
| EURUSD | short | 2004-07-07 | 2004-07-13 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | short | 2004-07-08 | 2004-07-13 | 5 | 3 | zamknięta | TP | 39.1 |
| EURUSD | long | 2004-08-23 | 2004-08-31 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | long | 2005-01-05 | 2005-02-02 | 28 | 20 | zamknięta | czas | -232.9 |
| EURUSD | long | 2005-01-06 | 2005-02-03 | 28 | 20 | zamknięta | czas | -245.0 |
| EURUSD | long | 2005-03-23 | 2005-04-19 | 28 | 20 | zamknięta | czas | -12.9 |
| EURUSD | long | 2005-03-24 | 2005-04-01 | 9 | 7 | zamknięta | TP | 39.1 |
| EURUSD | long | 2005-03-25 | 2005-03-30 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | short | 2005-07-11 | 2005-07-19 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | short | 2005-08-01 | 2005-08-19 | 18 | 14 | zamknięta | TP | 39.1 |
| EURUSD | short | 2005-08-02 | 2005-08-19 | 17 | 13 | zamknięta | TP | 39.1 |
| EURUSD | short | 2005-08-03 | 2005-08-17 | 14 | 10 | zamknięta | TP | 39.1 |
| EURUSD | short | 2005-08-07 | 2005-08-17 | 10 | 8 | zamknięta | TP | 39.1 |
| EURUSD | short | 2005-08-08 | 2005-08-16 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | short | 2005-08-09 | 2005-08-16 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | short | 2005-08-10 | 2005-08-16 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | short | 2005-08-31 | 2005-09-12 | 12 | 8 | zamknięta | TP | 39.1 |
| EURUSD | short | 2005-09-01 | 2005-09-06 | 5 | 3 | zamknięta | TP | 39.1 |
| EURUSD | short | 2005-12-13 | 2005-12-21 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | short | 2005-12-14 | 2005-12-21 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | short | 2005-12-16 | 2005-12-21 | 5 | 3 | zamknięta | TP | 39.1 |
| EURUSD | short | 2006-01-04 | 2006-02-01 | 28 | 20 | zamknięta | czas | -119.0 |
| EURUSD | short | 2006-01-23 | 2006-01-28 | 5 | 5 | zamknięta | TP | 39.1 |
| EURUSD | short | 2006-03-16 | 2006-03-24 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | long | 2006-06-08 | 2006-06-30 | 22 | 16 | zamknięta | TP | 39.1 |
| EURUSD | long | 2006-06-11 | 2006-06-16 | 5 | 5 | zamknięta | TP | 39.1 |
| EURUSD | long | 2006-07-12 | 2006-07-27 | 15 | 11 | zamknięta | TP | 39.1 |
| EURUSD | long | 2006-07-13 | 2006-07-27 | 14 | 10 | zamknięta | TP | 39.1 |
| EURUSD | long | 2006-07-16 | 2006-07-21 | 5 | 5 | zamknięta | TP | 39.1 |
| EURUSD | long | 2006-09-07 | 2006-09-21 | 14 | 10 | zamknięta | TP | 39.1 |
| EURUSD | short | 2006-10-25 | 2006-11-23 | 28 | 20 | zamknięta | czas | -231.0 |
| EURUSD | short | 2006-10-26 | 2006-11-24 | 28 | 20 | zamknięta | czas | -260.5 |
| EURUSD | short | 2006-10-31 | 2006-11-28 | 28 | 20 | zamknięta | czas | -416.0 |
| EURUSD | long | 2006-12-14 | 2007-01-03 | 20 | 12 | zamknięta | TP | 39.1 |
| EURUSD | long | 2006-12-15 | 2006-12-20 | 5 | 3 | zamknięta | TP | 39.1 |
| EURUSD | long | 2007-01-05 | 2007-02-02 | 28 | 20 | zamknięta | czas | -72.0 |
| EURUSD | long | 2007-01-09 | 2007-02-06 | 28 | 20 | zamknięta | czas | -103.9 |
| EURUSD | long | 2007-01-10 | 2007-01-24 | 14 | 10 | zamknięta | TP | 39.1 |
| EURUSD | long | 2007-05-02 | 2007-05-30 | 28 | 20 | zamknięta | czas | -157.0 |
| EURUSD | long | 2007-05-08 | 2007-05-15 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | long | 2007-05-09 | 2007-05-15 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | long | 2007-05-17 | 2007-06-05 | 19 | 13 | zamknięta | TP | 39.1 |
| EURUSD | long | 2007-05-21 | 2007-05-29 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | long | 2007-05-23 | 2007-05-29 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | long | 2007-05-30 | 2007-06-04 | 5 | 3 | zamknięta | TP | 39.1 |
| EURUSD | long | 2007-06-07 | 2007-06-22 | 15 | 11 | zamknięta | TP | 39.1 |
| EURUSD | long | 2007-06-10 | 2007-06-18 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | long | 2007-07-26 | 2007-08-03 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | long | 2007-08-13 | 2007-08-24 | 11 | 8 | zamknięta | TP | 39.1 |
| EURUSD | long | 2007-08-14 | 2007-08-23 | 9 | 6 | zamknięta | TP | 39.1 |
| EURUSD | long | 2007-12-14 | 2007-12-29 | 15 | 9 | zamknięta | TP | 39.1 |
| EURUSD | long | 2007-12-17 | 2007-12-27 | 10 | 6 | zamknięta | TP | 39.1 |
| EURUSD | long | 2007-12-19 | 2007-12-27 | 8 | 5 | zamknięta | TP | 32.0 |
| EURUSD | long | 2007-12-20 | 2007-12-27 | 7 | 4 | zamknięta | TP | 39.1 |
| EURUSD | long | 2008-04-24 | 2008-05-21 | 27 | 18 | zamknięta | TP | 39.1 |
| EURUSD | long | 2008-04-28 | 2008-05-21 | 23 | 16 | zamknięta | TP | 39.1 |
| EURUSD | short | 2008-09-21 | 2008-09-29 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | short | 2009-03-13 | 2009-04-09 | 28 | 20 | zamknięta | czas | -256.8 |
| EURUSD | short | 2009-03-16 | 2009-04-10 | 26 | 20 | zamknięta | czas | -295.9 |
| EURUSD | short | 2009-03-17 | 2009-04-13 | 28 | 20 | zamknięta | czas | -400.9 |
| EURUSD | short | 2009-04-30 | 2009-05-28 | 28 | 20 | zamknięta | czas | -698.8 |
| EURUSD | short | 2009-05-21 | 2009-05-26 | 5 | 3 | zamknięta | TP | 39.1 |
| EURUSD | long | 2009-07-29 | 2009-08-03 | 5 | 2 | zamknięta | TP | 39.1 |
| EURUSD | long | 2009-10-28 | 2009-11-05 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | long | 2009-12-07 | 2010-01-06 | 30 | 20 | zamknięta | czas | -509.7 |
| EURUSD | long | 2009-12-08 | 2010-01-07 | 30 | 20 | zamknięta | czas | -431.8 |
| EURUSD | long | 2009-12-10 | 2010-01-09 | 30 | 20 | zamknięta | czas | -274.2 |
| EURUSD | long | 2009-12-15 | 2010-01-14 | 30 | 20 | zamknięta | czas | -132.9 |
| EURUSD | long | 2009-12-17 | 2010-01-14 | 28 | 18 | zamknięta | TP | 39.1 |
| EURUSD | long | 2010-01-20 | 2010-02-17 | 28 | 20 | zamknięta | czas | -519.6 |
| EURUSD | short | 2010-03-12 | 2010-03-19 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | short | 2010-07-07 | 2010-07-12 | 5 | 3 | zamknięta | TP | 39.1 |
| EURUSD | short | 2010-07-13 | 2010-08-10 | 28 | 20 | zamknięta | czas | -464.9 |
| EURUSD | short | 2010-07-14 | 2010-08-11 | 28 | 20 | zamknięta | czas | -100.9 |
| EURUSD | short | 2010-07-26 | 2010-08-11 | 16 | 12 | zamknięta | TP | 39.1 |
| EURUSD | short | 2010-07-27 | 2010-08-11 | 15 | 11 | zamknięta | TP | 39.1 |
| EURUSD | short | 2010-07-28 | 2010-08-11 | 14 | 10 | zamknięta | TP | 39.1 |
| EURUSD | short | 2010-08-01 | 2010-08-11 | 10 | 8 | zamknięta | TP | 39.1 |
| EURUSD | short | 2010-08-04 | 2010-08-10 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | short | 2010-08-05 | 2010-08-10 | 5 | 3 | zamknięta | TP | 39.1 |
| EURUSD | short | 2010-09-01 | 2010-09-08 | 7 | 4 | zamknięta | TP | 39.1 |
| EURUSD | short | 2010-09-02 | 2010-09-08 | 6 | 3 | zamknięta | TP | 39.1 |
| EURUSD | short | 2010-09-13 | 2010-10-11 | 28 | 20 | zamknięta | czas | -1 010.2 |
| EURUSD | short | 2010-09-14 | 2010-10-12 | 28 | 20 | zamknięta | czas | -926.8 |
| EURUSD | short | 2010-09-15 | 2010-10-13 | 28 | 20 | zamknięta | czas | -956.9 |
| EURUSD | short | 2010-09-19 | 2010-10-15 | 26 | 20 | zamknięta | czas | -929.8 |
| EURUSD | short | 2010-09-20 | 2010-10-18 | 28 | 20 | zamknięta | czas | -871.3 |
| EURUSD | short | 2010-09-21 | 2010-10-19 | 28 | 20 | zamknięta | czas | -487.0 |
| EURUSD | long | 2010-11-24 | 2010-12-15 | 21 | 15 | zamknięta | TP | 39.1 |
| EURUSD | long | 2010-11-25 | 2010-12-04 | 9 | 7 | zamknięta | TP | 39.1 |
| EURUSD | long | 2010-11-26 | 2010-12-04 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | long | 2010-12-20 | 2010-12-29 | 9 | 5 | zamknięta | TP | 39.1 |
| EURUSD | long | 2010-12-22 | 2010-12-29 | 7 | 4 | zamknięta | TP | 112.3 |
| EURUSD | long | 2010-12-23 | 2010-12-29 | 6 | 3 | zamknięta | TP | 39.1 |
| EURUSD | long | 2010-12-24 | 2010-12-29 | 5 | 2 | zamknięta | TP | 39.1 |
| EURUSD | long | 2011-01-07 | 2011-01-13 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | long | 2011-05-10 | 2011-06-01 | 22 | 15 | zamknięta | TP | 39.1 |
| EURUSD | long | 2011-09-01 | 2011-10-03 | 32 | 20 | zamknięta | czas | -1 068.8 |
| EURUSD | short | 2011-10-13 | 2011-10-18 | 5 | 3 | zamknięta | TP | 39.1 |
| EURUSD | short | 2012-01-19 | 2012-01-28 | 9 | 7 | zamknięta | TP | 39.1 |
| EURUSD | short | 2012-01-23 | 2012-01-28 | 5 | 5 | zamknięta | TP | 39.1 |
| EURUSD | short | 2012-02-24 | 2012-03-01 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | short | 2012-04-24 | 2012-05-02 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | long | 2012-05-03 | 2012-05-31 | 28 | 20 | zamknięta | czas | -796.1 |
| EURUSD | long | 2012-05-07 | 2012-06-04 | 28 | 20 | zamknięta | czas | -551.6 |
| EURUSD | long | 2012-05-08 | 2012-06-05 | 28 | 20 | zamknięta | czas | -531.2 |
| EURUSD | short | 2012-08-26 | 2012-09-21 | 26 | 20 | zamknięta | czas | -465.4 |
| EURUSD | short | 2012-09-05 | 2012-10-03 | 28 | 20 | zamknięta | czas | -323.4 |
| EURUSD | short | 2012-09-06 | 2012-10-04 | 28 | 20 | zamknięta | czas | -384.0 |
| EURUSD | short | 2012-09-09 | 2012-10-05 | 26 | 20 | zamknięta | czas | -220.7 |
| EURUSD | short | 2012-09-10 | 2012-10-08 | 28 | 20 | zamknięta | czas | -216.2 |
| EURUSD | short | 2012-09-11 | 2012-09-28 | 17 | 13 | zamknięta | TP | 39.1 |
| EURUSD | short | 2012-09-12 | 2012-09-26 | 14 | 10 | zamknięta | TP | 39.1 |
| EURUSD | short | 2012-09-13 | 2012-09-20 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | long | 2012-10-25 | 2012-10-31 | 5 | 3 | zamknięta | TP | 39.1 |
| EURUSD | long | 2012-11-08 | 2012-11-16 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | long | 2013-01-03 | 2013-01-11 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | long | 2013-02-15 | 2013-02-20 | 5 | 3 | zamknięta | TP | 39.1 |
| EURUSD | long | 2013-02-21 | 2013-03-22 | 29 | 20 | zamknięta | czas | -369.2 |
| EURUSD | long | 2013-03-01 | 2013-03-08 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | long | 2013-05-09 | 2013-06-03 | 25 | 17 | zamknięta | TP | 39.1 |
| EURUSD | short | 2013-06-03 | 2013-06-26 | 23 | 17 | zamknięta | TP | 39.1 |
| EURUSD | short | 2013-06-04 | 2013-06-26 | 22 | 16 | zamknięta | TP | 39.1 |
| EURUSD | short | 2013-06-05 | 2013-06-26 | 21 | 15 | zamknięta | TP | 39.1 |
| EURUSD | short | 2013-07-15 | 2013-08-12 | 28 | 20 | zamknięta | czas | -233.7 |
| EURUSD | short | 2013-07-18 | 2013-08-15 | 28 | 20 | zamknięta | czas | -241.9 |
| EURUSD | short | 2013-07-21 | 2013-08-16 | 26 | 20 | zamknięta | czas | -174.9 |
| EURUSD | long | 2013-08-29 | 2013-09-10 | 12 | 8 | zamknięta | TP | 39.1 |
| EURUSD | long | 2013-09-01 | 2013-09-09 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | long | 2013-09-02 | 2013-09-09 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | long | 2013-11-01 | 2013-11-30 | 29 | 20 | zamknięta | TP | 39.1 |
| EURUSD | long | 2013-11-05 | 2013-11-27 | 22 | 15 | zamknięta | TP | 39.1 |
| EURUSD | long | 2013-11-08 | 2013-11-13 | 5 | 3 | zamknięta | TP | 39.1 |
| EURUSD | long | 2013-12-19 | 2013-12-28 | 9 | 5 | zamknięta | TP | 39.1 |
| EURUSD | long | 2013-12-23 | 2013-12-28 | 5 | 3 | zamknięta | TP | 39.1 |
| EURUSD | long | 2014-03-27 | 2014-04-09 | 14 | 10 | zamknięta | TP | 39.1 |
| EURUSD | long | 2014-04-03 | 2014-04-08 | 5 | 3 | zamknięta | TP | 39.1 |
| EURUSD | long | 2014-05-11 | 2014-06-06 | 26 | 20 | zamknięta | czas | -117.1 |
| EURUSD | long | 2014-05-12 | 2014-06-09 | 28 | 20 | zamknięta | czas | -164.7 |
| EURUSD | long | 2014-05-13 | 2014-06-10 | 28 | 20 | zamknięta | czas | -169.6 |
| EURUSD | long | 2014-05-14 | 2014-06-11 | 28 | 20 | zamknięta | czas | -183.3 |
| EURUSD | long | 2014-05-15 | 2014-06-12 | 28 | 20 | zamknięta | czas | -167.3 |
| EURUSD | long | 2014-05-18 | 2014-06-13 | 26 | 20 | zamknięta | czas | -167.9 |
| EURUSD | long | 2014-05-21 | 2014-06-18 | 28 | 20 | zamknięta | czas | -93.0 |
| EURUSD | long | 2014-06-12 | 2014-06-18 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | short | 2014-06-23 | 2014-07-16 | 23 | 17 | zamknięta | TP | 39.1 |
| EURUSD | short | 2014-06-24 | 2014-07-15 | 21 | 15 | zamknięta | TP | 39.1 |
| EURUSD | short | 2015-04-23 | 2015-05-21 | 28 | 20 | zamknięta | czas | -296.8 |
| EURUSD | short | 2015-04-27 | 2015-05-25 | 28 | 20 | zamknięta | czas | -95.2 |
| EURUSD | short | 2015-04-28 | 2015-05-26 | 28 | 20 | zamknięta | TP | 39.1 |
| EURUSD | short | 2015-05-05 | 2015-05-11 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | short | 2015-05-13 | 2015-05-19 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | short | 2015-10-08 | 2015-10-22 | 14 | 9 | zamknięta | TP | 39.1 |
| EURUSD | short | 2015-10-11 | 2015-10-19 | 8 | 5 | zamknięta | TP | 39.1 |
| EURUSD | short | 2015-10-12 | 2015-10-19 | 7 | 4 | zamknięta | TP | 39.1 |
| EURUSD | short | 2015-10-14 | 2015-10-19 | 5 | 3 | zamknięta | TP | 158.6 |
| EURUSD | long | 2015-10-27 | 2015-11-27 | 31 | 20 | zamknięta | czas | -457.4 |
| EURUSD | short | 2015-12-09 | 2015-12-18 | 9 | 7 | zamknięta | TP | 39.1 |
| EURUSD | short | 2015-12-11 | 2015-12-17 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | short | 2016-02-04 | 2016-02-23 | 19 | 13 | zamknięta | TP | 39.1 |
| EURUSD | short | 2016-02-09 | 2016-02-16 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | short | 2016-03-17 | 2016-03-24 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | long | 2016-04-13 | 2016-04-18 | 5 | 3 | zamknięta | TP | 39.1 |
| EURUSD | long | 2016-05-15 | 2016-06-06 | 22 | 16 | zamknięta | TP | 39.1 |
| EURUSD | long | 2016-05-16 | 2016-06-06 | 21 | 15 | zamknięta | TP | 39.1 |
| EURUSD | long | 2016-05-17 | 2016-06-06 | 20 | 14 | zamknięta | TP | 39.1 |
| EURUSD | long | 2016-05-18 | 2016-06-03 | 16 | 12 | zamknięta | TP | 39.1 |
| EURUSD | long | 2016-05-22 | 2016-06-03 | 12 | 10 | zamknięta | TP | 39.1 |
| EURUSD | long | 2016-05-23 | 2016-06-03 | 11 | 9 | zamknięta | TP | 39.1 |
| EURUSD | short | 2016-08-16 | 2016-08-26 | 10 | 8 | zamknięta | TP | 39.1 |
| EURUSD | short | 2016-11-02 | 2016-11-10 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | short | 2016-11-03 | 2016-11-08 | 5 | 3 | zamknięta | TP | 39.1 |
| EURUSD | short | 2016-12-30 | 2017-01-04 | 5 | 3 | zamknięta | TP | 145.8 |
| EURUSD | short | 2017-01-05 | 2017-01-12 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | short | 2017-01-12 | 2017-02-10 | 29 | 20 | zamknięta | czas | -61.2 |
| EURUSD | short | 2017-01-13 | 2017-02-11 | 29 | 20 | zamknięta | czas | -2.3 |
| EURUSD | short | 2017-01-20 | 2017-01-31 | 11 | 7 | zamknięta | TP | 39.1 |
| EURUSD | short | 2017-03-16 | 2017-03-30 | 15 | 11 | zamknięta | TP | 39.1 |
| EURUSD | short | 2017-03-20 | 2017-03-30 | 11 | 9 | zamknięta | TP | 39.1 |
| EURUSD | short | 2017-03-21 | 2017-03-30 | 10 | 8 | zamknięta | TP | 39.1 |
| EURUSD | short | 2017-03-23 | 2017-03-29 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | long | 2017-09-25 | 2017-10-24 | 29 | 20 | zamknięta | czas | -96.7 |
| EURUSD | long | 2017-10-03 | 2017-10-11 | 8 | 5 | zamknięta | TP | 39.1 |
| EURUSD | long | 2017-10-05 | 2017-10-11 | 6 | 3 | zamknięta | TP | 39.1 |
| EURUSD | long | 2017-10-26 | 2017-11-04 | 8 | 5 | zamknięta | TP | 39.1 |
| EURUSD | long | 2017-10-31 | 2017-11-15 | 15 | 10 | zamknięta | TP | 39.1 |
| EURUSD | long | 2017-11-06 | 2017-11-11 | 5 | 5 | zamknięta | TP | 39.1 |
| EURUSD | long | 2017-12-06 | 2017-12-21 | 15 | 11 | zamknięta | TP | 39.1 |
| EURUSD | long | 2017-12-07 | 2017-12-15 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | long | 2017-12-08 | 2017-12-14 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | long | 2018-02-08 | 2018-02-14 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | long | 2018-03-16 | 2018-03-21 | 5 | 3 | zamknięta | TP | 39.1 |
| EURUSD | long | 2018-04-03 | 2018-04-09 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | long | 2018-04-22 | 2018-05-21 | 29 | 20 | zamknięta | czas | -485.9 |
| EURUSD | long | 2018-04-23 | 2018-05-22 | 29 | 20 | zamknięta | czas | -422.4 |
| EURUSD | long | 2018-04-25 | 2018-05-23 | 28 | 20 | zamknięta | czas | -464.5 |
| EURUSD | long | 2018-04-26 | 2018-05-24 | 28 | 20 | zamknięta | czas | -385.3 |
| EURUSD | long | 2018-04-29 | 2018-05-25 | 26 | 20 | zamknięta | czas | -441.9 |
| EURUSD | long | 2018-04-30 | 2018-05-28 | 28 | 20 | zamknięta | czas | -456.5 |
| EURUSD | long | 2018-05-01 | 2018-05-29 | 28 | 20 | zamknięta | czas | -455.4 |
| EURUSD | long | 2018-05-03 | 2018-05-31 | 28 | 20 | zamknięta | czas | -296.8 |
| EURUSD | long | 2018-05-06 | 2018-05-14 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | long | 2018-05-07 | 2018-05-14 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | long | 2018-05-15 | 2018-06-13 | 29 | 20 | zamknięta | czas | -17.1 |
| EURUSD | long | 2018-05-16 | 2018-06-14 | 29 | 20 | zamknięta | czas | -251.7 |
| EURUSD | long | 2018-05-17 | 2018-06-07 | 21 | 14 | zamknięta | TP | 39.1 |
| EURUSD | short | 2018-07-05 | 2018-07-12 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | short | 2018-08-21 | 2018-09-04 | 14 | 10 | zamknięta | TP | 39.1 |
| EURUSD | short | 2018-08-23 | 2018-09-20 | 28 | 20 | zamknięta | czas | -234.2 |
| EURUSD | short | 2018-09-17 | 2018-09-28 | 11 | 9 | zamknięta | TP | 39.1 |
| EURUSD | short | 2018-09-18 | 2018-09-27 | 9 | 7 | zamknięta | TP | 39.1 |
| EURUSD | short | 2018-12-07 | 2018-12-12 | 5 | 3 | zamknięta | TP | 39.1 |
| EURUSD | short | 2018-12-28 | 2019-01-03 | 6 | 3 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-01-29 | 2019-02-07 | 9 | 7 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-01-30 | 2019-02-07 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-02-01 | 2019-02-06 | 5 | 3 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-02-21 | 2019-03-06 | 13 | 8 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-02-26 | 2019-03-06 | 8 | 5 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-02-27 | 2019-03-06 | 7 | 4 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-02-28 | 2019-03-06 | 6 | 3 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-04-08 | 2019-04-23 | 15 | 11 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-04-09 | 2019-04-23 | 14 | 10 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-04-10 | 2019-04-18 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-05-09 | 2019-05-16 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-06-03 | 2019-06-17 | 14 | 10 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-06-04 | 2019-06-14 | 10 | 8 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-06-06 | 2019-06-14 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-06-23 | 2019-07-01 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-06-25 | 2019-07-01 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-06-26 | 2019-07-01 | 5 | 3 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-08-06 | 2019-08-12 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-08-07 | 2019-08-12 | 5 | 3 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-10-09 | 2019-11-07 | 28 | 20 | zamknięta | czas | -85.7 |
| EURUSD | short | 2019-10-10 | 2019-11-08 | 28 | 20 | zamknięta | czas | -21.1 |
| EURUSD | short | 2019-10-13 | 2019-11-09 | 26 | 20 | zamknięta | czas | 4.4 |
| EURUSD | short | 2019-10-14 | 2019-11-12 | 28 | 20 | zamknięta | czas | -9.9 |
| EURUSD | short | 2019-10-15 | 2019-11-13 | 28 | 20 | zamknięta | czas | 21.0 |
| EURUSD | short | 2019-10-16 | 2019-11-09 | 23 | 17 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-10-17 | 2019-10-25 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-10-31 | 2019-11-06 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-11-01 | 2019-11-06 | 5 | 3 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-12-03 | 2020-01-01 | 29 | 20 | zamknięta | czas | -143.8 |
| EURUSD | short | 2019-12-04 | 2020-01-03 | 30 | 20 | zamknięta | czas | -89.9 |
| EURUSD | short | 2019-12-11 | 2020-01-10 | 30 | 20 | zamknięta | czas | -16.3 |
| EURUSD | short | 2019-12-12 | 2019-12-21 | 9 | 7 | zamknięta | TP | 39.1 |
| EURUSD | short | 2019-12-30 | 2020-01-04 | 5 | 4 | zamknięta | TP | 39.1 |
| EURUSD | long | 2020-01-20 | 2020-02-18 | 29 | 20 | zamknięta | czas | -254.4 |
| EURUSD | long | 2020-01-21 | 2020-02-20 | 30 | 20 | zamknięta | czas | -287.7 |
| EURUSD | long | 2020-01-22 | 2020-02-21 | 30 | 20 | zamknięta | czas | -299.0 |
| EURUSD | long | 2020-01-24 | 2020-02-25 | 32 | 20 | zamknięta | czas | -207.2 |
| EURUSD | long | 2020-01-27 | 2020-02-01 | 5 | 5 | zamknięta | TP | 39.1 |
| EURUSD | short | 2020-02-27 | 2020-03-19 | 21 | 15 | zamknięta | TP | 39.1 |
| EURUSD | short | 2020-03-02 | 2020-03-18 | 16 | 12 | zamknięta | TP | 39.1 |
| EURUSD | short | 2020-05-18 | 2020-05-25 | 7 | 4 | zamknięta | TP | 39.1 |
| EURUSD | short | 2020-05-27 | 2020-06-26 | 30 | 20 | zamknięta | czas | -209.7 |
| EURUSD | short | 2020-05-28 | 2020-06-29 | 32 | 20 | zamknięta | czas | -169.9 |
| EURUSD | short | 2020-05-31 | 2020-06-30 | 30 | 20 | zamknięta | czas | -120.0 |
| EURUSD | short | 2020-06-01 | 2020-07-01 | 30 | 20 | zamknięta | czas | -128.7 |
| EURUSD | short | 2020-06-02 | 2020-07-02 | 30 | 20 | zamknięta | czas | -55.0 |
| EURUSD | long | 2020-09-21 | 2020-10-06 | 15 | 11 | zamknięta | TP | 39.1 |
| EURUSD | long | 2020-09-22 | 2020-09-30 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | long | 2020-09-23 | 2020-09-29 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | long | 2021-01-11 | 2021-02-09 | 29 | 20 | zamknięta | czas | -136.2 |
| EURUSD | long | 2021-01-14 | 2021-02-12 | 29 | 20 | zamknięta | czas | -32.6 |
| EURUSD | long | 2021-01-15 | 2021-02-13 | 29 | 20 | zamknięta | czas | -32.8 |
| EURUSD | long | 2021-02-02 | 2021-02-10 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | long | 2021-02-03 | 2021-02-10 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | long | 2021-02-04 | 2021-02-10 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | long | 2021-03-04 | 2021-03-31 | 28 | 20 | zamknięta | czas | -320.3 |
| EURUSD | long | 2021-03-05 | 2021-04-01 | 28 | 20 | zamknięta | czas | -191.8 |
| EURUSD | long | 2021-03-24 | 2021-04-07 | 15 | 11 | zamknięta | TP | 39.1 |
| EURUSD | long | 2021-03-25 | 2021-04-06 | 13 | 9 | zamknięta | TP | 39.1 |
| EURUSD | long | 2021-03-26 | 2021-04-05 | 11 | 7 | zamknięta | TP | 39.1 |
| EURUSD | long | 2021-03-28 | 2021-04-06 | 9 | 7 | zamknięta | TP | 39.1 |
| EURUSD | long | 2021-03-29 | 2021-04-05 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | short | 2021-04-07 | 2021-05-05 | 28 | 20 | zamknięta | czas | -138.1 |
| EURUSD | short | 2021-05-16 | 2021-06-04 | 19 | 15 | zamknięta | TP | 39.1 |
| EURUSD | long | 2021-06-13 | 2021-07-09 | 26 | 20 | zamknięta | czas | -238.0 |
| EURUSD | long | 2021-06-14 | 2021-07-12 | 28 | 20 | zamknięta | czas | -260.1 |
| EURUSD | short | 2021-07-27 | 2021-08-06 | 10 | 8 | zamknięta | TP | 39.1 |
| EURUSD | short | 2021-07-28 | 2021-08-06 | 9 | 7 | zamknięta | TP | 39.1 |
| EURUSD | short | 2021-07-29 | 2021-08-04 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | short | 2021-08-29 | 2021-09-16 | 18 | 14 | zamknięta | TP | 39.1 |
| EURUSD | short | 2021-08-30 | 2021-09-16 | 17 | 13 | zamknięta | TP | 39.1 |
| EURUSD | short | 2021-08-31 | 2021-09-13 | 13 | 9 | zamknięta | TP | 39.1 |
| EURUSD | short | 2021-09-01 | 2021-09-13 | 12 | 8 | zamknięta | TP | 39.1 |
| EURUSD | short | 2021-09-02 | 2021-09-08 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | short | 2021-12-23 | 2021-12-30 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | short | 2021-12-24 | 2021-12-30 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | short | 2022-01-12 | 2022-01-19 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | short | 2022-02-04 | 2022-02-11 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | short | 2022-05-19 | 2022-06-10 | 22 | 16 | zamknięta | TP | 39.1 |
| EURUSD | short | 2022-05-22 | 2022-06-10 | 19 | 15 | zamknięta | TP | 39.1 |
| EURUSD | short | 2022-05-23 | 2022-06-01 | 9 | 7 | zamknięta | TP | 39.1 |
| EURUSD | short | 2022-05-25 | 2022-06-01 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | short | 2022-10-24 | 2022-11-03 | 9 | 7 | zamknięta | TP | 39.1 |
| EURUSD | short | 2022-10-25 | 2022-11-01 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | short | 2022-11-11 | 2022-12-09 | 28 | 20 | zamknięta | czas | -368.3 |
| EURUSD | short | 2022-11-15 | 2022-11-22 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | long | 2023-02-06 | 2023-03-04 | 26 | 20 | zamknięta | czas | -165.6 |
| EURUSD | long | 2023-02-17 | 2023-03-14 | 25 | 17 | zamknięta | TP | 39.1 |
| EURUSD | long | 2023-02-22 | 2023-03-07 | 13 | 9 | zamknięta | TP | 39.1 |
| EURUSD | long | 2023-02-23 | 2023-03-02 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | long | 2023-05-11 | 2023-06-09 | 29 | 20 | zamknięta | czas | -162.1 |
| EURUSD | long | 2023-05-15 | 2023-06-13 | 29 | 20 | zamknięta | czas | -85.3 |
| EURUSD | long | 2023-05-16 | 2023-06-14 | 29 | 20 | zamknięta | czas | -23.5 |
| EURUSD | long | 2023-05-17 | 2023-06-15 | 29 | 20 | zamknięta | TP | 39.1 |
| EURUSD | long | 2023-05-23 | 2023-06-13 | 21 | 14 | zamknięta | TP | 39.1 |
| EURUSD | long | 2023-05-25 | 2023-06-13 | 19 | 13 | zamknięta | TP | 84.4 |
| EURUSD | long | 2023-07-30 | 2023-08-29 | 30 | 20 | zamknięta | czas | -156.0 |
| EURUSD | long | 2023-08-13 | 2023-09-11 | 29 | 20 | zamknięta | czas | -194.9 |
| EURUSD | long | 2023-08-14 | 2023-09-12 | 29 | 20 | zamknięta | czas | -157.5 |
| EURUSD | long | 2023-08-15 | 2023-08-30 | 15 | 10 | zamknięta | TP | 39.1 |
| EURUSD | long | 2023-08-22 | 2023-08-30 | 8 | 5 | zamknięta | TP | 39.1 |
| EURUSD | short | 2023-11-08 | 2023-12-07 | 29 | 20 | zamknięta | czas | -71.5 |
| EURUSD | short | 2023-11-16 | 2023-12-06 | 20 | 13 | zamknięta | TP | 39.1 |
| EURUSD | short | 2023-11-17 | 2023-12-06 | 19 | 12 | zamknięta | TP | 39.1 |
| EURUSD | short | 2023-12-19 | 2024-01-06 | 18 | 11 | zamknięta | TP | 39.1 |
| EURUSD | short | 2023-12-22 | 2024-01-03 | 12 | 6 | zamknięta | TP | 39.1 |
| EURUSD | short | 2023-12-26 | 2024-01-03 | 8 | 5 | zamknięta | TP | 39.1 |
| EURUSD | short | 2023-12-27 | 2024-01-03 | 7 | 4 | zamknięta | TP | 39.1 |
| EURUSD | long | 2024-01-17 | 2024-01-25 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | long | 2024-01-18 | 2024-01-25 | 7 | 5 | zamknięta | TP | 39.1 |
| EURUSD | long | 2024-01-19 | 2024-01-25 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | long | 2024-01-26 | 2024-02-03 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | long | 2024-02-05 | 2024-02-21 | 16 | 12 | zamknięta | TP | 39.1 |
| EURUSD | long | 2024-03-22 | 2024-04-18 | 28 | 20 | zamknięta | czas | -219.1 |
| EURUSD | long | 2024-03-26 | 2024-04-09 | 15 | 11 | zamknięta | TP | 39.1 |
| EURUSD | long | 2024-03-27 | 2024-04-04 | 9 | 7 | zamknięta | TP | 39.1 |
| EURUSD | long | 2024-03-28 | 2024-04-04 | 8 | 6 | zamknięta | TP | 39.1 |
| EURUSD | long | 2024-03-29 | 2024-04-03 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | long | 2024-04-10 | 2024-05-03 | 23 | 17 | zamknięta | TP | 39.1 |
| EURUSD | long | 2024-04-11 | 2024-05-03 | 22 | 16 | zamknięta | TP | 39.1 |
| EURUSD | short | 2024-05-05 | 2024-05-31 | 26 | 20 | zamknięta | czas | -95.8 |
| EURUSD | short | 2024-05-09 | 2024-06-06 | 28 | 20 | zamknięta | czas | -110.2 |
| EURUSD | short | 2024-05-13 | 2024-06-10 | 28 | 20 | zamknięta | TP | 39.1 |
| EURUSD | short | 2024-05-14 | 2024-06-10 | 27 | 19 | zamknięta | TP | 39.1 |
| EURUSD | short | 2024-05-16 | 2024-05-22 | 6 | 4 | zamknięta | TP | 39.1 |
| EURUSD | short | 2024-07-02 | 2024-07-30 | 28 | 20 | zamknięta | czas | -68.6 |
| EURUSD | short | 2024-07-03 | 2024-07-31 | 28 | 20 | zamknięta | czas | -31.5 |
| EURUSD | short | 2024-07-04 | 2024-08-01 | 28 | 20 | zamknięta | czas | 22.2 |
| EURUSD | short | 2024-08-04 | 2024-09-02 | 29 | 20 | zamknięta | czas | -157.5 |
| EURUSD | long | 2024-10-01 | 2024-10-30 | 28 | 20 | zamknięta | czas | -242.3 |
| EURUSD | long | 2024-10-02 | 2024-10-31 | 28 | 20 | zamknięta | czas | -188.1 |
| EURUSD | long | 2024-10-03 | 2024-11-01 | 28 | 20 | zamknięta | czas | -149.2 |
| EURUSD | long | 2024-10-06 | 2024-11-02 | 26 | 20 | zamknięta | czas | -131.8 |
| EURUSD | long | 2024-10-07 | 2024-11-05 | 28 | 20 | zamknięta | czas | -100.0 |
| EURUSD | long | 2024-10-08 | 2024-11-06 | 28 | 20 | zamknięta | czas | -42.9 |
| EURUSD | long | 2024-10-09 | 2024-11-08 | 29 | 20 | zamknięta | czas | -146.2 |
| EURUSD | long | 2024-10-10 | 2024-11-09 | 29 | 20 | zamknięta | czas | -210.9 |
| EURUSD | long | 2024-10-13 | 2024-11-12 | 29 | 20 | zamknięta | czas | -261.9 |
| EURUSD | long | 2024-10-14 | 2024-11-14 | 30 | 20 | zamknięta | czas | -342.6 |
| EURUSD | long | 2024-10-15 | 2024-11-06 | 21 | 15 | zamknięta | TP | 39.1 |
| EURUSD | long | 2024-10-16 | 2024-11-02 | 16 | 12 | zamknięta | TP | 39.1 |
| EURUSD | long | 2024-10-21 | 2024-10-31 | 9 | 7 | zamknięta | TP | 39.1 |
| EURUSD | long | 2024-11-08 | 2024-12-07 | 29 | 20 | zamknięta | czas | -229.7 |
| EURUSD | long | 2024-11-11 | 2024-12-10 | 29 | 20 | zamknięta | czas | -158.4 |
| EURUSD | long | 2024-11-13 | 2024-12-11 | 28 | 20 | zamknięta | czas | -83.5 |
| EURUSD | long | 2024-11-14 | 2024-11-20 | 6 | 4 | zamknięta | TP | 42.4 |
| EURUSD | short | 2025-01-22 | 2025-02-01 | 10 | 8 | zamknięta | TP | 36.0 |
| EURUSD | short | 2025-01-23 | 2025-02-01 | 9 | 7 | zamknięta | TP | 38.0 |
| EURUSD | short | 2025-01-24 | 2025-02-01 | 8 | 6 | zamknięta | TP | 37.4 |
| EURUSD | short | 2025-02-14 | 2025-02-20 | 6 | 4 | zamknięta | TP | 37.2 |
| EURUSD | short | 2025-03-05 | 2025-04-01 | 28 | 20 | zamknięta | czas | -175.4 |
| EURUSD | short | 2025-03-06 | 2025-03-27 | 21 | 15 | zamknięta | TP | 37.2 |
| EURUSD | short | 2025-03-07 | 2025-03-27 | 20 | 14 | zamknięta | TP | 36.1 |
| EURUSD | short | 2025-03-10 | 2025-03-25 | 15 | 11 | zamknięta | TP | 65.5 |
| EURUSD | short | 2025-03-11 | 2025-03-25 | 14 | 10 | zamknięta | TP | 37.2 |
| EURUSD | long | 2025-05-07 | 2025-05-21 | 14 | 9 | zamknięta | TP | 37.4 |
| EURUSD | long | 2025-05-11 | 2025-05-21 | 10 | 7 | zamknięta | TP | 59.3 |
| EURUSD | long | 2025-07-10 | 2025-07-22 | 12 | 8 | zamknięta | TP | 46.0 |
| EURUSD | long | 2025-07-13 | 2025-07-22 | 9 | 7 | zamknięta | TP | 48.8 |
| EURUSD | long | 2025-07-28 | 2025-08-06 | 9 | 7 | zamknięta | TP | 39.2 |
| EURUSD | long | 2025-10-08 | 2025-10-17 | 9 | 6 | zamknięta | TP | 70.3 |
| EURUSD | long | 2025-10-30 | 2025-11-14 | 15 | 11 | zamknięta | TP | 42.1 |
| EURUSD | long | 2025-10-31 | 2025-11-14 | 14 | 10 | zamknięta | TP | 42.0 |
| EURUSD | short | 2025-12-01 | 2026-01-01 | 31 | 20 | zamknięta | czas | -148.3 |
| EURUSD | short | 2025-12-02 | 2026-01-03 | 32 | 20 | zamknięta | czas | -116.6 |
| EURUSD | short | 2025-12-04 | 2026-01-06 | 33 | 20 | zamknięta | czas | -52.0 |
| EURUSD | short | 2025-12-05 | 2026-01-07 | 33 | 20 | zamknięta | czas | -48.1 |
| EURUSD | short | 2025-12-08 | 2026-01-08 | 31 | 20 | zamknięta | czas | -39.2 |
| EURUSD | long | 2026-01-08 | 2026-01-21 | 13 | 9 | zamknięta | TP | 41.1 |
| EURUSD | long | 2026-01-09 | 2026-01-21 | 12 | 8 | zamknięta | TP | 41.4 |
| EURUSD | long | 2026-02-19 | 2026-03-20 | 29 | 20 | zamknięta | czas | -211.2 |
| EURUSD | long | 2026-02-20 | 2026-02-26 | 6 | 3 | zamknięta | TP | 41.6 |
| EURUSD | long | 2026-03-03 | 2026-03-30 | 28 | 20 | zamknięta | czas | -231.5 |
| EURUSD | long | 2026-03-04 | 2026-03-11 | 7 | 5 | zamknięta | TP | 44.0 |
| EURUSD | short | 2026-07-29 | 2026-08-27 | 29 | 20 | zamknięta | czas | -190.7 |
| EURUSD | short | 2026-08-02 | 2026-08-31 | 29 | 20 | zamknięta | czas | -79.3 |
| EURUSD | short | 2026-08-03 | 2026-09-01 | 29 | 20 | zamknięta | czas | -89.7 |
| EURUSD | short | 2026-08-04 | 2026-09-02 | 29 | 20 | zamknięta | czas | -58.9 |
| EURUSD | short | 2026-08-05 | 2026-08-13 | 8 | 6 | zamknięta | TP | 36.8 |
| EURUSD | short | 2026-08-17 | 2026-09-14 | 28 | 20 | zamknięta | TP | 51.2 |
| EURUSD | short | 2026-08-18 | 2026-09-14 | 27 | 19 | zamknięta | TP | 36.6 |
| EURUSD | short | 2026-08-19 | 2026-08-27 | 8 | 6 | zamknięta | TP | 33.6 |

Tabela pokazuje wszystkie otwarte i najdłuższe zamknięte (400 z 1175); pełna lista: trades.parquet i tabela transakcji w dashboardzie (kolumny „dni” i „status”).

## Walidacja

- **Benchmark losowych wejść** (1000 losowań, te same pary, kierunki i wyjście): wynik 7.16 pips/transakcję, percentyl **99.1** (losowe: 5%=-10.24, mediana=-2.54, 95%=4.77).

- **Deflated Sharpe Ratio**: 0.474 (Sharpe na transakcję 0.055, próg przy 24 próbach 0.058).

- **PBO** (CSCV, 16 bloków, 24 wariantów): 0.415 — szansa, że najlepszy wariant IS wypada poniżej mediany poza próbą.

- **Walk-forward** (okna kotwiczone, wybór najlepszego wariantu przed każdym oknem): 480 transakcji, śr. 7.57 pips, 0.09 R.

- **Bootstrap 95%** średnich pipsów: całość [0.42; 13.40], OOS [1.31; 16.39].

- **Spread**: ×1 7.16, ×1,5 6.71, ×2 6.26 pips/transakcję.

- TP i SL w tej samej świecy bez rozstrzygnięcia: 0.00% transakcji.

- **Noce (swap pominięty, O5)**: średnio 6.8 nocy na transakcję, 100% transakcji przez 21:00 UTC; wynik netto przy koszcie nocy 0,5 pipsa: 3.78, 1 pips: 0.40 pips/transakcję.

- **Korelacja z innymi strategiami** (D-075, tygodniowe sumy R najlepszego wariantu, min. 26 wspólnych tygodni): simple -0.26, Combined 1 +0.20, RSI jedna para +0.19, RSI 2 +0.18 (zamrożona), 3 Candles -0.16, 5 X EMA -0.10, Strategia 6 +0.10, Strategia 5 +0.09. Niska (|r| < 0,3) = dobry składnik księgi.

## Znane ograniczenia

- Dane: świece dzienne Yahoo (D-058) — historia od ok. 2003; stara historia Yahoo ma pojedyncze brakujące dni i świece płaskie (odrzucone w warstwie czyszczenia). Yahoo nie podaje bid/ask ani wolumenu.

- Swapy: tabela 0 (O5: swapy = 0, tabela niewypełniona) (D-075; przy 0 — pominięte, O5). Spread stały z tabeli. TP i SL w tej samej świecy D1 — przyjmowany SL (brak danych wewnątrz świecy).

- Kapitał: zwrot liczony na nominale w walucie kwotowanej (dla EUR/GBP, EUR/JPY, USD/JPY, USD/CHF, USD/CAD przybliżenie — pomija zmianę kursu przeliczenia w trakcie transakcji).

- Benchmark losowy nie stosuje reguły jednej pozycji na parę.

## Kod strategii

```python

TIMEFRAME = "D1"   # 20 lat świec dziennych zamiast 2 lat H1 — wiele różnych rynków, a nie dwa trendy

HYPOTHESIS = """Wersja 3 strategii „mały TP bez stopu”. Mały cel bez stopu zarabia tylko wtedy, gdy cena ma skłonność do
powrotu; traci, gdy cena jedzie w jedną stronę. v2 wchodziła z trendem (SMA rośnie → long), czyli najczęściej na końcu ruchu
i seriami w złą stronę. Tu wchodzimy odwrotnie: tylko gdy cena odjechała od krótkiej średniej (z-score z 10 dni ≤ −próg →
long, ≥ +próg → short), a płatnikiem jest ten, kto musi zamknąć pozycję po gwałtownym ruchu (płynność). Dwie odmiany:
„spokój” — tylko gdy rynek nie trenduje (Efficiency Ratio z 20 dni < 0,3), „cofnięcie” — tylko w stronę długiego trendu
(SMA100 rośnie → tylko long na spadku, maleje → tylko short na wzroście). Mały TP w pipsach, bez stopu cenowego,
zamknięcie po cenie rynkowej po 5 / 10 / 20 dniach handlu."""

# (tryb, próg z-score, TP w pipsach)
CONFIGS = [(m, z, tp) for m in ("spokoj", "cofniecie") for z in (1.0, 1.5) for tp in (20, 40)]
PARAMS = {"cfg": list(range(len(CONFIGS)))}   # 8 wersji

EXITS = [{"kind": "level", "cap": 5}, {"kind": "level", "cap": 10}, {"kind": "level", "cap": 20}]   # dni handlu
SIZING = [0.4]      # ≈ 0,01 lota EUR/USD (≈ 39 USD depozytu przy 10 000 USD)
PYRAMID = 25        # warunek może trwać kilka dni z rzędu — każdy dzień to nowa pozycja (jak „codziennie”)
EXPLORE = False


def _dir(df, p, ind):
    mode, zthr, _ = CONFIGS[p["cfg"]]
    z = ind.zscore(df.close, 10)
    long_ = z <= -zthr
    short = z >= zthr
    if mode == "spokoj":
        calm = ind.efficiency_ratio(df.close, 20) < 0.3
        long_, short = long_ & calm, short & calm
    else:
        sma = ind.sma(df.close, 100)
        long_, short = long_ & ind.rising(sma, 5), short & ind.falling(sma, 5)
    return long_.fillna(False).astype("int8") - short.fillna(False).astype("int8")


def signals(df, p, ind):
    if df.attrs.get("pair") != "EURUSD":
        return pd.Series(0, index=df.index, dtype="int8")
    return _dir(df, p, ind)


def levels(df, p, ind):
    d = _dir(df, p, ind).replace(0, np.nan)
    tp = df.close + d * CONFIGS[p["cfg"]][2] * 0.0001   # zamknięcie dnia ≈ open następnego (cena wejścia)
    return pd.DataFrame({"tp": tp, "sl": np.nan}, index=df.index)

```

## Pytania do recenzenta

1. Czy OOS i walk-forward potwierdzają IS, czy najlepszy wariant to efekt przeszukania?

2. Czy sąsiednie warianty (podobne TP/SL) dają podobny wynik — płaskowyż czy pojedynczy pik?

3. Czy wynik nie opiera się na jednej parze lub jednym roku?

4. Co w kodzie wejścia może być dopasowane do historii?
