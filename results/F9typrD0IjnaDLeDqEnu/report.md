# Raport strategii: daily

Run `20261130-174507` · silnik 0.15.0 · kod `08540cab0e9d3d0b` · dane `7d10ec1bc1089273`

## Werdykt: 🔴 CZERWONY — brak przewagi

| test | wynik | wartość |
|---|---|---|
| expectancy netto OOS > 0 | ✘ | -9.32 |
| percentyl benchmarku ≥ 95 | ✘ | 24.80 |
| PBO < 0,3 | ✘ | 0.85 |
| DSR ≥ 0,95 | ✘ | 0.00 |
| dodatni przy spreadzie ×1,5 | ✘ | -2.49 |

## Hipoteza

Wersja 2 strategii „12:00 mały TP”. Raport v1 pokazał, że wynik zależał tylko od kierunku trendu (2025 long zarabiał,
2026 short). Dlatego kierunek bierzemy z trendu dziennego: SMA(n) z zamknięć dziennych rośnie (dziś > 5 dni temu) → tylko long,
maleje → tylko short. Wejścia codziennie o 8:00, 12:00 i 16:00 czasu polskiego na EUR/USD (3× więcej transakcji), mały TP
w pipsach, bez stopu cenowego, zamknięcie po cenie rynkowej po 1 / 2 / 4 tygodniach. Mały cel w kierunku trendu powinien
osiągać się częściej, a pozycje zamykane po czasie tracić mniej niż w v1.

## Dane i model wykonania

- Pary: AUDUSD, EURGBP, EURJPY, EURUSD, GBPUSD, USDCAD, USDCHF, USDJPY; świece H1 od 2024-10-28 do 2026-11-30; źródło: yahoo; tło D1 (świece dzienne, cała historia Yahoo) w signals() — D-058.

- In-sample do 2026-05-23, out-of-sample (ostatnie 25%) od tej daty. Ranking i wybór wariantu tylko po IS. OOS tego okresu widziało już 7 wersji kodu strategii i 20 kandydatów eksploracji; ta strategia: 1 wersji. To dużo — OOS traci czystość; prawdziwym testem jest forward od zamrożenia (W4).

- Wejście na open świecy po sygnale, tylko w oknie handlu 07:00–17:00 czasu polskiego (B11 — najniższe spready); wyjście na dowolnej świecy, także po nocy i weekendzie (D-032). TP i SL w tej samej świecy: przyjęty SL (pesymistycznie — świece H1 nie mówią, co padło pierwsze; transakcja z flagą `ambiguous`, B5).

- Spread raz na transakcję (pips): EURUSD 0.9, USDJPY 1.4, GBPUSD 1.5, EURGBP 1.7, AUDUSD 1.7, USDCHF 1.9, USDCAD 2, EURJPY 2.1. Swapy pominięte (O5) — liczba nocy i stres „koszt nocy” w walidacji (D-054).

- Dokładanie (D-034): do 65 pozycji naraz w parze, tylko w jednym kierunku; każda pozycja ma własne TP i limit czasu, wyjście wskaźnikowe zamyka wszystkie naraz. Waga pozycji (|sygnał|) mnoży depozyt w symulacji kapitału; pipsy, R, ranking, DSR, PBO i benchmark losowy liczone są na pozycję, bez wag.

- Świece H1 Yahoo po warstwie czyszczenia (D8, D-039): AUDUSD: odrzucone 0, uzupełnione 102 (luki ≤ 3 h), 3 przerw w danych (99 h); EURGBP: odrzucone 0, uzupełnione 101 (luki ≤ 3 h), 3 przerw w danych (98 h); EURJPY: odrzucone 0, uzupełnione 101 (luki ≤ 3 h), 3 przerw w danych (98 h); EURUSD: odrzucone 0, uzupełnione 103 (luki ≤ 3 h), 3 przerw w danych (98 h); GBPUSD: odrzucone 0, uzupełnione 102 (luki ≤ 3 h), 3 przerw w danych (98 h); USDCAD: odrzucone 0, uzupełnione 105 (luki ≤ 3 h), 3 przerw w danych (99 h); USDCHF: odrzucone 0, uzupełnione 104 (luki ≤ 3 h), 4 przerw w danych (98 h); USDJPY: odrzucone 0, uzupełnione 105 (luki ≤ 3 h), 3 przerw w danych (99 h). Transakcja nachodząca na przerwę w danych albo na świecę uzupełnioną jest anulowana; weekendy, święta i godziny, których brakuje we wszystkich parach, nie są przerwą (B12).

- Kapitał 10,000 USD, dźwignia 30:1, depozyt na pozycję: 0.4%; suma depozytów ≤ 100% kapitału.

- Zasady portfela: bez limitu walut, hamulca i celu zmienności.

## Skala przeszukiwania

- **Przetestowane warianty: 36** (12 wejścia × 3 wyjść).

- Pominięte sygnały, średnio na wariant: 272 (limit otwartych pozycji w parze), 0.3 (brak danych do wyjścia); 24 wejść w rozgrzewce ATR, 0 sygnałów poza oknem 07:00–17:00 czasu polskiego (B11), anulowane transakcje, średnio na wariant: 31.2 (przerwa w dostępie do danych), 3.2 (sygnał, wejście lub wyjście na świecy uzupełnionej) — D-032.

## Top 10 wariantów (ranking po IS, min. 30 transakcji IS)

| # | wyjście | parametry | IS trans. | IS śr. R | IS śr. pips | IS win % | OOS trans. | OOS śr. R | OOS śr. pips |
|---|---|---|---|---|---|---|---|---|---|
| 1 | poziomy TP/SL ze strategii, max 240 | sma=200, tp=30 | 1 107 | -0.04 | -0.04 | 83.8 | 303 | -1.78 | -9.32 |
| 2 | poziomy TP/SL ze strategii, max 120 | sma=50, tp=20 | 1 153 | -0.09 | -0.40 | 83.2 | 338 | -1.80 | -12.73 |
| 3 | poziomy TP/SL ze strategii, max 240 | sma=200, tp=10 | 1 122 | -0.10 | -1.08 | 92.3 | 319 | -0.49 | -2.96 |
| 4 | poziomy TP/SL ze strategii, max 120 | sma=50, tp=10 | 1 159 | -0.13 | -0.91 | 89.1 | 345 | -1.21 | -8.81 |
| 5 | poziomy TP/SL ze strategii, max 240 | sma=200, tp=20 | 1 111 | -0.14 | -1.37 | 88.2 | 312 | -0.79 | -3.62 |
| 6 | poziomy TP/SL ze strategii, max 120 | sma=200, tp=10 | 1 141 | -0.16 | -1.67 | 89.0 | 362 | -0.37 | -1.66 |
| 7 | poziomy TP/SL ze strategii, max 240 | sma=20, tp=10 | 994 | -0.18 | -1.05 | 91.9 | 322 | -0.15 | 0.09 |
| 8 | poziomy TP/SL ze strategii, max 240 | sma=50, tp=20 | 1 082 | -0.18 | -1.42 | 88.3 | 295 | -2.97 | -22.07 |
| 9 | poziomy TP/SL ze strategii, max 240 | sma=50, tp=10 | 1 086 | -0.18 | -1.61 | 92.3 | 303 | -1.69 | -12.94 |
| 10 | poziomy TP/SL ze strategii, max 120 | sma=200, tp=20 | 1 134 | -0.20 | -2.17 | 82.4 | 356 | -0.41 | -0.59 |

## Najlepszy wariant IS: poziomy TP/SL ze strategii, max 240 (sma=200, tp=30)

### Według pary

| para | transakcje | śr. pips | suma pips | win % |
|---|---|---|---|---|
| EURUSD | 1410 | -2.0 | -2 872.7 | 82.0 |

### Według roku

| rok | transakcje | śr. pips | suma pips | win % |
|---|---|---|---|---|
| 2024 | 106 | 12.8 | 1 359.1 | 93.4 |
| 2025 | 722 | 4.4 | 3 197.1 | 86.1 |
| 2026 | 582 | -12.8 | -7 428.9 | 74.7 |

### IS i OOS

| próba | transakcje | śr. pips | suma pips | win % |
|---|---|---|---|---|
| IS | 1107 | -0.0 | -47.3 | 83.8 |
| OOS | 303 | -9.3 | -2 825.4 | 75.2 |

### Kapitał

| depozyt | kapitał końcowy | zwrot % | CAGR % | max obsunięcie % | obsunięcie z otwartymi (MAE) % | Sharpe | pominięte (depozyt) | pominięte (limit walut) | pominięte (hamulec) |
|---|---|---|---|---|---|---|---|---|---|
| 0.4% | 9 667 | -3.3 | -1.6 | -11.1 | -11.4 | -0.37 | 0 | 0 | 0 |

### Czas trwania transakcji i pozycje otwarte (D-062)

Dni = dni kalendarzowe od wejścia (open świecy) do wyjścia. Pozycja **OTWARTA** nie zamknęła się do końca danych (2026-11-30): jej „wyjście” to wycena po ostatnim close, a dni liczą się do tej daty. Zamknięte: **1410**, otwarte: **0** (razem 1410).

| grupa | transakcje | min | mediana | średnia | p90 | max | śr. pips netto | suma pips netto |
|---|---|---|---|---|---|---|---|---|
| zamknięte | 1410 | 0 | 2 | 5 | 14 | 17 | -2.0 | -2 873 |
| OTWARTE na koniec danych | 0 | — | — | — | — | — | — | — |
| wszystkie | 1410 | 0 | 2 | 5 | 14 | 17 | -2.0 | -2 873 |

| para | kier. | wejście | wyjście / stan na | dni | dni handlu | status | powód | pips netto |
|---|---|---|---|---|---|---|---|---|
| EURUSD | short | 2024-10-29 | 2024-11-06 | 8 | 130 | zamknięta | TP | 27.9 |
| EURUSD | short | 2024-10-30 | 2024-11-06 | 7 | 114 | zamknięta | TP | 29.1 |
| EURUSD | short | 2024-10-30 | 2024-11-06 | 7 | 110 | zamknięta | TP | 31.4 |
| EURUSD | short | 2024-10-30 | 2024-11-06 | 6 | 106 | zamknięta | TP | 27.9 |
| EURUSD | long | 2024-11-07 | 2024-11-21 | 14 | 240 | zamknięta | czas | -322.9 |
| EURUSD | long | 2024-11-08 | 2024-11-22 | 14 | 240 | zamknięta | czas | -347.5 |
| EURUSD | long | 2024-11-08 | 2024-11-22 | 14 | 240 | zamknięta | czas | -375.7 |
| EURUSD | long | 2024-11-08 | 2024-11-22 | 14 | 240 | zamknięta | czas | -333.6 |
| EURUSD | short | 2024-11-26 | 2024-12-10 | 14 | 240 | zamknięta | czas | -53.9 |
| EURUSD | short | 2024-11-27 | 2024-12-11 | 14 | 240 | zamknięta | czas | -14.1 |
| EURUSD | short | 2024-12-02 | 2024-12-16 | 14 | 240 | zamknięta | czas | -45.0 |
| EURUSD | short | 2024-12-03 | 2024-12-13 | 10 | 188 | zamknięta | TP | 29.1 |
| EURUSD | short | 2024-12-04 | 2024-12-12 | 8 | 147 | zamknięta | TP | 29.1 |
| EURUSD | short | 2024-12-04 | 2024-12-12 | 8 | 143 | zamknięta | TP | 47.9 |
| EURUSD | short | 2024-12-05 | 2024-12-11 | 6 | 95 | zamknięta | TP | 31.3 |
| EURUSD | short | 2024-12-20 | 2024-12-31 | 12 | 150 | zamknięta | TP | 28.0 |
| EURUSD | short | 2024-12-20 | 2024-12-31 | 11 | 144 | zamknięta | TP | 29.1 |
| EURUSD | short | 2024-12-20 | 2024-12-31 | 11 | 140 | zamknięta | TP | 25.9 |
| EURUSD | short | 2024-12-23 | 2024-12-31 | 8 | 122 | zamknięta | TP | 31.3 |
| EURUSD | short | 2024-12-23 | 2024-12-31 | 8 | 118 | zamknięta | TP | 29.1 |
| EURUSD | short | 2024-12-24 | 2024-12-31 | 7 | 102 | zamknięta | TP | 30.2 |
| EURUSD | short | 2024-12-24 | 2024-12-31 | 7 | 98 | zamknięta | TP | 29.1 |
| EURUSD | short | 2024-12-24 | 2024-12-31 | 7 | 94 | zamknięta | TP | 31.3 |
| EURUSD | short | 2025-01-03 | 2025-01-10 | 7 | 125 | zamknięta | TP | 28.0 |
| EURUSD | short | 2025-01-03 | 2025-01-10 | 7 | 121 | zamknięta | TP | 29.1 |
| EURUSD | short | 2025-01-03 | 2025-01-10 | 7 | 117 | zamknięta | TP | 19.6 |
| EURUSD | short | 2025-01-13 | 2025-01-27 | 14 | 240 | zamknięta | czas | -310.8 |
| EURUSD | short | 2025-01-13 | 2025-01-27 | 14 | 240 | zamknięta | czas | -279.3 |
| EURUSD | short | 2025-01-14 | 2025-01-28 | 14 | 240 | zamknięta | czas | -167.8 |
| EURUSD | short | 2025-01-14 | 2025-01-28 | 14 | 240 | zamknięta | czas | -174.3 |
| EURUSD | short | 2025-01-14 | 2025-01-28 | 14 | 240 | zamknięta | czas | -156.3 |
| EURUSD | short | 2025-01-16 | 2025-01-30 | 14 | 240 | zamknięta | czas | -115.4 |
| EURUSD | short | 2025-01-16 | 2025-01-30 | 14 | 240 | zamknięta | czas | -144.7 |
| EURUSD | short | 2025-01-16 | 2025-01-30 | 14 | 240 | zamknięta | czas | -147.8 |
| EURUSD | short | 2025-01-17 | 2025-01-31 | 14 | 240 | zamknięta | czas | -88.5 |
| EURUSD | short | 2025-01-17 | 2025-01-31 | 14 | 240 | zamknięta | czas | -73.5 |
| EURUSD | short | 2025-01-20 | 2025-02-03 | 14 | 231 | zamknięta | TP | 28.0 |
| EURUSD | short | 2025-01-20 | 2025-02-03 | 14 | 227 | zamknięta | TP | 29.1 |
| EURUSD | short | 2025-01-21 | 2025-02-03 | 13 | 207 | zamknięta | TP | 26.9 |
| EURUSD | short | 2025-01-21 | 2025-02-03 | 13 | 203 | zamknięta | TP | 30.2 |
| EURUSD | short | 2025-01-21 | 2025-01-31 | 10 | 197 | zamknięta | TP | 30.2 |
| EURUSD | short | 2025-01-22 | 2025-01-31 | 9 | 169 | zamknięta | TP | 29.1 |
| EURUSD | short | 2025-01-23 | 2025-01-31 | 8 | 145 | zamknięta | TP | 28.0 |
| EURUSD | short | 2025-01-23 | 2025-01-31 | 8 | 140 | zamknięta | TP | 28.0 |
| EURUSD | short | 2025-01-23 | 2025-01-31 | 8 | 137 | zamknięta | TP | 29.1 |
| EURUSD | short | 2025-02-03 | 2025-02-17 | 14 | 240 | zamknięta | czas | -231.7 |
| EURUSD | short | 2025-02-03 | 2025-02-17 | 14 | 240 | zamknięta | czas | -238.4 |
| EURUSD | short | 2025-02-04 | 2025-02-18 | 14 | 240 | zamknięta | czas | -161.6 |
| EURUSD | short | 2025-02-10 | 2025-02-24 | 14 | 240 | zamknięta | czas | -155.5 |
| EURUSD | short | 2025-02-10 | 2025-02-24 | 14 | 240 | zamknięta | czas | -160.8 |
| EURUSD | short | 2025-02-11 | 2025-02-25 | 14 | 240 | zamknięta | czas | -168.3 |
| EURUSD | short | 2025-02-11 | 2025-02-25 | 14 | 240 | zamknięta | czas | -185.1 |
| EURUSD | short | 2025-02-11 | 2025-02-25 | 14 | 240 | zamknięta | czas | -169.2 |
| EURUSD | short | 2025-02-12 | 2025-02-26 | 14 | 240 | zamknięta | czas | -144.3 |
| EURUSD | short | 2025-02-13 | 2025-02-27 | 14 | 240 | zamknięta | czas | -7.4 |
| EURUSD | short | 2025-02-19 | 2025-02-27 | 8 | 154 | zamknięta | TP | 26.9 |
| EURUSD | short | 2025-02-20 | 2025-02-27 | 8 | 134 | zamknięta | TP | 29.1 |
| EURUSD | short | 2025-02-20 | 2025-02-27 | 7 | 123 | zamknięta | TP | 29.1 |
| EURUSD | short | 2025-02-20 | 2025-02-27 | 7 | 118 | zamknięta | TP | 26.9 |
| EURUSD | short | 2025-02-21 | 2025-02-27 | 6 | 97 | zamknięta | TP | 28.0 |
| EURUSD | short | 2025-02-28 | 2025-03-14 | 14 | 240 | zamknięta | czas | -510.5 |
| EURUSD | short | 2025-03-03 | 2025-03-17 | 14 | 240 | zamknięta | czas | -498.1 |
| EURUSD | short | 2025-03-03 | 2025-03-17 | 14 | 240 | zamknięta | czas | -481.3 |
| EURUSD | short | 2025-03-03 | 2025-03-17 | 14 | 240 | zamknięta | czas | -430.9 |
| EURUSD | short | 2025-03-04 | 2025-03-18 | 14 | 240 | zamknięta | czas | -429.3 |
| EURUSD | short | 2025-03-04 | 2025-03-18 | 14 | 240 | zamknięta | czas | -418.0 |
| EURUSD | short | 2025-03-04 | 2025-03-18 | 14 | 240 | zamknięta | czas | -430.5 |
| EURUSD | short | 2025-03-05 | 2025-03-19 | 14 | 240 | zamknięta | czas | -273.7 |
| EURUSD | short | 2025-03-05 | 2025-03-19 | 14 | 240 | zamknięta | czas | -181.3 |
| EURUSD | short | 2025-03-05 | 2025-03-19 | 14 | 240 | zamknięta | czas | -144.0 |
| EURUSD | short | 2025-03-06 | 2025-03-20 | 14 | 240 | zamknięta | czas | -54.8 |
| EURUSD | short | 2025-03-07 | 2025-03-21 | 14 | 240 | zamknięta | czas | -27.9 |
| EURUSD | short | 2025-03-10 | 2025-03-21 | 11 | 214 | zamknięta | TP | 31.5 |
| EURUSD | long | 2025-03-24 | 2025-04-02 | 9 | 175 | zamknięta | TP | 30.3 |
| EURUSD | long | 2025-03-24 | 2025-04-02 | 9 | 176 | zamknięta | TP | 27.9 |
| EURUSD | long | 2025-04-04 | 2025-04-10 | 6 | 101 | zamknięta | TP | 27.9 |
| EURUSD | long | 2025-04-14 | 2025-04-21 | 7 | 108 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-04-21 | 2025-05-05 | 14 | 240 | zamknięta | czas | -184.6 |
| EURUSD | long | 2025-04-21 | 2025-05-05 | 14 | 240 | zamknięta | czas | -218.5 |
| EURUSD | long | 2025-04-22 | 2025-05-06 | 14 | 240 | zamknięta | czas | -218.1 |
| EURUSD | long | 2025-04-22 | 2025-05-06 | 14 | 240 | zamknięta | czas | -150.9 |
| EURUSD | long | 2025-04-22 | 2025-05-06 | 14 | 240 | zamknięta | czas | -124.7 |
| EURUSD | long | 2025-04-23 | 2025-05-07 | 14 | 240 | zamknięta | czas | -56.7 |
| EURUSD | long | 2025-04-29 | 2025-05-13 | 14 | 240 | zamknięta | czas | -234.4 |
| EURUSD | long | 2025-04-30 | 2025-05-14 | 14 | 240 | zamknięta | czas | -129.0 |
| EURUSD | long | 2025-04-30 | 2025-05-14 | 14 | 240 | zamknięta | czas | -142.5 |
| EURUSD | long | 2025-04-30 | 2025-05-14 | 14 | 240 | zamknięta | czas | -180.3 |
| EURUSD | long | 2025-05-02 | 2025-05-16 | 14 | 240 | zamknięta | czas | -148.4 |
| EURUSD | long | 2025-05-02 | 2025-05-16 | 14 | 240 | zamknięta | czas | -231.8 |
| EURUSD | long | 2025-05-05 | 2025-05-19 | 14 | 240 | zamknięta | czas | -109.2 |
| EURUSD | long | 2025-05-06 | 2025-05-20 | 14 | 240 | zamknięta | czas | -81.6 |
| EURUSD | long | 2025-05-07 | 2025-05-21 | 14 | 240 | zamknięta | czas | -34.4 |
| EURUSD | long | 2025-05-07 | 2025-05-21 | 14 | 240 | zamknięta | czas | -18.9 |
| EURUSD | long | 2025-05-07 | 2025-05-21 | 14 | 240 | zamknięta | czas | -19.0 |
| EURUSD | long | 2025-05-08 | 2025-05-21 | 13 | 210 | zamknięta | TP | 31.7 |
| EURUSD | long | 2025-05-08 | 2025-05-21 | 13 | 202 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-05-26 | 2025-06-02 | 7 | 127 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-05-26 | 2025-06-02 | 7 | 116 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-05-26 | 2025-06-02 | 7 | 112 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-05-27 | 2025-06-02 | 6 | 96 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-06-05 | 2025-06-12 | 6 | 105 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-06-12 | 2025-06-24 | 12 | 181 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-06-16 | 2025-06-24 | 8 | 139 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-06-16 | 2025-06-24 | 8 | 143 | zamknięta | TP | 31.8 |
| EURUSD | long | 2025-06-17 | 2025-06-23 | 7 | 111 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-06-17 | 2025-06-23 | 6 | 106 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-06-17 | 2025-06-23 | 6 | 103 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-07-01 | 2025-07-15 | 14 | 240 | zamknięta | czas | -175.7 |
| EURUSD | long | 2025-07-01 | 2025-07-15 | 14 | 240 | zamknięta | czas | -192.4 |
| EURUSD | long | 2025-07-02 | 2025-07-16 | 14 | 240 | zamknięta | czas | -174.9 |
| EURUSD | long | 2025-07-03 | 2025-07-17 | 14 | 240 | zamknięta | czas | -206.1 |
| EURUSD | long | 2025-07-03 | 2025-07-17 | 14 | 240 | zamknięta | czas | -206.0 |
| EURUSD | long | 2025-07-03 | 2025-07-17 | 14 | 240 | zamknięta | czas | -201.7 |
| EURUSD | long | 2025-07-04 | 2025-07-18 | 14 | 240 | zamknięta | czas | -149.0 |
| EURUSD | long | 2025-07-04 | 2025-07-18 | 14 | 240 | zamknięta | czas | -112.3 |
| EURUSD | long | 2025-07-04 | 2025-07-18 | 14 | 240 | zamknięta | czas | -153.0 |
| EURUSD | long | 2025-07-07 | 2025-07-21 | 14 | 240 | zamknięta | czas | -129.8 |
| EURUSD | long | 2025-07-07 | 2025-07-21 | 14 | 240 | zamknięta | czas | -36.6 |
| EURUSD | long | 2025-07-08 | 2025-07-22 | 14 | 240 | zamknięta | czas | -38.0 |
| EURUSD | long | 2025-07-08 | 2025-07-22 | 14 | 240 | zamknięta | czas | -53.1 |
| EURUSD | long | 2025-07-10 | 2025-07-23 | 14 | 226 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-07-10 | 2025-07-23 | 13 | 221 | zamknięta | TP | 27.7 |
| EURUSD | long | 2025-07-10 | 2025-07-22 | 12 | 190 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-07-11 | 2025-07-22 | 11 | 170 | zamknięta | TP | 26.4 |
| EURUSD | long | 2025-07-11 | 2025-07-22 | 11 | 166 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-07-14 | 2025-07-22 | 8 | 148 | zamknięta | TP | 27.7 |
| EURUSD | long | 2025-07-24 | 2025-08-07 | 14 | 240 | zamknięta | czas | -99.9 |
| EURUSD | long | 2025-07-24 | 2025-08-07 | 14 | 240 | zamknięta | czas | -140.7 |
| EURUSD | long | 2025-07-25 | 2025-08-08 | 14 | 240 | zamknięta | czas | -109.0 |
| EURUSD | long | 2025-07-28 | 2025-08-11 | 14 | 240 | zamknięta | czas | -100.7 |
| EURUSD | long | 2025-07-28 | 2025-08-07 | 10 | 189 | zamknięta | TP | 27.7 |
| EURUSD | long | 2025-07-28 | 2025-08-06 | 9 | 171 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-07-29 | 2025-08-06 | 8 | 147 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-07-29 | 2025-08-06 | 8 | 143 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-08-07 | 2025-08-13 | 6 | 96 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-08-13 | 2025-08-27 | 14 | 240 | zamknięta | czas | -130.2 |
| EURUSD | long | 2025-08-13 | 2025-08-22 | 9 | 170 | zamknięta | TP | 27.7 |
| EURUSD | long | 2025-08-14 | 2025-08-22 | 8 | 152 | zamknięta | TP | 26.4 |
| EURUSD | long | 2025-08-15 | 2025-08-22 | 7 | 123 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-08-15 | 2025-08-22 | 7 | 122 | zamknięta | TP | 26.4 |
| EURUSD | long | 2025-08-25 | 2025-09-01 | 7 | 119 | zamknięta | TP | 23.6 |
| EURUSD | long | 2025-08-25 | 2025-09-01 | 7 | 115 | zamknięta | TP | 26.4 |
| EURUSD | long | 2025-08-25 | 2025-09-01 | 7 | 111 | zamknięta | TP | 30.5 |
| EURUSD | long | 2025-09-08 | 2025-09-16 | 8 | 132 | zamknięta | TP | 26.3 |
| EURUSD | long | 2025-09-09 | 2025-09-16 | 7 | 122 | zamknięta | TP | 30.5 |
| EURUSD | long | 2025-09-09 | 2025-09-16 | 7 | 116 | zamknięta | TP | 30.5 |
| EURUSD | long | 2025-09-18 | 2025-10-02 | 14 | 240 | zamknięta | czas | -101.0 |
| EURUSD | long | 2025-09-23 | 2025-10-07 | 14 | 240 | zamknięta | czas | -131.7 |
| EURUSD | long | 2025-09-23 | 2025-10-07 | 14 | 240 | zamknięta | czas | -137.3 |
| EURUSD | long | 2025-09-23 | 2025-10-07 | 14 | 240 | zamknięta | czas | -131.9 |
| EURUSD | long | 2025-09-24 | 2025-10-08 | 14 | 240 | zamknięta | czas | -187.4 |
| EURUSD | long | 2025-09-24 | 2025-10-08 | 14 | 240 | zamknięta | czas | -135.2 |
| EURUSD | long | 2025-09-24 | 2025-10-01 | 7 | 112 | zamknięta | TP | 34.6 |
| EURUSD | long | 2025-10-01 | 2025-10-15 | 14 | 240 | zamknięta | czas | -121.3 |
| EURUSD | long | 2025-10-01 | 2025-10-15 | 14 | 240 | zamknięta | czas | -129.5 |
| EURUSD | long | 2025-10-02 | 2025-10-16 | 14 | 240 | zamknięta | czas | -81.7 |
| EURUSD | long | 2025-10-02 | 2025-10-16 | 14 | 240 | zamknięta | czas | -95.5 |
| EURUSD | long | 2025-10-03 | 2025-10-17 | 14 | 240 | zamknięta | czas | -69.4 |
| EURUSD | long | 2025-10-03 | 2025-10-17 | 14 | 240 | zamknięta | czas | -76.3 |
| EURUSD | long | 2025-10-06 | 2025-10-20 | 14 | 240 | zamknięta | czas | -57.0 |
| EURUSD | long | 2025-10-06 | 2025-10-20 | 14 | 240 | zamknięta | czas | -56.8 |
| EURUSD | long | 2025-10-07 | 2025-10-17 | 10 | 190 | zamknięta | TP | 31.8 |
| EURUSD | long | 2025-10-07 | 2025-10-16 | 9 | 176 | zamknięta | TP | 26.4 |
| EURUSD | long | 2025-10-07 | 2025-10-16 | 9 | 170 | zamknięta | TP | 31.8 |
| EURUSD | long | 2025-10-08 | 2025-10-16 | 8 | 129 | zamknięta | TP | 34.5 |
| EURUSD | long | 2025-10-09 | 2025-10-16 | 7 | 114 | zamknięta | TP | 30.5 |
| EURUSD | long | 2025-10-09 | 2025-10-15 | 6 | 106 | zamknięta | TP | 27.7 |
| EURUSD | long | 2025-10-17 | 2025-10-31 | 14 | 240 | zamknięta | czas | -152.9 |
| EURUSD | long | 2025-10-17 | 2025-10-31 | 14 | 240 | zamknięta | czas | -167.0 |
| EURUSD | long | 2025-10-17 | 2025-10-31 | 14 | 240 | zamknięta | czas | -147.6 |
| EURUSD | long | 2025-10-20 | 2025-11-03 | 14 | 240 | zamknięta | czas | -155.6 |
| EURUSD | long | 2025-10-20 | 2025-11-03 | 14 | 240 | zamknięta | czas | -138.1 |
| EURUSD | long | 2025-10-20 | 2025-11-03 | 14 | 240 | zamknięta | czas | -131.1 |
| EURUSD | long | 2025-10-21 | 2025-10-28 | 7 | 112 | zamknięta | TP | 30.5 |
| EURUSD | long | 2025-10-21 | 2025-10-27 | 6 | 102 | zamknięta | TP | 27.7 |
| EURUSD | long | 2025-10-27 | 2025-11-10 | 14 | 240 | zamknięta | czas | -95.0 |
| EURUSD | long | 2025-10-27 | 2025-11-10 | 14 | 240 | zamknięta | czas | -79.0 |
| EURUSD | long | 2025-10-28 | 2025-11-11 | 14 | 240 | zamknięta | czas | -81.9 |
| EURUSD | long | 2025-10-28 | 2025-11-11 | 14 | 240 | zamknięta | czas | -69.9 |
| EURUSD | long | 2025-10-28 | 2025-11-11 | 14 | 240 | zamknięta | czas | -80.7 |
| EURUSD | long | 2025-10-29 | 2025-11-12 | 14 | 240 | zamknięta | czas | -53.6 |
| EURUSD | long | 2025-10-29 | 2025-11-12 | 14 | 240 | zamknięta | czas | -65.7 |
| EURUSD | long | 2025-10-30 | 2025-11-13 | 14 | 240 | zamknięta | czas | -15.7 |
| EURUSD | long | 2025-10-30 | 2025-11-13 | 14 | 240 | zamknięta | TP | 31.8 |
| EURUSD | long | 2025-10-30 | 2025-11-11 | 12 | 186 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-10-31 | 2025-11-11 | 11 | 170 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-10-31 | 2025-11-11 | 11 | 166 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-10-31 | 2025-11-07 | 7 | 115 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-11-13 | 2025-11-27 | 14 | 240 | zamknięta | czas | -33.3 |
| EURUSD | long | 2025-11-14 | 2025-11-28 | 14 | 240 | zamknięta | czas | -72.3 |
| EURUSD | long | 2025-11-14 | 2025-11-28 | 14 | 240 | zamknięta | czas | -21.1 |
| EURUSD | long | 2025-11-17 | 2025-12-01 | 14 | 240 | zamknięta | czas | 16.7 |
| EURUSD | long | 2025-11-17 | 2025-12-01 | 14 | 236 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-11-17 | 2025-12-01 | 14 | 230 | zamknięta | TP | 31.8 |
| EURUSD | long | 2025-11-18 | 2025-12-01 | 13 | 216 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-11-18 | 2025-11-27 | 9 | 158 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-11-18 | 2025-12-01 | 13 | 209 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-11-19 | 2025-12-01 | 12 | 190 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-11-19 | 2025-11-26 | 7 | 124 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-11-19 | 2025-11-26 | 6 | 106 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-12-03 | 2025-12-10 | 7 | 128 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-12-03 | 2025-12-10 | 7 | 124 | zamknięta | TP | 33.2 |
| EURUSD | long | 2025-12-04 | 2025-12-10 | 7 | 108 | zamknięta | TP | 27.7 |
| EURUSD | long | 2025-12-04 | 2025-12-10 | 6 | 104 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-12-04 | 2025-12-10 | 6 | 102 | zamknięta | TP | 30.5 |
| EURUSD | long | 2025-12-16 | 2025-12-31 | 15 | 240 | zamknięta | czas | -63.3 |
| EURUSD | long | 2025-12-23 | 2026-01-08 | 16 | 240 | zamknięta | czas | -144.0 |
| EURUSD | long | 2025-12-24 | 2026-01-09 | 16 | 240 | zamknięta | czas | -160.3 |
| EURUSD | long | 2025-12-24 | 2026-01-09 | 16 | 240 | zamknięta | czas | -162.9 |
| EURUSD | long | 2025-12-24 | 2026-01-09 | 16 | 240 | zamknięta | czas | -144.9 |
| EURUSD | long | 2025-12-26 | 2026-01-12 | 17 | 240 | zamknięta | czas | -83.6 |
| EURUSD | long | 2025-12-26 | 2026-01-12 | 17 | 240 | zamknięta | czas | -104.0 |
| EURUSD | long | 2025-12-26 | 2026-01-12 | 17 | 240 | zamknięta | czas | -117.8 |
| EURUSD | long | 2025-12-29 | 2026-01-13 | 15 | 240 | zamknięta | czas | -104.0 |
| EURUSD | long | 2025-12-29 | 2026-01-13 | 15 | 240 | zamknięta | czas | -116.1 |
| EURUSD | long | 2025-12-29 | 2026-01-13 | 15 | 240 | zamknięta | czas | -135.5 |
| EURUSD | long | 2025-12-30 | 2026-01-14 | 15 | 240 | zamknięta | czas | -131.3 |
| EURUSD | long | 2025-12-30 | 2026-01-14 | 15 | 240 | zamknięta | czas | -114.9 |
| EURUSD | long | 2025-12-30 | 2026-01-14 | 15 | 240 | zamknięta | czas | -126.9 |
| EURUSD | long | 2025-12-31 | 2026-01-15 | 15 | 240 | zamknięta | czas | -106.1 |
| EURUSD | long | 2025-12-31 | 2026-01-15 | 15 | 240 | zamknięta | czas | -138.5 |
| EURUSD | long | 2026-01-02 | 2026-01-16 | 14 | 240 | zamknięta | czas | -129.2 |
| EURUSD | long | 2026-01-02 | 2026-01-16 | 14 | 240 | zamknięta | czas | -135.7 |
| EURUSD | long | 2026-01-06 | 2026-01-20 | 14 | 240 | zamknięta | czas | -7.8 |
| EURUSD | long | 2026-01-06 | 2026-01-20 | 14 | 238 | zamknięta | TP | 31.8 |
| EURUSD | long | 2026-01-06 | 2026-01-20 | 14 | 234 | zamknięta | TP | 31.8 |
| EURUSD | long | 2026-01-07 | 2026-01-20 | 13 | 215 | zamknięta | TP | 30.5 |
| EURUSD | long | 2026-01-07 | 2026-01-20 | 13 | 210 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-01-07 | 2026-01-20 | 13 | 207 | zamknięta | TP | 38.7 |
| EURUSD | long | 2026-01-08 | 2026-01-20 | 12 | 190 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-01-08 | 2026-01-20 | 12 | 186 | zamknięta | TP | 30.5 |
| EURUSD | long | 2026-01-12 | 2026-01-20 | 8 | 144 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-01-12 | 2026-01-20 | 8 | 140 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-01-12 | 2026-01-20 | 8 | 136 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-01-13 | 2026-01-20 | 7 | 119 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-01-13 | 2026-01-20 | 7 | 116 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-01-13 | 2026-01-20 | 7 | 111 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-02-09 | 2026-02-23 | 14 | 240 | zamknięta | czas | -121.9 |
| EURUSD | long | 2026-02-10 | 2026-02-24 | 14 | 240 | zamknięta | czas | -120.2 |
| EURUSD | long | 2026-02-10 | 2026-02-24 | 14 | 240 | zamknięta | czas | -135.6 |
| EURUSD | long | 2026-02-10 | 2026-02-24 | 14 | 240 | zamknięta | czas | -137.1 |
| EURUSD | long | 2026-02-11 | 2026-02-25 | 14 | 240 | zamknięta | czas | -134.3 |
| EURUSD | long | 2026-02-11 | 2026-02-25 | 14 | 240 | zamknięta | czas | -133.1 |
| EURUSD | long | 2026-02-12 | 2026-02-26 | 14 | 240 | zamknięta | czas | -62.5 |
| EURUSD | long | 2026-02-12 | 2026-02-26 | 14 | 240 | zamknięta | czas | -66.9 |
| EURUSD | long | 2026-02-12 | 2026-02-26 | 14 | 240 | zamknięta | czas | -100.4 |
| EURUSD | long | 2026-02-13 | 2026-02-27 | 14 | 240 | zamknięta | czas | -56.9 |
| EURUSD | long | 2026-02-13 | 2026-02-27 | 14 | 240 | zamknięta | czas | -61.1 |
| EURUSD | long | 2026-02-13 | 2026-02-27 | 14 | 240 | zamknięta | czas | -43.0 |
| EURUSD | long | 2026-02-16 | 2026-03-02 | 14 | 240 | zamknięta | czas | -129.1 |
| EURUSD | long | 2026-02-16 | 2026-03-02 | 14 | 240 | zamknięta | czas | -151.2 |
| EURUSD | long | 2026-02-16 | 2026-03-02 | 14 | 240 | zamknięta | czas | -163.2 |
| EURUSD | long | 2026-02-17 | 2026-03-03 | 14 | 240 | zamknięta | czas | -252.2 |
| EURUSD | long | 2026-02-17 | 2026-03-03 | 14 | 240 | zamknięta | czas | -277.8 |
| EURUSD | long | 2026-02-18 | 2026-03-04 | 14 | 240 | zamknięta | czas | -213.3 |
| EURUSD | long | 2026-02-18 | 2026-03-04 | 14 | 240 | zamknięta | czas | -208.7 |
| EURUSD | long | 2026-02-18 | 2026-03-04 | 14 | 240 | zamknięta | czas | -193.3 |
| EURUSD | long | 2026-02-23 | 2026-03-09 | 14 | 240 | zamknięta | czas | -270.2 |
| EURUSD | long | 2026-02-23 | 2026-03-09 | 14 | 240 | zamknięta | czas | -229.3 |
| EURUSD | long | 2026-02-25 | 2026-03-11 | 14 | 240 | zamknięta | czas | -214.5 |
| EURUSD | long | 2026-02-26 | 2026-03-12 | 14 | 240 | zamknięta | czas | -259.3 |
| EURUSD | long | 2026-02-26 | 2026-03-12 | 14 | 240 | zamknięta | czas | -273.1 |
| EURUSD | long | 2026-02-26 | 2026-03-12 | 14 | 240 | zamknięta | czas | -292.3 |
| EURUSD | long | 2026-02-27 | 2026-03-13 | 14 | 240 | zamknięta | czas | -351.2 |
| EURUSD | long | 2026-02-27 | 2026-03-13 | 14 | 240 | zamknięta | czas | -320.7 |
| EURUSD | long | 2026-02-27 | 2026-03-13 | 14 | 240 | zamknięta | czas | -356.1 |
| EURUSD | long | 2026-03-02 | 2026-03-16 | 14 | 240 | zamknięta | czas | -283.2 |
| EURUSD | long | 2026-03-02 | 2026-03-16 | 14 | 240 | zamknięta | czas | -238.6 |
| EURUSD | long | 2026-03-02 | 2026-03-16 | 14 | 240 | zamknięta | czas | -221.8 |
| EURUSD | long | 2026-03-03 | 2026-03-17 | 14 | 240 | zamknięta | czas | -154.2 |
| EURUSD | long | 2026-03-04 | 2026-03-10 | 6 | 102 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-03-10 | 2026-03-24 | 14 | 240 | zamknięta | czas | -52.2 |
| EURUSD | long | 2026-03-10 | 2026-03-24 | 14 | 240 | zamknięta | czas | -68.4 |
| EURUSD | long | 2026-03-11 | 2026-03-25 | 14 | 240 | zamknięta | czas | -30.6 |
| EURUSD | long | 2026-03-11 | 2026-03-23 | 12 | 192 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-03-11 | 2026-03-19 | 8 | 147 | zamknięta | TP | 27.8 |
| EURUSD | long | 2026-03-12 | 2026-03-19 | 8 | 130 | zamknięta | TP | 30.4 |
| EURUSD | long | 2026-03-12 | 2026-03-19 | 7 | 127 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-03-23 | 2026-04-06 | 14 | 240 | zamknięta | czas | -77.4 |
| EURUSD | long | 2026-03-25 | 2026-04-01 | 7 | 126 | zamknięta | TP | 26.4 |
| EURUSD | long | 2026-03-25 | 2026-04-07 | 14 | 225 | zamknięta | TP | 27.8 |
| EURUSD | long | 2026-03-25 | 2026-04-01 | 7 | 116 | zamknięta | TP | 26.4 |
| EURUSD | long | 2026-04-01 | 2026-04-07 | 6 | 104 | zamknięta | TP | 33.1 |
| EURUSD | long | 2026-04-17 | 2026-05-01 | 14 | 240 | zamknięta | czas | -100.9 |
| EURUSD | long | 2026-04-22 | 2026-05-01 | 9 | 175 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-04-22 | 2026-05-01 | 9 | 171 | zamknięta | TP | 30.5 |
| EURUSD | long | 2026-04-22 | 2026-05-01 | 9 | 167 | zamknięta | TP | 26.3 |
| EURUSD | long | 2026-05-06 | 2026-05-20 | 14 | 240 | zamknięta | czas | -186.6 |
| EURUSD | long | 2026-05-07 | 2026-05-21 | 14 | 240 | zamknięta | czas | -175.7 |
| EURUSD | long | 2026-05-07 | 2026-05-21 | 14 | 240 | zamknięta | czas | -146.0 |
| EURUSD | long | 2026-05-08 | 2026-05-22 | 14 | 240 | zamknięta | czas | -166.3 |
| EURUSD | long | 2026-05-08 | 2026-05-22 | 14 | 240 | zamknięta | czas | -165.1 |
| EURUSD | long | 2026-05-11 | 2026-05-25 | 14 | 240 | zamknięta | czas | -118.8 |
| EURUSD | long | 2026-05-11 | 2026-05-25 | 14 | 240 | zamknięta | czas | -146.4 |
| EURUSD | long | 2026-05-12 | 2026-05-26 | 14 | 240 | zamknięta | czas | -128.3 |
| EURUSD | long | 2026-05-12 | 2026-05-26 | 14 | 240 | zamknięta | czas | -115.8 |
| EURUSD | long | 2026-05-12 | 2026-05-26 | 14 | 240 | zamknięta | czas | -107.3 |
| EURUSD | long | 2026-05-13 | 2026-05-27 | 14 | 240 | zamknięta | czas | -89.8 |
| EURUSD | long | 2026-05-13 | 2026-05-27 | 14 | 240 | zamknięta | czas | -63.6 |
| EURUSD | long | 2026-05-13 | 2026-05-27 | 14 | 240 | zamknięta | czas | -78.6 |
| EURUSD | long | 2026-05-14 | 2026-05-28 | 14 | 240 | zamknięta | czas | -96.2 |
| EURUSD | long | 2026-05-14 | 2026-05-28 | 14 | 240 | zamknięta | czas | -70.4 |
| EURUSD | long | 2026-05-14 | 2026-05-28 | 14 | 240 | zamknięta | czas | -30.9 |
| EURUSD | long | 2026-05-19 | 2026-05-29 | 10 | 200 | zamknięta | TP | 30.5 |
| EURUSD | long | 2026-05-19 | 2026-05-25 | 6 | 97 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-05-21 | 2026-05-27 | 6 | 102 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-05-21 | 2026-05-27 | 6 | 98 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-06-01 | 2026-06-15 | 14 | 240 | zamknięta | czas | -52.3 |
| EURUSD | long | 2026-06-01 | 2026-06-15 | 14 | 240 | zamknięta | czas | -36.1 |
| EURUSD | long | 2026-06-02 | 2026-06-16 | 14 | 240 | zamknięta | czas | -33.3 |
| EURUSD | long | 2026-06-02 | 2026-06-16 | 14 | 240 | zamknięta | czas | -42.8 |
| EURUSD | long | 2026-06-02 | 2026-06-16 | 14 | 240 | zamknięta | czas | -23.9 |
| EURUSD | long | 2026-06-03 | 2026-06-17 | 14 | 240 | zamknięta | czas | -18.4 |
| EURUSD | short | 2026-06-24 | 2026-07-08 | 14 | 240 | zamknięta | czas | -63.1 |
| EURUSD | short | 2026-06-24 | 2026-07-08 | 14 | 240 | zamknięta | czas | -76.1 |
| EURUSD | short | 2026-06-25 | 2026-07-09 | 14 | 240 | zamknięta | czas | -68.5 |
| EURUSD | short | 2026-06-25 | 2026-07-09 | 14 | 240 | zamknięta | czas | -77.6 |
| EURUSD | short | 2026-06-25 | 2026-07-09 | 14 | 240 | zamknięta | czas | -73.7 |
| EURUSD | short | 2026-06-26 | 2026-07-10 | 14 | 240 | zamknięta | czas | -50.3 |
| EURUSD | short | 2026-07-23 | 2026-08-06 | 14 | 240 | zamknięta | czas | -149.1 |
| EURUSD | short | 2026-07-24 | 2026-08-07 | 14 | 240 | zamknięta | czas | -150.5 |
| EURUSD | short | 2026-07-24 | 2026-08-07 | 14 | 240 | zamknięta | czas | -185.2 |
| EURUSD | short | 2026-07-27 | 2026-08-10 | 14 | 240 | zamknięta | czas | -172.9 |
| EURUSD | short | 2026-07-28 | 2026-08-11 | 14 | 240 | zamknięta | czas | -170.2 |
| EURUSD | short | 2026-07-28 | 2026-08-11 | 14 | 240 | zamknięta | czas | -188.5 |
| EURUSD | short | 2026-07-28 | 2026-08-11 | 14 | 240 | zamknięta | czas | -166.3 |
| EURUSD | short | 2026-07-29 | 2026-08-12 | 14 | 240 | zamknięta | czas | -137.7 |
| EURUSD | short | 2026-07-29 | 2026-08-12 | 14 | 240 | zamknięta | czas | -161.5 |
| EURUSD | short | 2026-07-29 | 2026-08-12 | 14 | 240 | zamknięta | czas | -129.6 |
| EURUSD | short | 2026-07-30 | 2026-08-13 | 14 | 240 | zamknięta | czas | -84.2 |
| EURUSD | short | 2026-07-30 | 2026-08-13 | 14 | 240 | zamknięta | czas | -71.0 |
| EURUSD | short | 2026-07-31 | 2026-08-14 | 14 | 240 | zamknięta | czas | -97.8 |
| EURUSD | short | 2026-08-03 | 2026-08-17 | 14 | 240 | zamknięta | czas | -74.4 |
| EURUSD | short | 2026-08-03 | 2026-08-17 | 14 | 240 | zamknięta | czas | -55.6 |
| EURUSD | short | 2026-08-04 | 2026-08-18 | 14 | 240 | zamknięta | czas | -72.9 |
| EURUSD | short | 2026-08-04 | 2026-08-18 | 14 | 240 | zamknięta | czas | -72.9 |
| EURUSD | short | 2026-08-04 | 2026-08-18 | 14 | 240 | zamknięta | czas | -54.3 |
| EURUSD | short | 2026-08-05 | 2026-08-19 | 14 | 240 | zamknięta | czas | -73.2 |
| EURUSD | short | 2026-08-05 | 2026-08-19 | 14 | 240 | zamknięta | czas | -118.0 |
| EURUSD | short | 2026-08-05 | 2026-08-13 | 8 | 135 | zamknięta | TP | 33.1 |
| EURUSD | short | 2026-08-06 | 2026-08-20 | 14 | 240 | zamknięta | czas | -138.4 |
| EURUSD | short | 2026-08-06 | 2026-08-13 | 7 | 111 | zamknięta | TP | 29.1 |
| EURUSD | short | 2026-08-07 | 2026-08-21 | 14 | 240 | zamknięta | czas | -177.6 |
| EURUSD | short | 2026-08-07 | 2026-08-21 | 14 | 240 | zamknięta | czas | -154.5 |
| EURUSD | short | 2026-08-11 | 2026-08-25 | 14 | 240 | zamknięta | czas | -128.9 |
| EURUSD | short | 2026-08-11 | 2026-08-25 | 14 | 240 | zamknięta | czas | -138.3 |
| EURUSD | short | 2026-08-12 | 2026-08-26 | 14 | 240 | zamknięta | czas | -132.9 |
| EURUSD | short | 2026-08-12 | 2026-08-26 | 14 | 240 | zamknięta | czas | -117.9 |
| EURUSD | short | 2026-08-13 | 2026-08-27 | 14 | 240 | zamknięta | czas | -117.7 |
| EURUSD | short | 2026-08-13 | 2026-08-27 | 14 | 240 | zamknięta | czas | -120.6 |
| EURUSD | short | 2026-08-13 | 2026-08-27 | 14 | 240 | zamknięta | czas | -113.8 |
| EURUSD | short | 2026-08-14 | 2026-08-28 | 14 | 240 | zamknięta | czas | -99.0 |
| EURUSD | short | 2026-08-14 | 2026-08-28 | 14 | 240 | zamknięta | czas | -93.8 |
| EURUSD | short | 2026-08-14 | 2026-08-28 | 14 | 240 | zamknięta | czas | 1.8 |
| EURUSD | short | 2026-08-17 | 2026-08-31 | 14 | 240 | zamknięta | czas | -6.3 |
| EURUSD | short | 2026-08-17 | 2026-08-31 | 14 | 240 | zamknięta | czas | -0.9 |
| EURUSD | short | 2026-08-17 | 2026-08-31 | 14 | 240 | zamknięta | czas | -23.8 |
| EURUSD | short | 2026-08-18 | 2026-09-01 | 14 | 240 | zamknięta | czas | -22.4 |
| EURUSD | short | 2026-08-18 | 2026-09-01 | 14 | 240 | zamknięta | czas | -15.7 |
| EURUSD | short | 2026-08-18 | 2026-09-01 | 14 | 240 | zamknięta | czas | -2.2 |
| EURUSD | short | 2026-08-19 | 2026-09-02 | 14 | 240 | zamknięta | czas | 15.2 |
| EURUSD | short | 2026-08-19 | 2026-09-02 | 14 | 230 | zamknięta | TP | 27.8 |
| EURUSD | short | 2026-08-19 | 2026-08-28 | 9 | 167 | zamknięta | TP | 29.1 |
| EURUSD | short | 2026-08-20 | 2026-08-26 | 6 | 103 | zamknięta | TP | 30.5 |
| EURUSD | long | 2026-09-03 | 2026-09-17 | 14 | 240 | zamknięta | czas | -147.7 |
| EURUSD | long | 2026-09-04 | 2026-09-18 | 14 | 240 | zamknięta | czas | -145.2 |
| EURUSD | long | 2026-09-07 | 2026-09-21 | 14 | 240 | zamknięta | czas | -163.7 |
| EURUSD | long | 2026-09-08 | 2026-09-22 | 14 | 240 | zamknięta | czas | -166.4 |
| EURUSD | long | 2026-09-09 | 2026-09-23 | 14 | 240 | zamknięta | czas | -228.0 |
| EURUSD | long | 2026-09-09 | 2026-09-23 | 14 | 240 | zamknięta | czas | -227.6 |
| EURUSD | long | 2026-09-09 | 2026-09-23 | 14 | 240 | zamknięta | czas | -255.8 |
| EURUSD | long | 2026-09-10 | 2026-09-24 | 14 | 240 | zamknięta | czas | -267.1 |
| EURUSD | long | 2026-09-10 | 2026-09-24 | 14 | 240 | zamknięta | czas | -261.7 |
| EURUSD | long | 2026-09-10 | 2026-09-24 | 14 | 240 | zamknięta | czas | -247.9 |
| EURUSD | long | 2026-09-11 | 2026-09-25 | 14 | 240 | zamknięta | czas | -219.2 |
| EURUSD | long | 2026-09-11 | 2026-09-25 | 14 | 240 | zamknięta | czas | -195.4 |
| EURUSD | long | 2026-09-11 | 2026-09-25 | 14 | 240 | zamknięta | czas | -220.5 |
| EURUSD | long | 2026-09-14 | 2026-09-28 | 14 | 240 | zamknięta | czas | -195.8 |
| EURUSD | long | 2026-09-14 | 2026-09-28 | 14 | 240 | zamknięta | czas | -179.4 |
| EURUSD | long | 2026-09-15 | 2026-09-29 | 14 | 240 | zamknięta | czas | -201.1 |
| EURUSD | long | 2026-09-15 | 2026-09-29 | 14 | 240 | zamknięta | czas | -199.9 |
| EURUSD | long | 2026-09-15 | 2026-09-29 | 14 | 240 | zamknięta | czas | -235.0 |
| EURUSD | long | 2026-09-16 | 2026-09-30 | 14 | 240 | zamknięta | czas | -192.5 |
| EURUSD | long | 2026-09-16 | 2026-09-30 | 14 | 240 | zamknięta | czas | -184.5 |
| EURUSD | long | 2026-09-16 | 2026-09-30 | 14 | 240 | zamknięta | czas | -198.4 |
| EURUSD | long | 2026-09-17 | 2026-10-01 | 14 | 240 | zamknięta | czas | -177.3 |
| EURUSD | long | 2026-09-17 | 2026-10-01 | 14 | 240 | zamknięta | czas | -264.1 |
| EURUSD | short | 2026-10-05 | 2026-10-12 | 7 | 128 | zamknięta | TP | 30.4 |
| EURUSD | short | 2026-10-05 | 2026-10-12 | 7 | 120 | zamknięta | TP | 30.4 |
| EURUSD | short | 2026-10-14 | 2026-10-28 | 14 | 240 | zamknięta | czas | -22.0 |
| EURUSD | short | 2026-10-15 | 2026-10-26 | 11 | 172 | zamknięta | TP | 27.8 |
| EURUSD | short | 2026-10-19 | 2026-10-26 | 7 | 122 | zamknięta | TP | 27.8 |
| EURUSD | short | 2026-10-20 | 2026-10-26 | 6 | 98 | zamknięta | TP | 30.4 |
| EURUSD | short | 2026-10-28 | 2026-11-11 | 14 | 240 | zamknięta | czas | -23.2 |
| EURUSD | short | 2026-10-28 | 2026-11-11 | 14 | 239 | zamknięta | TP | 27.9 |
| EURUSD | short | 2026-10-28 | 2026-11-11 | 14 | 234 | zamknięta | TP | 29.1 |
| EURUSD | short | 2026-10-29 | 2026-11-11 | 13 | 218 | zamknięta | TP | 30.3 |
| EURUSD | short | 2026-10-29 | 2026-11-11 | 13 | 210 | zamknięta | TP | 29.1 |
| EURUSD | short | 2026-10-30 | 2026-11-11 | 12 | 186 | zamknięta | TP | 27.9 |
| EURUSD | short | 2026-11-24 | 2026-11-30 | 6 | 104 | zamknięta | TP | 24.3 |

Tabela pokazuje wszystkie otwarte i najdłuższe zamknięte (400 z 1410); pełna lista: trades.parquet i tabela transakcji w dashboardzie (kolumny „dni” i „status”).

## Walidacja

- **Benchmark losowych wejść** (1000 losowań, te same pary, kierunki i wyjście): wynik -2.04 pips/transakcję, percentyl **24.8** (losowe: 5%=-4.22, mediana=-0.49, 95%=3.12).

- **Deflated Sharpe Ratio**: 0.001 (Sharpe na transakcję -0.006, próg przy 36 próbach 0.086).

- **PBO** (CSCV, 16 bloków, 36 wariantów): 0.854 — szansa, że najlepszy wariant IS wypada poniżej mediany poza próbą.

- **Walk-forward** (okna kotwiczone, wybór najlepszego wariantu przed każdym oknem): 632 transakcji, śr. -15.68 pips, -2.06 R.

- **Bootstrap 95%** średnich pipsów: całość [-6.13; 1.82], OOS [-17.76; -0.66].

- **Spread**: ×1 -2.04, ×1,5 -2.49, ×2 -2.94 pips/transakcję.

- TP i SL w tej samej świecy bez rozstrzygnięcia: 0.00% transakcji.

- **Noce (swap pominięty, O5)**: średnio 4.4 nocy na transakcję, 69% transakcji przez 21:00 UTC; wynik netto przy koszcie nocy 0,5 pipsa: -4.26, 1 pips: -6.48 pips/transakcję.

- **Korelacja z innymi strategiami** (D-075, tygodniowe sumy R najlepszego wariantu, min. 26 wspólnych tygodni): 12:00 +0.56, codzienna +0.33, codzienna +0.33, RSI - Dzienne v.1 +0.22, Strategia 6 -0.19, clean average -0.17, H4 -0.17, Powrót +0.15 (zamrożona). Niska (|r| < 0,3) = dobry składnik księgi.

## Znane ograniczenia

- Dane: świece H1 Yahoo (jedno źródło, D-039) — historia od ok. 2 lat wstecz i rośnie; krótka historia = mało transakcji w OOS, a wyniki są wrażliwe na jeden reżim rynku. Yahoo nie podaje bid/ask ani wolumenu.

- Swapy: tabela 0 (O5: swapy = 0, tabela niewypełniona) (D-075; przy 0 — pominięte, O5). Spread stały z tabeli. TP i SL w tej samej świecy H1 — przyjmowany SL (brak danych wewnątrz świecy).

- Kapitał: zwrot liczony na nominale w walucie kwotowanej (dla EUR/GBP, EUR/JPY, USD/JPY, USD/CHF, USD/CAD przybliżenie — pomija zmianę kursu przeliczenia w trakcie transakcji).

- Benchmark losowy nie stosuje reguły jednej pozycji na parę.

## Kod strategii

```python

HYPOTHESIS = """Wersja 2 strategii „12:00 mały TP”. Raport v1 pokazał, że wynik zależał tylko od kierunku trendu (2025 long zarabiał,
2026 short). Dlatego kierunek bierzemy z trendu dziennego: SMA(n) z zamknięć dziennych rośnie (dziś > 5 dni temu) → tylko long,
maleje → tylko short. Wejścia codziennie o 8:00, 12:00 i 16:00 czasu polskiego na EUR/USD (3× więcej transakcji), mały TP
w pipsach, bez stopu cenowego, zamknięcie po cenie rynkowej po 1 / 2 / 4 tygodniach. Mały cel w kierunku trendu powinien
osiągać się częściej, a pozycje zamykane po czasie tracić mniej niż w v1."""

SMA_N = [20, 50, 100, 200]               # okres SMA na świecach dziennych
TP_PIPS = [10, 20, 30]
PARAMS = {"sma": SMA_N, "tp": TP_PIPS}   # 4 × 3 = 12 wariantów wejścia
SLOPE_DAYS = 5                           # „SMA rośnie” = SMA dziś > SMA 5 dni temu
ENTRY_HOURS = (8, 12, 16)                # godziny wejścia, czas polski

EXITS = [{"kind": "level", "cap": 120}, {"kind": "level", "cap": 240}, {"kind": "level", "cap": 480}]
SIZING = [0.4]      # ≈ 0,01 lota EUR/USD (≈ 39 USD depozytu przy 10 000 USD)
PYRAMID = 65        # 3 wejścia dziennie × do ~20 dni trzymania
EXPLORE = False


def _trend(df, p, ind):
    d = ind.d1(df)
    if d is None:
        return None
    sma = ind.sma(d.close, p["sma"])
    up = ind.d1_to_h1(df, ind.rising(sma, SLOPE_DAYS)).fillna(False).astype(bool)
    down = ind.d1_to_h1(df, ind.falling(sma, SLOPE_DAYS)).fillna(False).astype(bool)
    return up.astype("int8") - down.astype("int8")


def signals(df, p, ind):
    zero = pd.Series(0, index=df.index, dtype="int8")
    if df.attrs.get("pair") != "EURUSD":
        return zero
    tr = _trend(df, p, ind)
    if tr is None:
        return zero
    # sygnał na świecy kończącej się o pełnej godzinie wejścia → wejście na open tej godziny (B1)
    hour_pl = df.index.tz_convert("Europe/Warsaw").hour
    bar = pd.Series(np.isin(hour_pl, [h - 1 for h in ENTRY_HOURS]), index=df.index)
    return (bar.astype("int8") * tr).astype("int8")


def levels(df, p, ind):
    tr = _trend(df, p, ind)
    d = tr.replace(0, np.nan) if tr is not None else pd.Series(np.nan, index=df.index)
    tp = df.close + d * p["tp"] * 0.0001     # close świecy przed wejściem ≈ cena wejścia
    return pd.DataFrame({"tp": tp, "sl": np.nan}, index=df.index)

```

## Pytania do recenzenta

1. Czy OOS i walk-forward potwierdzają IS, czy najlepszy wariant to efekt przeszukania?

2. Czy sąsiednie warianty (podobne TP/SL) dają podobny wynik — płaskowyż czy pojedynczy pik?

3. Czy wynik nie opiera się na jednej parze lub jednym roku?

4. Co w kodzie wejścia może być dopasowane do historii?
