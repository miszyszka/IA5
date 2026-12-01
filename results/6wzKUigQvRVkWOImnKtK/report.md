# Raport strategii: D4

Run `20261201-172317` · silnik 0.15.0 · kod `eacbc8e0c92d8c83` · dane `68c7d1f447671a36`

## Werdykt: 🟢 ZIELONY — wszystkie testy zaliczone

| test | wynik | wartość |
|---|---|---|
| expectancy netto OOS > 0 | ✔ | 530.64 |
| percentyl benchmarku ≥ 95 | ✔ | 100.00 |
| PBO < 0,3 | nie dotyczy | — |
| DSR ≥ 0,95 | ✔ | 1.00 |
| dodatni przy spreadzie ×1,5 | ✔ | 634.53 |

## Hipoteza

Kurs, który spadł o co najmniej 5% poniżej swojej średniej z ok. 3 lat (756 dni handlu), wraca w jej stronę:
parytet siły nabywczej, bilanse handlowe i polityka banków centralnych działają wolno, ale w skali lat ciągną kurs
z powrotem. Tylko long (cena ≥ 5% poniżej średniej). Jedno wejście na tydzień (co najmniej 5 dni handlu od poprzedniego
w tej parze), zawsze ta sama wielkość. Zamknięcie tylko na powrocie do średniej, bez stop lossa i bez limitu czasu.
Liczone tylko od 2016-11-11 (ostatnie 10 lat); średnia 3-letnia korzysta z wcześniejszych danych.
Hipoteza zapisana PRZED liczeniem.

## Dane i model wykonania

- Pary: AUDUSD, EURGBP, EURJPY, EURUSD, GBPUSD, USDCAD, USDCHF, USDJPY; świece D1 od 1996-10-30 do 2026-11-30; źródło: yahoo.

- In-sample do 2019-05-24, out-of-sample (ostatnie 25%) od tej daty. Ranking i wybór wariantu tylko po IS. OOS tego okresu widziało już 10 wersji kodu strategii i 15 kandydatów eksploracji; ta strategia: 1 wersji. To dużo — OOS traci czystość; prawdziwym testem jest forward od zamrożenia (W4).

- Świece dzienne (D-058): sygnał na zamknięciu dnia (północ w Londynie), wejście na open następnego dnia; okno B11 nie dotyczy; wyjście na dowolnej świecy, także po nocy i weekendzie (D-032). TP i SL w tej samej świecy: przyjęty SL (pesymistycznie — świece D1 nie mówią, co padło pierwsze; transakcja z flagą `ambiguous`, B5) — na świecach dziennych ten pesymizm jest większy niż na H1: ciasne TP/SL w ATR dziennym często mieszczą się w jednej świecy..

- Spread raz na transakcję (pips): EURUSD 0.9, USDJPY 1.4, GBPUSD 1.5, EURGBP 1.7, AUDUSD 1.7, USDCHF 1.9, USDCAD 2, EURJPY 2.1. Swapy pominięte (O5) — liczba nocy i stres „koszt nocy” w walidacji (D-054).

- Dokładanie (D-034): do 10 pozycji naraz w parze, tylko w jednym kierunku; każda pozycja ma własne TP i limit czasu, wyjście wskaźnikowe zamyka wszystkie naraz. Waga pozycji (|sygnał|) mnoży depozyt w symulacji kapitału; pipsy, R, ranking, DSR, PBO i benchmark losowy liczone są na pozycję, bez wag.

- Świece H1 Yahoo po warstwie czyszczenia (D8, D-039): AUDUSD: odrzucone 149, uzupełnione 0 (luki ≤ 3 h), 0 przerw w danych (0 h); EURGBP: odrzucone 69, uzupełnione 0 (luki ≤ 3 h), 0 przerw w danych (0 h); EURJPY: odrzucone 235, uzupełnione 0 (luki ≤ 3 h), 1 przerw w danych (17 h); EURUSD: odrzucone 131, uzupełnione 0 (luki ≤ 3 h), 3 przerw w danych (20 h); GBPUSD: odrzucone 106, uzupełnione 0 (luki ≤ 3 h), 1 przerw w danych (3 h); USDCAD: odrzucone 118, uzupełnione 0 (luki ≤ 3 h), 0 przerw w danych (0 h); USDCHF: odrzucone 106, uzupełnione 0 (luki ≤ 3 h), 0 przerw w danych (0 h); USDJPY: odrzucone 278, uzupełnione 0 (luki ≤ 3 h), 6 przerw w danych (29 h). Transakcja nachodząca na przerwę w danych albo na świecę uzupełnioną jest anulowana; weekendy, święta i godziny, których brakuje we wszystkich parach, nie są przerwą (B12).

- Kapitał 10,000 USD, dźwignia 30:1, depozyt na pozycję: 1%; suma depozytów ≤ 100% kapitału.

- Zasady portfela: bez limitu walut, hamulca i celu zmienności.

## Skala przeszukiwania

- **Przetestowane warianty: 1** (1 wejścia × 1 wyjść).

- Pominięte sygnały, średnio na wariant: 465 (limit otwartych pozycji w parze), 0.0 (brak danych do wyjścia); 0 wejść w rozgrzewce ATR, 0 sygnałów poza oknem 07:00–17:00 czasu polskiego (B11), anulowane transakcje, średnio na wariant: 2.0 (przerwa w dostępie do danych), 0.0 (sygnał, wejście lub wyjście na świecy uzupełnionej) — D-032.

## Top 10 wariantów (ranking po IS, min. 30 transakcji IS)

| # | wyjście | parametry | IS trans. | IS śr. R | IS śr. pips | IS win % | OOS trans. | OOS śr. R | OOS śr. pips |
|---|---|---|---|---|---|---|---|---|---|
| 1 | poziomy TP/SL ze strategii, bez limitu czasu | — | 64 | 9.16 | 792.39 | 100.0 | 96 | 6.76 | 530.64 |

## Najlepszy wariant IS: poziomy TP/SL ze strategii, bez limitu czasu (—)

### Według pary

| para | transakcje | śr. pips | suma pips | win % |
|---|---|---|---|---|
| AUDUSD | 47 | 522.3 | 24 545.8 | 100.0 |
| EURGBP | 4 | 480.0 | 1 920.1 | 100.0 |
| EURJPY | 20 | 921.3 | 18 425.1 | 100.0 |
| EURUSD | 28 | 938.0 | 26 264.6 | 100.0 |
| GBPUSD | 10 | 664.1 | 6 641.0 | 100.0 |
| USDCAD | 13 | 774.1 | 10 063.2 | 100.0 |
| USDCHF | 23 | 185.3 | 4 262.4 | 56.5 |
| USDJPY | 15 | 635.5 | 9 531.8 | 100.0 |

### Według roku

| rok | transakcje | śr. pips | suma pips | win % |
|---|---|---|---|---|
| 2017 | 32 | 999.5 | 31 985.2 | 100.0 |
| 2018 | 12 | 650.7 | 7 808.2 | 100.0 |
| 2020 | 32 | 595.0 | 19 038.7 | 100.0 |
| 2021 | 5 | 559.5 | 2 797.6 | 100.0 |
| 2022 | 29 | 643.3 | 18 655.5 | 100.0 |
| 2023 | 10 | 589.2 | 5 891.9 | 100.0 |
| 2025 | 10 | 807.6 | 8 075.5 | 100.0 |
| 2026 | 30 | 246.7 | 7 401.4 | 66.7 |

### IS i OOS

| próba | transakcje | śr. pips | suma pips | win % |
|---|---|---|---|---|
| IS | 64 | 792.4 | 50 712.7 | 100.0 |
| OOS | 96 | 530.6 | 50 941.2 | 89.6 |

### Kapitał

| depozyt | kapitał końcowy | zwrot % | CAGR % | max obsunięcie % | obsunięcie z otwartymi (MAE) % | Sharpe | pominięte (depozyt) | pominięte (limit walut) | pominięte (hamulec) |
|---|---|---|---|---|---|---|---|---|---|
| 1.0% | 102 487 | 924.9 | 26.1 | -9.6 | -96.0 | 1.25 | 0 | 0 | 0 |

### Czas trwania transakcji i pozycje otwarte (D-062)

Dni = dni kalendarzowe od wejścia (open świecy) do wyjścia. Pozycja **OTWARTA** nie zamknęła się do końca danych (2026-11-28): jej „wyjście” to wycena po ostatnim close, a dni liczą się do tej daty. Zamknięte: **140**, otwarte: **20** (razem 160).

| grupa | transakcje | min | mediana | średnia | p90 | max | śr. pips netto | suma pips netto |
|---|---|---|---|---|---|---|---|---|
| zamknięte | 140 | 3 | 265 | 393 | 1 047 | 1 094 | 705.6 | 98 785 |
| OTWARTE na koniec danych | 20 | 1 081 | 2 418 | 2 404 | 3 653 | 3 666 | 143.5 | 2 869 |
| wszystkie | 160 | 3 | 306 | 644 | 1 186 | 3 666 | 635.3 | 101 654 |

Pozycje otwarte mają w tabeli poniżej status OTWARTA; ich wynik jest niezrealizowany (suma 2 869 pips netto).

| para | kier. | wejście | wyjście / stan na | dni | dni handlu | status | powód | pips netto |
|---|---|---|---|---|---|---|---|---|
| AUDUSD | long | 2016-11-14 | 2017-09-08 | 299 | 211 | zamknięta | TP | 515.7 |
| EURJPY | long | 2016-11-14 | 2017-09-18 | 309 | 204 | zamknięta | TP | 1 661.6 |
| EURUSD | long | 2016-11-14 | 2017-08-29 | 289 | 200 | zamknięta | TP | 1 161.2 |
| GBPUSD | long | 2016-11-14 | 2026-11-28 | 3 666 | 2 541 | OTWARTA | otwarta | 520.4 |
| AUDUSD | long | 2016-11-21 | 2017-07-27 | 249 | 176 | zamknięta | TP | 730.9 |
| EURJPY | long | 2016-11-21 | 2017-09-18 | 302 | 199 | zamknięta | TP | 1 475.8 |
| GBPUSD | long | 2016-11-21 | 2026-11-28 | 3 659 | 2 536 | OTWARTA | otwarta | 774.6 |
| EURUSD | long | 2016-11-22 | 2017-08-28 | 280 | 194 | zamknięta | TP | 1 328.7 |
| AUDUSD | long | 2016-11-28 | 2017-07-27 | 242 | 171 | zamknięta | TP | 602.9 |
| EURJPY | long | 2016-11-28 | 2017-09-18 | 295 | 194 | zamknięta | TP | 1 254.2 |
| GBPUSD | long | 2016-11-28 | 2026-11-28 | 3 652 | 2 531 | OTWARTA | otwarta | 614.6 |
| EURUSD | long | 2016-11-29 | 2017-08-25 | 270 | 188 | zamknięta | TP | 1 328.4 |
| AUDUSD | long | 2016-12-05 | 2017-07-27 | 235 | 166 | zamknięta | TP | 594.8 |
| GBPUSD | long | 2016-12-05 | 2026-11-28 | 3 645 | 2 526 | OTWARTA | otwarta | 428.0 |
| EURJPY | long | 2016-12-06 | 2017-09-18 | 287 | 189 | zamknięta | TP | 948.2 |
| EURUSD | long | 2016-12-06 | 2017-08-25 | 263 | 183 | zamknięta | TP | 1 171.6 |
| AUDUSD | long | 2016-12-12 | 2017-07-27 | 228 | 161 | zamknięta | TP | 575.0 |
| GBPUSD | long | 2016-12-12 | 2026-11-28 | 3 638 | 2 521 | OTWARTA | otwarta | 504.6 |
| EURJPY | long | 2016-12-13 | 2017-09-12 | 274 | 181 | zamknięta | TP | 954.6 |
| EURUSD | long | 2016-12-13 | 2017-08-25 | 256 | 178 | zamknięta | TP | 1 268.3 |
| AUDUSD | long | 2016-12-19 | 2017-07-27 | 221 | 156 | zamknięta | TP | 722.2 |
| GBPUSD | long | 2016-12-19 | 2026-11-28 | 3 631 | 2 516 | OTWARTA | otwarta | 608.4 |
| EURJPY | long | 2016-12-20 | 2017-09-12 | 267 | 176 | zamknięta | TP | 1 004.0 |
| EURUSD | long | 2016-12-20 | 2017-08-03 | 227 | 157 | zamknięta | TP | 1 485.9 |
| AUDUSD | long | 2016-12-26 | 2017-07-27 | 214 | 151 | zamknięta | TP | 825.7 |
| GBPUSD | long | 2016-12-26 | 2026-11-28 | 3 624 | 2 511 | OTWARTA | otwarta | 807.9 |
| EURJPY | long | 2016-12-27 | 2017-09-12 | 260 | 171 | zamknięta | TP | 918.4 |
| EURUSD | long | 2016-12-27 | 2017-08-03 | 220 | 152 | zamknięta | TP | 1 413.6 |
| AUDUSD | long | 2017-01-02 | 2017-07-26 | 206 | 145 | zamknięta | TP | 781.7 |
| GBPUSD | long | 2017-01-02 | 2026-11-28 | 3 617 | 2 506 | OTWARTA | otwarta | 748.4 |
| EURJPY | long | 2017-01-03 | 2017-08-30 | 240 | 158 | zamknięta | TP | 873.1 |
| EURUSD | long | 2017-01-04 | 2017-08-02 | 211 | 146 | zamknięta | TP | 1 429.2 |
| AUDUSD | long | 2017-01-09 | 2017-07-20 | 193 | 136 | zamknięta | TP | 667.7 |
| GBPUSD | long | 2017-01-10 | 2026-11-28 | 3 609 | 2 501 | OTWARTA | otwarta | 926.1 |
| EURJPY | long | 2017-01-11 | 2017-08-30 | 232 | 153 | zamknięta | TP | 919.2 |
| EURUSD | long | 2017-01-11 | 2017-08-01 | 203 | 140 | zamknięta | TP | 1 272.7 |
| AUDUSD | long | 2017-01-16 | 2017-07-20 | 186 | 131 | zamknięta | TP | 469.2 |
| EURJPY | long | 2017-01-18 | 2017-08-02 | 197 | 129 | zamknięta | TP | 1 053.4 |
| EURUSD | long | 2017-01-18 | 2017-07-31 | 195 | 134 | zamknięta | TP | 1 108.5 |
| GBPUSD | long | 2017-01-18 | 2026-11-28 | 3 601 | 2 496 | OTWARTA | otwarta | 708.0 |
| USDCAD | long | 2017-09-07 | 2017-10-27 | 50 | 36 | zamknięta | TP | 757.5 |
| USDCAD | long | 2017-09-14 | 2017-10-27 | 43 | 31 | zamknięta | TP | 711.4 |
| USDCAD | long | 2018-01-29 | 2018-03-16 | 46 | 34 | zamknięta | TP | 701.4 |
| USDCHF | long | 2018-02-02 | 2018-04-23 | 81 | 57 | zamknięta | TP | 517.9 |
| USDJPY | long | 2018-02-14 | 2018-10-01 | 230 | 151 | zamknięta | TP | 602.7 |
| USDCHF | long | 2018-02-15 | 2018-04-24 | 69 | 49 | zamknięta | TP | 500.4 |
| USDJPY | long | 2018-02-21 | 2018-09-28 | 220 | 145 | zamknięta | TP | 632.4 |
| USDJPY | long | 2018-03-01 | 2018-09-28 | 212 | 140 | zamknięta | TP | 697.7 |
| USDJPY | long | 2018-03-08 | 2018-09-28 | 205 | 135 | zamknięta | TP | 737.5 |
| USDJPY | long | 2018-03-16 | 2018-09-28 | 197 | 130 | zamknięta | TP | 714.1 |
| USDJPY | long | 2018-03-23 | 2018-09-28 | 190 | 125 | zamknięta | TP | 841.4 |
| USDJPY | long | 2018-03-29 | 2018-09-27 | 182 | 119 | zamknięta | TP | 683.0 |
| USDJPY | long | 2018-04-05 | 2018-09-27 | 175 | 114 | zamknięta | TP | 614.2 |
| USDJPY | long | 2018-04-15 | 2018-09-27 | 165 | 109 | zamknięta | TP | 565.4 |
| AUDUSD | long | 2018-09-09 | 2020-12-11 | 823 | 561 | zamknięta | TP | 409.7 |
| AUDUSD | long | 2018-09-16 | 2020-12-11 | 816 | 556 | zamknięta | TP | 381.5 |
| AUDUSD | long | 2018-10-03 | 2020-12-12 | 800 | 544 | zamknięta | TP | 430.0 |
| AUDUSD | long | 2018-10-10 | 2020-12-12 | 793 | 539 | zamknięta | TP | 461.0 |
| AUDUSD | long | 2018-10-17 | 2020-12-11 | 785 | 533 | zamknięta | TP | 414.1 |
| AUDUSD | long | 2018-10-24 | 2020-12-11 | 778 | 528 | zamknięta | TP | 460.8 |
| AUDUSD | long | 2018-11-01 | 2020-12-11 | 771 | 523 | zamknięta | TP | 440.4 |
| AUDUSD | long | 2018-12-20 | 2020-12-12 | 723 | 490 | zamknięta | TP | 412.4 |
| AUDUSD | long | 2018-12-28 | 2020-12-11 | 714 | 484 | zamknięta | TP | 490.6 |
| AUDUSD | long | 2019-01-08 | 2020-12-11 | 703 | 479 | zamknięta | TP | 377.8 |
| EURJPY | long | 2019-08-01 | 2020-08-05 | 370 | 247 | zamknięta | TP | 644.7 |
| EURJPY | long | 2019-08-08 | 2020-08-06 | 364 | 243 | zamknięta | TP | 705.4 |
| EURJPY | long | 2019-08-18 | 2020-08-06 | 354 | 238 | zamknięta | TP | 749.5 |
| EURJPY | long | 2019-08-26 | 2020-08-06 | 346 | 233 | zamknięta | TP | 791.2 |
| EURJPY | long | 2019-09-02 | 2020-08-06 | 339 | 228 | zamknięta | TP | 910.6 |
| EURJPY | long | 2019-09-10 | 2020-08-12 | 337 | 226 | zamknięta | TP | 671.4 |
| EURJPY | long | 2019-09-19 | 2020-08-12 | 328 | 219 | zamknięta | TP | 627.0 |
| EURJPY | long | 2019-09-26 | 2020-08-12 | 321 | 214 | zamknięta | TP | 796.5 |
| EURJPY | long | 2019-10-03 | 2020-08-12 | 314 | 209 | zamknięta | TP | 845.0 |
| EURJPY | long | 2019-10-14 | 2020-08-12 | 303 | 204 | zamknięta | TP | 621.4 |
| EURGBP | long | 2019-12-13 | 2020-03-12 | 90 | 59 | zamknięta | TP | 496.2 |
| EURUSD | long | 2020-02-13 | 2020-03-10 | 26 | 17 | zamknięta | TP | 578.5 |
| EURGBP | long | 2020-02-14 | 2020-03-12 | 27 | 18 | zamknięta | TP | 478.6 |
| EURUSD | long | 2020-02-21 | 2020-03-10 | 18 | 12 | zamknięta | TP | 668.7 |
| USDCHF | long | 2020-03-09 | 2020-03-20 | 11 | 9 | zamknięta | TP | 556.1 |
| USDJPY | long | 2020-03-09 | 2020-03-20 | 11 | 8 | zamknięta | TP | 645.8 |
| EURUSD | long | 2020-03-23 | 2020-07-21 | 121 | 81 | zamknięta | TP | 780.3 |
| EURUSD | long | 2020-04-02 | 2020-07-21 | 110 | 73 | zamknięta | TP | 626.0 |
| EURUSD | long | 2020-04-16 | 2020-07-21 | 96 | 63 | zamknięta | TP | 613.0 |
| EURUSD | long | 2020-04-23 | 2020-07-21 | 89 | 58 | zamknięta | TP | 696.6 |
| EURUSD | long | 2020-05-05 | 2020-07-21 | 77 | 51 | zamknięta | TP | 632.4 |
| EURUSD | long | 2020-05-12 | 2020-07-21 | 70 | 46 | zamknięta | TP | 625.7 |
| USDCHF | long | 2020-07-22 | 2022-05-04 | 651 | 457 | zamknięta | TP | 500.2 |
| USDCHF | long | 2020-07-29 | 2022-05-04 | 644 | 452 | zamknięta | TP | 672.4 |
| USDCHF | long | 2020-08-06 | 2022-05-04 | 636 | 447 | zamknięta | TP | 694.4 |
| USDCHF | long | 2020-08-16 | 2022-05-03 | 625 | 441 | zamknięta | TP | 700.4 |
| USDCHF | long | 2020-08-23 | 2022-05-03 | 618 | 436 | zamknięta | TP | 665.3 |
| USDCHF | long | 2020-08-30 | 2022-05-02 | 610 | 430 | zamknięta | TP | 744.8 |
| USDCHF | long | 2020-09-06 | 2022-05-02 | 603 | 425 | zamknięta | TP | 643.0 |
| USDCHF | long | 2020-09-14 | 2022-05-02 | 595 | 420 | zamknięta | TP | 689.5 |
| USDCHF | long | 2020-09-21 | 2022-05-02 | 588 | 415 | zamknięta | TP | 617.6 |
| USDCHF | long | 2020-09-28 | 2022-05-02 | 581 | 410 | zamknięta | TP | 532.1 |
| USDJPY | long | 2020-11-06 | 2021-03-16 | 130 | 87 | zamknięta | TP | 573.5 |
| USDJPY | long | 2020-11-20 | 2021-03-16 | 116 | 78 | zamknięta | TP | 546.3 |
| USDJPY | long | 2020-12-17 | 2021-03-10 | 83 | 57 | zamknięta | TP | 560.5 |
| USDJPY | long | 2020-12-24 | 2021-03-10 | 76 | 52 | zamknięta | TP | 548.0 |
| USDJPY | long | 2021-01-04 | 2021-03-10 | 65 | 47 | zamknięta | TP | 569.3 |
| USDCAD | long | 2021-02-25 | 2022-07-14 | 505 | 353 | zamknięta | TP | 700.0 |
| USDCAD | long | 2021-03-12 | 2022-07-14 | 490 | 342 | zamknięta | TP | 678.4 |
| USDCAD | long | 2021-03-19 | 2022-07-14 | 483 | 337 | zamknięta | TP | 717.3 |
| USDCAD | long | 2021-04-01 | 2022-07-14 | 469 | 327 | zamknięta | TP | 661.0 |
| USDCAD | long | 2021-04-11 | 2022-07-14 | 459 | 321 | zamknięta | TP | 670.9 |
| USDCAD | long | 2021-04-18 | 2022-07-14 | 452 | 316 | zamknięta | TP | 684.5 |
| USDCAD | long | 2021-04-25 | 2022-07-14 | 445 | 311 | zamknięta | TP | 710.6 |
| USDCAD | long | 2021-05-02 | 2022-07-14 | 438 | 306 | zamknięta | TP | 916.4 |
| USDCAD | long | 2021-05-09 | 2022-07-14 | 431 | 301 | zamknięta | TP | 1 077.5 |
| USDCAD | long | 2021-05-16 | 2022-07-14 | 424 | 296 | zamknięta | TP | 1 076.4 |
| EURGBP | long | 2022-03-07 | 2022-09-16 | 194 | 139 | zamknięta | TP | 500.0 |
| EURUSD | long | 2022-04-13 | 2025-04-11 | 1 094 | 762 | zamknięta | TP | 572.7 |
| EURGBP | long | 2022-04-14 | 2022-09-16 | 155 | 110 | zamknięta | TP | 445.3 |
| EURUSD | long | 2022-04-20 | 2025-04-11 | 1 087 | 757 | zamknięta | TP | 616.5 |
| EURUSD | long | 2022-04-27 | 2025-04-11 | 1 080 | 752 | zamknięta | TP | 908.2 |
| EURUSD | long | 2022-05-05 | 2025-04-11 | 1 072 | 747 | zamknięta | TP | 919.3 |
| EURUSD | long | 2022-05-12 | 2025-04-11 | 1 065 | 742 | zamknięta | TP | 1 074.8 |
| EURUSD | long | 2022-05-19 | 2025-04-11 | 1 058 | 737 | zamknięta | TP | 870.8 |
| EURUSD | long | 2022-05-26 | 2025-04-11 | 1 051 | 732 | zamknięta | TP | 713.5 |
| EURUSD | long | 2022-06-02 | 2025-04-11 | 1 044 | 727 | zamknięta | TP | 692.3 |
| EURUSD | long | 2022-06-09 | 2025-04-11 | 1 037 | 722 | zamknięta | TP | 820.1 |
| EURUSD | long | 2022-06-16 | 2025-04-11 | 1 030 | 717 | zamknięta | TP | 887.4 |
| AUDUSD | long | 2022-07-06 | 2022-10-07 | 93 | 67 | zamknięta | TP | 357.5 |
| AUDUSD | long | 2022-07-13 | 2022-10-07 | 86 | 62 | zamknięta | TP | 410.2 |
| AUDUSD | long | 2022-09-06 | 2022-10-07 | 31 | 23 | zamknięta | TP | 413.1 |
| AUDUSD | long | 2022-09-13 | 2022-10-07 | 24 | 18 | zamknięta | TP | 400.6 |
| AUDUSD | long | 2022-09-20 | 2022-10-07 | 17 | 13 | zamknięta | TP | 448.8 |
| AUDUSD | long | 2022-09-27 | 2022-10-07 | 10 | 8 | zamknięta | TP | 702.8 |
| AUDUSD | long | 2022-10-04 | 2022-10-07 | 3 | 3 | zamknięta | TP | 624.6 |
| AUDUSD | long | 2022-10-11 | 2023-01-27 | 107 | 77 | zamknięta | TP | 871.1 |
| AUDUSD | long | 2022-10-18 | 2023-01-27 | 100 | 72 | zamknięta | TP | 818.1 |
| AUDUSD | long | 2022-10-25 | 2023-01-27 | 93 | 67 | zamknięta | TP | 745.9 |
| AUDUSD | long | 2022-11-02 | 2023-01-27 | 86 | 62 | zamknięta | TP | 732.3 |
| AUDUSD | long | 2022-11-09 | 2023-01-27 | 79 | 57 | zamknięta | TP | 616.9 |
| AUDUSD | long | 2022-11-16 | 2023-01-27 | 72 | 52 | zamknięta | TP | 355.0 |
| AUDUSD | long | 2022-11-23 | 2023-01-27 | 65 | 47 | zamknięta | TP | 473.6 |
| AUDUSD | long | 2022-11-30 | 2023-01-27 | 58 | 42 | zamknięta | TP | 438.7 |
| AUDUSD | long | 2022-12-07 | 2023-01-27 | 51 | 37 | zamknięta | TP | 423.9 |
| AUDUSD | long | 2022-12-16 | 2023-01-27 | 42 | 30 | zamknięta | TP | 416.3 |
| AUDUSD | long | 2023-02-27 | 2026-02-12 | 1 081 | 738 | zamknięta | TP | 391.3 |
| AUDUSD | long | 2023-03-06 | 2026-02-12 | 1 074 | 733 | zamknięta | TP | 373.6 |
| AUDUSD | long | 2023-03-13 | 2026-02-12 | 1 067 | 728 | zamknięta | TP | 494.4 |
| AUDUSD | long | 2023-03-20 | 2026-02-12 | 1 060 | 723 | zamknięta | TP | 418.4 |
| AUDUSD | long | 2023-03-26 | 2026-02-13 | 1 054 | 719 | zamknięta | TP | 482.0 |
| AUDUSD | long | 2023-04-02 | 2026-02-13 | 1 047 | 714 | zamknięta | TP | 482.4 |
| AUDUSD | long | 2023-04-09 | 2026-02-13 | 1 040 | 709 | zamknięta | TP | 472.0 |
| AUDUSD | long | 2023-04-16 | 2026-03-11 | 1 059 | 721 | zamknięta | TP | 442.6 |
| AUDUSD | long | 2023-04-24 | 2026-03-11 | 1 051 | 716 | zamknięta | TP | 446.5 |
| AUDUSD | long | 2023-05-01 | 2026-03-12 | 1 045 | 712 | zamknięta | TP | 528.9 |
| USDCHF | long | 2023-07-11 | 2026-11-28 | 1 235 | 848 | OTWARTA | otwarta | -432.5 |
| USDCHF | long | 2023-07-18 | 2026-11-28 | 1 228 | 843 | OTWARTA | otwarta | -221.4 |
| USDCHF | long | 2023-07-26 | 2026-11-28 | 1 220 | 838 | OTWARTA | otwarta | -260.3 |
| USDCHF | long | 2023-08-03 | 2026-11-28 | 1 212 | 833 | OTWARTA | otwarta | -387.1 |
| USDCHF | long | 2023-08-10 | 2026-11-28 | 1 205 | 828 | OTWARTA | otwarta | -412.8 |
| USDCHF | long | 2023-08-17 | 2026-11-28 | 1 198 | 823 | OTWARTA | otwarta | -427.3 |
| USDCHF | long | 2023-08-30 | 2026-11-28 | 1 185 | 814 | OTWARTA | otwarta | -426.0 |
| USDCHF | long | 2023-11-29 | 2026-11-28 | 1 095 | 751 | OTWARTA | otwarta | -413.9 |
| USDCHF | long | 2023-12-06 | 2026-11-28 | 1 088 | 746 | OTWARTA | otwarta | -394.3 |
| USDCHF | long | 2023-12-13 | 2026-11-28 | 1 081 | 741 | OTWARTA | otwarta | -396.2 |

## Walidacja

- **Benchmark losowych wejść** (1000 losowań, te same pary, kierunki i wyjście): wynik 635.34 pips/transakcję, percentyl **100.0** (losowe: 5%=-131.77, mediana=43.95, 95%=231.91).

- **Deflated Sharpe Ratio**: 1.000 (Sharpe na transakcję 2.959, próg przy 1 próbach 0.000).

- **PBO** (CSCV, — bloków, 1 wariantów): — — szansa, że najlepszy wariant IS wypada poniżej mediany poza próbą.

- **Walk-forward** (okna kotwiczone, wybór najlepszego wariantu przed każdym oknem): 90 transakcji, śr. 516.32 pips, 6.52 R.

- **Bootstrap 95%** średnich pipsów: całość [578.03; 692.28], OOS [457.31; 596.62].

- **Spread**: ×1 635.34, ×1,5 634.53, ×2 633.71 pips/transakcję.

- TP i SL w tej samej świecy bez rozstrzygnięcia: 0.00% transakcji.

- **Noce (swap pominięty, O5)**: średnio 644.4 nocy na transakcję, 100% transakcji przez 21:00 UTC; wynik netto przy koszcie nocy 0,5 pipsa: 313.12, 1 pips: -9.11 pips/transakcję.

- **Korelacja z innymi strategiami** (D-075, tygodniowe sumy R najlepszego wariantu, min. 26 wspólnych tygodni): D2 +0.49, D4 v2 +0.41, D3 +0.26, 5 X EMA +0.20, 4H +0.16, power of 3 +0.16, Strategia 6 -0.12, Powrót v2 jedna para +0.11. Niska (|r| < 0,3) = dobry składnik księgi.

## Forward test od zamrożenia (W4, D-056)

- Zamrożona 2026-11-30; oceniany wariant: poziomy TP/SL ze strategii, bez limitu czasu (zamrożony, nie ranking); oczekiwanie sprzed zamrożenia: 635.34 pips / 7.72 R na transakcję (160 transakcji).
- Jeszcze żadnej transakcji od zamrożenia.

## Znane ograniczenia

- Dane: świece dzienne Yahoo (D-058) — historia od ok. 2003; stara historia Yahoo ma pojedyncze brakujące dni i świece płaskie (odrzucone w warstwie czyszczenia). Yahoo nie podaje bid/ask ani wolumenu.

- Swapy: tabela 0 (O5: swapy = 0, tabela niewypełniona) (D-075; przy 0 — pominięte, O5). Spread stały z tabeli. TP i SL w tej samej świecy D1 — przyjmowany SL (brak danych wewnątrz świecy).

- Kapitał: zwrot liczony na nominale w walucie kwotowanej (dla EUR/GBP, EUR/JPY, USD/JPY, USD/CHF, USD/CAD przybliżenie — pomija zmianę kursu przeliczenia w trakcie transakcji).

- Benchmark losowy nie stosuje reguły jednej pozycji na parę.

- **Pozycje otwarte (D-061, wyjście bez limitu czasu):** 20 z 160 transakcji (12.5%) nie zamknęło się do końca danych — liczone po ostatnim close jako wynik niezrealizowany; średnio 143.46 pips netto na pozycję. Wynik realny zależy od tego, czy cena jeszcze wróci do poziomu; nie ma stopu, więc przegrywająca pozycja trwa.

## Kod strategii

```python

TIMEFRAME = "D1"

HYPOTHESIS = """Kurs, który spadł o co najmniej 5% poniżej swojej średniej z ok. 3 lat (756 dni handlu), wraca w jej stronę:
parytet siły nabywczej, bilanse handlowe i polityka banków centralnych działają wolno, ale w skali lat ciągną kurs
z powrotem. Tylko long (cena ≥ 5% poniżej średniej). Jedno wejście na tydzień (co najmniej 5 dni handlu od poprzedniego
w tej parze), zawsze ta sama wielkość. Zamknięcie tylko na powrocie do średniej, bez stop lossa i bez limitu czasu.
Liczone tylko od 2016-11-11 (ostatnie 10 lat); średnia 3-letnia korzysta z wcześniejszych danych.
Hipoteza zapisana PRZED liczeniem."""

# Jeden wariant: żadnych parametrów, jedno wyjście.
START = "2016-11-11"      # ostatnie 10 lat (stała data — sygnały wcześniejsze są wyzerowane)
MEAN_DAYS = 756           # średnia 3-letnia: 3 × 252 dni handlu
BAND = 0.05               # 5% od średniej
GAP_DAYS = 5              # jedno wejście na tydzień (5 dni handlu od poprzedniego)

PYRAMID = 10              # maksimum silnika: do 10 pozycji naraz w parze (w jednym kierunku)
SIZING = [1]              # zawsze 1% kapitału jako depozyt
EXITS = [{"kind": "level", "cap": 0}]     # TP = średnia (levels), bez SL i BEZ limitu czasu (D-061): zamknięcie tylko na średniej


def levels(df, p, ind):
    """Zamknięcie na przecięciu średniej: cel = średnia z 756 dni policzona na świecy sygnału. Bez SL."""
    return pd.DataFrame({"tp": ind.sma(df.close, MEAN_DAYS)}, index=df.index)


def signals(df, p, ind):
    sma = ind.sma(df.close, MEAN_DAYS)
    dev = (df.close / sma - 1.0).to_numpy()
    live = (df.index >= pd.Timestamp(START, tz="UTC")) & np.isfinite(dev)
    below = live & (dev <= -BAND)     # tylko long
    out = np.zeros(len(dev))
    last = -10**9                     # tylko z przeszłości: najwyżej jedno wejście na GAP_DAYS dni
    for t in range(len(dev)):
        if t - last < GAP_DAYS:
            continue
        if below[t]:
            out[t], last = 1.0, t
    return out

```

## Pytania do recenzenta

1. Czy OOS i walk-forward potwierdzają IS, czy najlepszy wariant to efekt przeszukania?

2. Czy sąsiednie warianty (podobne TP/SL) dają podobny wynik — płaskowyż czy pojedynczy pik?

3. Czy wynik nie opiera się na jednej parze lub jednym roku?

4. Co w kodzie wejścia może być dopasowane do historii?

## Eksploracja Maca (D-072)

Mac sprawdził 12 odmian (12 rodzajów). Żadna odmiana nie była stabilnie dodatnia w obu połowach IS — nic do otwarcia na OOS.

Rodzaje odmian: adx_silny, adx_slaby, cofniecie20, odwrocony, oryginal, przeciw200, trend200, trend50, tylko_short, wybicie20, zmiennosc_niska, zmiennosc_wysoka. Prób (wariantów) łącznie: 12. Wybór tylko po IS: ocena = min(Sharpe na transakcję w 1. i 2. połowie IS). OOS otwarty raz, tylko dla kandydatów.

