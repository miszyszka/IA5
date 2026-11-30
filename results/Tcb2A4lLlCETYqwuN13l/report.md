# Raport strategii: 12:00

Run `20261130-173521` · silnik 0.15.0 · kod `54fb7e614bc101ed` · dane `7d10ec1bc1089273`

## Werdykt: 🔴 CZERWONY — brak przewagi

| test | wynik | wartość |
|---|---|---|
| expectancy netto OOS > 0 | ✘ | -26.48 |
| percentyl benchmarku ≥ 95 | ✘ | 30.60 |
| PBO < 0,3 | ✘ | 0.58 |
| DSR ≥ 0,95 | ✘ | 0.28 |
| dodatni przy spreadzie ×1,5 | ✘ | -2.81 |

## Hipoteza

Codziennie o 12:00 czasu polskiego otwieramy na EUR/USD pozycję long i pozycję short (0,01 lota ≈ 39 USD depozytu).
Każda ma tylko mały cel zysku (TP w pipsach) i nie ma stopu cenowego — gdy w ciągu ok. 4 tygodni nie dojdzie do TP,
zamykamy po cenie rynkowej. Szukamy TP, przy którym suma zysków z celów przewyższa straty z pozycji zamykanych po czasie
(EUR/USD przez większość czasu oscyluje, więc mały cel zwykle zostaje osiągnięty w kilka dni).

## Dane i model wykonania

- Pary: AUDUSD, EURGBP, EURJPY, EURUSD, GBPUSD, USDCAD, USDCHF, USDJPY; świece H1 od 2024-10-28 do 2026-11-30; źródło: yahoo; tło D1 (świece dzienne, cała historia Yahoo) w signals() — D-058.

- In-sample do 2026-05-23, out-of-sample (ostatnie 25%) od tej daty. Ranking i wybór wariantu tylko po IS. OOS tego okresu widziało już 5 wersji kodu strategii i 20 kandydatów eksploracji; ta strategia: 1 wersji. To dużo — OOS traci czystość; prawdziwym testem jest forward od zamrożenia (W4).

- Wejście na open świecy po sygnale, tylko w oknie handlu 07:00–17:00 czasu polskiego (B11 — najniższe spready); wyjście na dowolnej świecy, także po nocy i weekendzie (D-032). TP i SL w tej samej świecy: przyjęty SL (pesymistycznie — świece H1 nie mówią, co padło pierwsze; transakcja z flagą `ambiguous`, B5).

- Spread raz na transakcję (pips): EURUSD 0.9, USDJPY 1.4, GBPUSD 1.5, EURGBP 1.7, AUDUSD 1.7, USDCHF 1.9, USDCAD 2, EURJPY 2.1. Swapy pominięte (O5) — liczba nocy i stres „koszt nocy” w walidacji (D-054).

- Dokładanie (D-034): do 25 pozycji naraz w parze, tylko w jednym kierunku; każda pozycja ma własne TP i limit czasu, wyjście wskaźnikowe zamyka wszystkie naraz. Waga pozycji (|sygnał|) mnoży depozyt w symulacji kapitału; pipsy, R, ranking, DSR, PBO i benchmark losowy liczone są na pozycję, bez wag.

- Świece H1 Yahoo po warstwie czyszczenia (D8, D-039): AUDUSD: odrzucone 0, uzupełnione 102 (luki ≤ 3 h), 3 przerw w danych (99 h); EURGBP: odrzucone 0, uzupełnione 101 (luki ≤ 3 h), 3 przerw w danych (98 h); EURJPY: odrzucone 0, uzupełnione 101 (luki ≤ 3 h), 3 przerw w danych (98 h); EURUSD: odrzucone 0, uzupełnione 103 (luki ≤ 3 h), 3 przerw w danych (98 h); GBPUSD: odrzucone 0, uzupełnione 102 (luki ≤ 3 h), 3 przerw w danych (98 h); USDCAD: odrzucone 0, uzupełnione 105 (luki ≤ 3 h), 3 przerw w danych (99 h); USDCHF: odrzucone 0, uzupełnione 104 (luki ≤ 3 h), 4 przerw w danych (98 h); USDJPY: odrzucone 0, uzupełnione 105 (luki ≤ 3 h), 3 przerw w danych (99 h). Transakcja nachodząca na przerwę w danych albo na świecę uzupełnioną jest anulowana; weekendy, święta i godziny, których brakuje we wszystkich parach, nie są przerwą (B12).

- Kapitał 10,000 USD, dźwignia 30:1, depozyt na pozycję: 0.4%; suma depozytów ≤ 100% kapitału.

- Zasady portfela: bez limitu walut, hamulca i celu zmienności.

## Skala przeszukiwania

- **Przetestowane warianty: 36** (12 wejścia × 3 wyjść).

- Pominięte sygnały, średnio na wariant: 0 (limit otwartych pozycji w parze), 2.8 (brak danych do wyjścia); 12 wejść w rozgrzewce ATR, 0 sygnałów poza oknem 07:00–17:00 czasu polskiego (B11), anulowane transakcje, średnio na wariant: 9.5 (przerwa w dostępie do danych), 1.9 (sygnał, wejście lub wyjście na świecy uzupełnionej) — D-032.

## Top 10 wariantów (ranking po IS, min. 30 transakcji IS)

| # | wyjście | parametry | IS trans. | IS śr. R | IS śr. pips | IS win % | OOS trans. | OOS śr. R | OOS śr. pips |
|---|---|---|---|---|---|---|---|---|---|
| 1 | poziomy TP/SL ze strategii, max 240 | side=long, tp=30 | 401 | 0.27 | 5.22 | 85.8 | 126 | -3.15 | -26.48 |
| 2 | poziomy TP/SL ze strategii, max 480 | side=long, tp=50 | 397 | 0.27 | 7.14 | 82.4 | 105 | -9.30 | -68.23 |
| 3 | poziomy TP/SL ze strategii, max 120 | side=long, tp=15 | 403 | 0.25 | 3.06 | 88.8 | 129 | -1.31 | -10.20 |
| 4 | poziomy TP/SL ze strategii, max 240 | side=long, tp=15 | 403 | 0.22 | 3.28 | 92.6 | 128 | -1.64 | -12.38 |
| 5 | poziomy TP/SL ze strategii, max 120 | side=long, tp=30 | 403 | 0.19 | 3.56 | 78.4 | 129 | -2.15 | -18.03 |
| 6 | poziomy TP/SL ze strategii, max 120 | side=long, tp=20 | 403 | 0.15 | 2.62 | 84.6 | 129 | -1.99 | -15.63 |
| 7 | poziomy TP/SL ze strategii, max 240 | side=long, tp=50 | 397 | 0.14 | 4.39 | 75.3 | 119 | -4.20 | -35.77 |
| 8 | poziomy TP/SL ze strategii, max 480 | side=short, tp=30 | 393 | 0.14 | 0.05 | 89.6 | 125 | 1.39 | 14.12 |
| 9 | poziomy TP/SL ze strategii, max 240 | side=long, tp=20 | 403 | 0.13 | 3.00 | 89.6 | 127 | -2.64 | -20.68 |
| 10 | poziomy TP/SL ze strategii, max 480 | side=long, tp=30 | 401 | 0.12 | 4.24 | 89.5 | 113 | -5.67 | -39.43 |

## Najlepszy wariant IS: poziomy TP/SL ze strategii, max 240 (side=long, tp=30)

### Według pary

| para | transakcje | śr. pips | suma pips | win % |
|---|---|---|---|---|
| EURUSD | 527 | -2.4 | -1 243.1 | 81.8 |

### Według roku

| rok | transakcje | śr. pips | suma pips | win % |
|---|---|---|---|---|
| 2024 | 41 | 6.0 | 245.7 | 90.2 |
| 2025 | 257 | 12.2 | 3 133.9 | 88.7 |
| 2026 | 229 | -20.2 | -4 622.8 | 72.5 |

### IS i OOS

| próba | transakcje | śr. pips | suma pips | win % |
|---|---|---|---|---|
| IS | 401 | 5.2 | 2 093.0 | 85.8 |
| OOS | 126 | -26.5 | -3 336.1 | 69.0 |

### Kapitał

| depozyt | kapitał końcowy | zwrot % | CAGR % | max obsunięcie % | obsunięcie z otwartymi (MAE) % | Sharpe | pominięte (depozyt) | pominięte (limit walut) | pominięte (hamulec) |
|---|---|---|---|---|---|---|---|---|---|
| 0.4% | 9 881 | -1.2 | -0.6 | -4.8 | -5.3 | -0.37 | 0 | 0 | 0 |

### Czas trwania transakcji i pozycje otwarte (D-062)

Dni = dni kalendarzowe od wejścia (open świecy) do wyjścia. Pozycja **OTWARTA** nie zamknęła się do końca danych (2026-11-30): jej „wyjście” to wycena po ostatnim close, a dni liczą się do tej daty. Zamknięte: **527**, otwarte: **0** (razem 527).

| grupa | transakcje | min | mediana | średnia | p90 | max | śr. pips netto | suma pips netto |
|---|---|---|---|---|---|---|---|---|
| zamknięte | 527 | 0 | 2 | 5 | 14 | 17 | -2.4 | -1 243 |
| OTWARTE na koniec danych | 0 | — | — | — | — | — | — | — |
| wszystkie | 527 | 0 | 2 | 5 | 14 | 17 | -2.4 | -1 243 |

| para | kier. | wejście | wyjście / stan na | dni | dni handlu | status | powód | pips netto |
|---|---|---|---|---|---|---|---|---|
| EURUSD | long | 2024-10-29 | 2024-10-30 | 1 | 22 | zamknięta | TP | 31.4 |
| EURUSD | long | 2024-10-30 | 2024-10-30 | 0 | 5 | zamknięta | TP | 26.8 |
| EURUSD | long | 2024-10-31 | 2024-11-01 | 1 | 26 | zamknięta | TP | 30.3 |
| EURUSD | long | 2024-11-04 | 2024-11-05 | 1 | 32 | zamknięta | TP | 30.3 |
| EURUSD | long | 2024-11-05 | 2024-11-05 | 0 | 7 | zamknięta | TP | 27.9 |
| EURUSD | long | 2024-11-06 | 2024-11-07 | 1 | 27 | zamknięta | TP | 30.3 |
| EURUSD | long | 2024-11-08 | 2024-11-22 | 14 | 240 | zamknięta | czas | -375.7 |
| EURUSD | long | 2024-11-11 | 2024-11-25 | 14 | 240 | zamknięta | czas | -143.6 |
| EURUSD | long | 2024-11-12 | 2024-11-13 | 1 | 27 | zamknięta | TP | 28.0 |
| EURUSD | long | 2024-11-15 | 2024-11-18 | 3 | 31 | zamknięta | TP | 31.3 |
| EURUSD | long | 2024-11-18 | 2024-11-18 | 0 | 6 | zamknięta | TP | 30.2 |
| EURUSD | long | 2024-11-20 | 2024-11-27 | 7 | 125 | zamknięta | TP | 29.1 |
| EURUSD | long | 2024-11-21 | 2024-11-27 | 6 | 98 | zamknięta | TP | 26.9 |
| EURUSD | long | 2024-11-22 | 2024-11-25 | 3 | 13 | zamknięta | TP | 32.4 |
| EURUSD | long | 2024-11-26 | 2024-11-27 | 1 | 27 | zamknięta | TP | 29.1 |
| EURUSD | long | 2024-11-28 | 2024-11-29 | 1 | 20 | zamknięta | TP | 26.9 |
| EURUSD | long | 2024-11-29 | 2024-12-06 | 7 | 116 | zamknięta | TP | 28.0 |
| EURUSD | long | 2024-12-02 | 2024-12-05 | 3 | 75 | zamknięta | TP | 30.2 |
| EURUSD | long | 2024-12-03 | 2024-12-05 | 2 | 46 | zamknięta | TP | 26.9 |
| EURUSD | long | 2024-12-04 | 2024-12-04 | 0 | 5 | zamknięta | TP | 29.1 |
| EURUSD | long | 2024-12-09 | 2024-12-23 | 14 | 240 | zamknięta | czas | -189.0 |
| EURUSD | long | 2024-12-10 | 2024-12-24 | 14 | 240 | zamknięta | czas | -122.5 |
| EURUSD | long | 2024-12-12 | 2024-12-17 | 5 | 60 | zamknięta | TP | 31.3 |
| EURUSD | long | 2024-12-16 | 2024-12-16 | 0 | 7 | zamknięta | TP | 29.1 |
| EURUSD | long | 2024-12-17 | 2025-01-02 | 16 | 240 | zamknięta | czas | -227.0 |
| EURUSD | long | 2024-12-18 | 2025-01-03 | 16 | 240 | zamknięta | czas | -211.7 |
| EURUSD | long | 2024-12-19 | 2024-12-20 | 1 | 31 | zamknięta | TP | 29.1 |
| EURUSD | long | 2024-12-20 | 2024-12-20 | 0 | 6 | zamknięta | TP | 29.1 |
| EURUSD | long | 2024-12-23 | 2024-12-26 | 3 | 53 | zamknięta | TP | 26.9 |
| EURUSD | long | 2024-12-24 | 2024-12-26 | 2 | 31 | zamknięta | TP | 29.1 |
| EURUSD | long | 2024-12-26 | 2024-12-27 | 1 | 25 | zamknięta | TP | 30.2 |
| EURUSD | long | 2024-12-27 | 2024-12-30 | 3 | 23 | zamknięta | TP | 28.0 |
| EURUSD | long | 2024-12-30 | 2025-01-14 | 15 | 240 | zamknięta | czas | -146.0 |
| EURUSD | long | 2024-12-31 | 2025-01-15 | 15 | 240 | zamknięta | czas | -108.3 |
| EURUSD | long | 2025-01-02 | 2025-01-06 | 4 | 44 | zamknięta | TP | 28.0 |
| EURUSD | long | 2025-01-03 | 2025-01-06 | 3 | 13 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-01-07 | 2025-01-21 | 14 | 240 | zamknięta | czas | -42.1 |
| EURUSD | long | 2025-01-08 | 2025-01-20 | 12 | 191 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-01-09 | 2025-01-15 | 6 | 97 | zamknięta | TP | 28.0 |
| EURUSD | long | 2025-01-10 | 2025-01-15 | 5 | 73 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-01-13 | 2025-01-13 | 0 | 11 | zamknięta | TP | 32.2 |
| EURUSD | long | 2025-01-14 | 2025-01-14 | 0 | 5 | zamknięta | TP | 31.2 |
| EURUSD | long | 2025-01-16 | 2025-01-17 | 1 | 29 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-01-17 | 2025-01-20 | 3 | 25 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-01-21 | 2025-01-21 | 0 | 4 | zamknięta | TP | 28.0 |
| EURUSD | long | 2025-01-22 | 2025-01-24 | 2 | 46 | zamknięta | TP | 28.0 |
| EURUSD | long | 2025-01-23 | 2025-01-24 | 1 | 16 | zamknięta | TP | 30.2 |
| EURUSD | long | 2025-01-24 | 2025-01-24 | 0 | 6 | zamknięta | TP | 30.2 |
| EURUSD | long | 2025-01-27 | 2025-02-10 | 14 | 240 | zamknięta | czas | -186.4 |
| EURUSD | long | 2025-01-28 | 2025-01-30 | 2 | 51 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-01-29 | 2025-01-30 | 1 | 27 | zamknięta | TP | 28.0 |
| EURUSD | long | 2025-01-31 | 2025-01-31 | 0 | 6 | zamknięta | TP | 28.0 |
| EURUSD | long | 2025-02-04 | 2025-02-04 | 0 | 5 | zamknięta | TP | 30.2 |
| EURUSD | long | 2025-02-05 | 2025-02-13 | 8 | 152 | zamknięta | TP | 30.2 |
| EURUSD | long | 2025-02-06 | 2025-02-06 | 0 | 8 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-02-07 | 2025-02-12 | 5 | 77 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-02-10 | 2025-02-11 | 1 | 33 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-02-11 | 2025-02-11 | 0 | 6 | zamknięta | TP | 28.0 |
| EURUSD | long | 2025-02-12 | 2025-02-12 | 0 | 7 | zamknięta | TP | 28.0 |
| EURUSD | long | 2025-02-13 | 2025-02-13 | 0 | 10 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-02-17 | 2025-02-24 | 7 | 109 | zamknięta | TP | 28.0 |
| EURUSD | long | 2025-02-18 | 2025-02-20 | 2 | 55 | zamknięta | TP | 26.9 |
| EURUSD | long | 2025-02-19 | 2025-02-20 | 1 | 28 | zamknięta | TP | 31.3 |
| EURUSD | long | 2025-02-20 | 2025-02-20 | 0 | 5 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-02-21 | 2025-02-24 | 3 | 12 | zamknięta | TP | 30.2 |
| EURUSD | long | 2025-02-24 | 2025-02-25 | 1 | 29 | zamknięta | TP | 28.0 |
| EURUSD | long | 2025-02-26 | 2025-03-04 | 6 | 95 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-02-27 | 2025-03-04 | 5 | 68 | zamknięta | TP | 28.0 |
| EURUSD | long | 2025-02-28 | 2025-03-03 | 3 | 22 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-03-05 | 2025-03-05 | 0 | 4 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-03-07 | 2025-03-11 | 4 | 43 | zamknięta | TP | 32.6 |
| EURUSD | long | 2025-03-10 | 2025-03-11 | 1 | 21 | zamknięta | TP | 27.9 |
| EURUSD | long | 2025-03-12 | 2025-03-18 | 6 | 91 | zamknięta | TP | 30.3 |
| EURUSD | long | 2025-03-13 | 2025-03-14 | 1 | 24 | zamknięta | TP | 27.9 |
| EURUSD | long | 2025-03-14 | 2025-03-17 | 3 | 26 | zamknięta | TP | 26.7 |
| EURUSD | long | 2025-03-17 | 2025-03-18 | 1 | 22 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-03-18 | 2025-04-01 | 14 | 240 | zamknięta | czas | -135.6 |
| EURUSD | long | 2025-03-19 | 2025-04-02 | 14 | 240 | zamknięta | czas | -31.7 |
| EURUSD | long | 2025-03-20 | 2025-04-02 | 13 | 221 | zamknięta | TP | 26.7 |
| EURUSD | long | 2025-03-21 | 2025-04-02 | 12 | 192 | zamknięta | TP | 26.7 |
| EURUSD | long | 2025-03-24 | 2025-04-02 | 9 | 176 | zamknięta | TP | 27.9 |
| EURUSD | long | 2025-03-25 | 2025-04-02 | 8 | 146 | zamknięta | TP | 30.3 |
| EURUSD | long | 2025-03-26 | 2025-03-28 | 2 | 52 | zamknięta | TP | 26.8 |
| EURUSD | long | 2025-03-27 | 2025-03-27 | 0 | 5 | zamknięta | TP | 27.9 |
| EURUSD | long | 2025-03-31 | 2025-04-02 | 2 | 53 | zamknięta | TP | 31.4 |
| EURUSD | long | 2025-04-01 | 2025-04-02 | 1 | 29 | zamknięta | TP | 27.9 |
| EURUSD | long | 2025-04-02 | 2025-04-02 | 0 | 5 | zamknięta | TP | 27.9 |
| EURUSD | long | 2025-04-07 | 2025-04-09 | 2 | 39 | zamknięta | TP | 26.7 |
| EURUSD | long | 2025-04-11 | 2025-04-14 | 3 | 19 | zamknięta | TP | 51.1 |
| EURUSD | long | 2025-04-14 | 2025-04-21 | 7 | 108 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-04-15 | 2025-04-16 | 1 | 20 | zamknięta | TP | 31.7 |
| EURUSD | long | 2025-04-16 | 2025-04-16 | 0 | 8 | zamknięta | TP | 25.2 |
| EURUSD | long | 2025-04-17 | 2025-04-21 | 4 | 36 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-04-18 | 2025-04-21 | 3 | 12 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-04-21 | 2025-05-05 | 14 | 240 | zamknięta | czas | -184.6 |
| EURUSD | long | 2025-04-22 | 2025-05-06 | 14 | 240 | zamknięta | czas | -150.9 |
| EURUSD | long | 2025-04-23 | 2025-05-07 | 14 | 240 | zamknięta | czas | -56.7 |
| EURUSD | long | 2025-04-24 | 2025-04-28 | 4 | 54 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-04-25 | 2025-04-25 | 0 | 5 | zamknięta | TP | 23.9 |
| EURUSD | long | 2025-04-28 | 2025-04-28 | 0 | 5 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-04-30 | 2025-05-14 | 14 | 240 | zamknięta | czas | -142.5 |
| EURUSD | long | 2025-05-01 | 2025-05-02 | 1 | 24 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-05-02 | 2025-05-16 | 14 | 240 | zamknięta | czas | -148.4 |
| EURUSD | long | 2025-05-05 | 2025-05-06 | 1 | 33 | zamknięta | TP | 25.2 |
| EURUSD | long | 2025-05-07 | 2025-05-21 | 14 | 240 | zamknięta | czas | -18.9 |
| EURUSD | long | 2025-05-09 | 2025-05-09 | 0 | 5 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-05-12 | 2025-05-13 | 1 | 29 | zamknięta | TP | 34.0 |
| EURUSD | long | 2025-05-13 | 2025-05-13 | 0 | 4 | zamknięta | TP | 27.9 |
| EURUSD | long | 2025-05-14 | 2025-05-19 | 5 | 71 | zamknięta | TP | 31.6 |
| EURUSD | long | 2025-05-15 | 2025-05-19 | 4 | 44 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-05-16 | 2025-05-19 | 3 | 20 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-05-19 | 2025-05-21 | 2 | 41 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-05-20 | 2025-05-20 | 0 | 11 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-05-21 | 2025-05-23 | 2 | 50 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-05-22 | 2025-05-23 | 1 | 20 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-05-23 | 2025-05-26 | 3 | 12 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-05-26 | 2025-06-02 | 7 | 116 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-05-27 | 2025-05-29 | 2 | 56 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-05-28 | 2025-05-29 | 1 | 30 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-06-02 | 2025-06-05 | 3 | 76 | zamknięta | TP | 31.7 |
| EURUSD | long | 2025-06-03 | 2025-06-05 | 2 | 51 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-06-04 | 2025-06-04 | 0 | 5 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-06-06 | 2025-06-11 | 5 | 74 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-06-09 | 2025-06-11 | 2 | 51 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-06-16 | 2025-06-24 | 8 | 139 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-06-17 | 2025-06-23 | 6 | 106 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-06-18 | 2025-06-20 | 2 | 49 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-06-19 | 2025-06-20 | 1 | 14 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-06-20 | 2025-06-23 | 3 | 30 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-06-24 | 2025-06-25 | 1 | 32 | zamknięta | TP | 31.8 |
| EURUSD | long | 2025-06-25 | 2025-06-25 | 0 | 7 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-06-26 | 2025-06-30 | 4 | 52 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-07-01 | 2025-07-15 | 14 | 240 | zamknięta | czas | -175.7 |
| EURUSD | long | 2025-07-02 | 2025-07-02 | 0 | 9 | zamknięta | TP | 27.7 |
| EURUSD | long | 2025-07-03 | 2025-07-17 | 14 | 240 | zamknięta | czas | -206.0 |
| EURUSD | long | 2025-07-04 | 2025-07-18 | 14 | 240 | zamknięta | czas | -112.3 |
| EURUSD | long | 2025-07-07 | 2025-07-08 | 1 | 22 | zamknięta | TP | 27.7 |
| EURUSD | long | 2025-07-08 | 2025-07-22 | 14 | 240 | zamknięta | czas | -53.1 |
| EURUSD | long | 2025-07-09 | 2025-07-10 | 1 | 15 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-07-10 | 2025-07-23 | 13 | 221 | zamknięta | TP | 27.7 |
| EURUSD | long | 2025-07-11 | 2025-07-22 | 11 | 170 | zamknięta | TP | 26.4 |
| EURUSD | long | 2025-07-14 | 2025-07-22 | 8 | 148 | zamknięta | TP | 27.7 |
| EURUSD | long | 2025-07-15 | 2025-07-16 | 1 | 30 | zamknięta | TP | 30.5 |
| EURUSD | long | 2025-07-17 | 2025-07-18 | 1 | 15 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-07-23 | 2025-07-23 | 0 | 8 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-07-25 | 2025-07-28 | 3 | 13 | zamknięta | TP | 30.5 |
| EURUSD | long | 2025-07-28 | 2025-08-07 | 10 | 189 | zamknięta | TP | 27.7 |
| EURUSD | long | 2025-07-29 | 2025-08-06 | 8 | 143 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-07-30 | 2025-08-01 | 2 | 52 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-07-31 | 2025-08-01 | 1 | 27 | zamknięta | TP | 31.7 |
| EURUSD | long | 2025-08-04 | 2025-08-06 | 2 | 49 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-08-07 | 2025-08-13 | 6 | 92 | zamknięta | TP | 30.5 |
| EURUSD | long | 2025-08-08 | 2025-08-11 | 3 | 16 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-08-11 | 2025-08-12 | 1 | 30 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-08-13 | 2025-08-27 | 14 | 240 | zamknięta | czas | -130.2 |
| EURUSD | long | 2025-08-14 | 2025-08-15 | 1 | 29 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-08-15 | 2025-08-22 | 7 | 123 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-08-18 | 2025-08-22 | 4 | 101 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-08-19 | 2025-08-22 | 3 | 77 | zamknięta | TP | 27.7 |
| EURUSD | long | 2025-08-20 | 2025-08-22 | 2 | 53 | zamknięta | TP | 30.5 |
| EURUSD | long | 2025-08-21 | 2025-08-22 | 1 | 29 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-08-25 | 2025-09-01 | 7 | 115 | zamknięta | TP | 26.4 |
| EURUSD | long | 2025-08-26 | 2025-08-28 | 2 | 49 | zamknięta | TP | 27.7 |
| EURUSD | long | 2025-08-27 | 2025-08-27 | 0 | 7 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-09-01 | 2025-09-05 | 4 | 100 | zamknięta | TP | 30.5 |
| EURUSD | long | 2025-09-03 | 2025-09-05 | 2 | 48 | zamknięta | TP | 30.5 |
| EURUSD | long | 2025-09-04 | 2025-09-05 | 1 | 17 | zamknięta | TP | 27.7 |
| EURUSD | long | 2025-09-09 | 2025-09-16 | 7 | 116 | zamknięta | TP | 30.5 |
| EURUSD | long | 2025-09-10 | 2025-09-11 | 1 | 29 | zamknięta | TP | 27.7 |
| EURUSD | long | 2025-09-12 | 2025-09-15 | 3 | 23 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-09-15 | 2025-09-16 | 1 | 18 | zamknięta | TP | 26.3 |
| EURUSD | long | 2025-09-17 | 2025-09-17 | 0 | 9 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-09-18 | 2025-10-02 | 14 | 240 | zamknięta | czas | -101.0 |
| EURUSD | long | 2025-09-19 | 2025-09-22 | 3 | 29 | zamknięta | TP | 27.7 |
| EURUSD | long | 2025-09-22 | 2025-09-22 | 0 | 12 | zamknięta | TP | 30.5 |
| EURUSD | long | 2025-09-23 | 2025-10-07 | 14 | 240 | zamknięta | czas | -137.3 |
| EURUSD | long | 2025-09-24 | 2025-10-08 | 14 | 240 | zamknięta | czas | -135.2 |
| EURUSD | long | 2025-09-25 | 2025-10-01 | 6 | 93 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-09-26 | 2025-09-29 | 3 | 13 | zamknięta | TP | 30.5 |
| EURUSD | long | 2025-09-30 | 2025-10-01 | 1 | 22 | zamknięta | TP | 27.7 |
| EURUSD | long | 2025-10-02 | 2025-10-16 | 14 | 240 | zamknięta | czas | -95.5 |
| EURUSD | long | 2025-10-03 | 2025-10-17 | 14 | 240 | zamknięta | czas | -69.4 |
| EURUSD | long | 2025-10-07 | 2025-10-16 | 9 | 176 | zamknięta | TP | 26.4 |
| EURUSD | long | 2025-10-09 | 2025-10-15 | 6 | 106 | zamknięta | TP | 27.7 |
| EURUSD | long | 2025-10-13 | 2025-10-15 | 2 | 41 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-10-15 | 2025-10-16 | 1 | 15 | zamknięta | TP | 31.8 |
| EURUSD | long | 2025-10-16 | 2025-10-16 | 0 | 8 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-10-17 | 2025-10-31 | 14 | 240 | zamknięta | czas | -167.0 |
| EURUSD | long | 2025-10-20 | 2025-11-03 | 14 | 240 | zamknięta | czas | -138.1 |
| EURUSD | long | 2025-10-21 | 2025-10-27 | 6 | 102 | zamknięta | TP | 27.7 |
| EURUSD | long | 2025-10-22 | 2025-10-24 | 2 | 46 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-10-23 | 2025-10-24 | 1 | 22 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-10-27 | 2025-11-10 | 14 | 240 | zamknięta | czas | -95.0 |
| EURUSD | long | 2025-10-28 | 2025-11-11 | 14 | 240 | zamknięta | czas | -69.9 |
| EURUSD | long | 2025-10-29 | 2025-11-12 | 14 | 240 | zamknięta | czas | -53.6 |
| EURUSD | long | 2025-10-30 | 2025-11-13 | 14 | 240 | zamknięta | TP | 31.8 |
| EURUSD | long | 2025-10-31 | 2025-11-11 | 11 | 166 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-11-03 | 2025-11-06 | 3 | 80 | zamknięta | TP | 31.8 |
| EURUSD | long | 2025-11-04 | 2025-11-06 | 2 | 51 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-11-05 | 2025-11-06 | 1 | 20 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-11-10 | 2025-11-11 | 1 | 27 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-11-12 | 2025-11-12 | 0 | 12 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-11-17 | 2025-12-01 | 14 | 236 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-11-18 | 2025-11-27 | 9 | 158 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-11-19 | 2025-11-26 | 7 | 124 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-11-20 | 2025-11-25 | 5 | 73 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-11-21 | 2025-11-24 | 3 | 24 | zamknięta | TP | 26.4 |
| EURUSD | long | 2025-11-24 | 2025-11-25 | 1 | 28 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-11-26 | 2025-11-27 | 1 | 14 | zamknięta | TP | 30.4 |
| EURUSD | long | 2025-11-27 | 2025-12-01 | 4 | 37 | zamknięta | TP | 27.8 |
| EURUSD | long | 2025-12-01 | 2025-12-03 | 2 | 48 | zamknięta | TP | 27.7 |
| EURUSD | long | 2025-12-02 | 2025-12-03 | 1 | 15 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-12-03 | 2025-12-10 | 7 | 128 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-12-04 | 2025-12-10 | 6 | 104 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-12-05 | 2025-12-10 | 5 | 80 | zamknięta | TP | 30.5 |
| EURUSD | long | 2025-12-08 | 2025-12-10 | 2 | 58 | zamknięta | TP | 30.5 |
| EURUSD | long | 2025-12-09 | 2025-12-10 | 1 | 33 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-12-10 | 2025-12-10 | 0 | 9 | zamknięta | TP | 27.7 |
| EURUSD | long | 2025-12-12 | 2025-12-15 | 3 | 24 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-12-15 | 2025-12-16 | 1 | 26 | zamknięta | TP | 30.5 |
| EURUSD | long | 2025-12-19 | 2025-12-22 | 3 | 26 | zamknięta | TP | 29.1 |
| EURUSD | long | 2025-12-23 | 2026-01-08 | 16 | 240 | zamknięta | czas | -144.0 |
| EURUSD | long | 2025-12-24 | 2026-01-09 | 16 | 240 | zamknięta | czas | -162.9 |
| EURUSD | long | 2025-12-26 | 2026-01-12 | 17 | 240 | zamknięta | czas | -104.0 |
| EURUSD | long | 2025-12-29 | 2026-01-13 | 15 | 240 | zamknięta | czas | -116.1 |
| EURUSD | long | 2025-12-30 | 2026-01-14 | 15 | 240 | zamknięta | czas | -114.9 |
| EURUSD | long | 2025-12-31 | 2026-01-15 | 15 | 240 | zamknięta | czas | -138.5 |
| EURUSD | long | 2026-01-05 | 2026-01-05 | 0 | 7 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-01-06 | 2026-01-20 | 14 | 238 | zamknięta | TP | 31.8 |
| EURUSD | long | 2026-01-07 | 2026-01-20 | 13 | 210 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-01-08 | 2026-01-20 | 12 | 186 | zamknięta | TP | 30.5 |
| EURUSD | long | 2026-01-09 | 2026-01-12 | 3 | 19 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-01-12 | 2026-01-20 | 8 | 140 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-01-13 | 2026-01-20 | 7 | 116 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-01-14 | 2026-01-20 | 6 | 91 | zamknięta | TP | 30.5 |
| EURUSD | long | 2026-01-15 | 2026-01-20 | 5 | 65 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-01-16 | 2026-01-19 | 3 | 28 | zamknięta | TP | 30.4 |
| EURUSD | long | 2026-01-19 | 2026-01-20 | 1 | 17 | zamknięta | TP | 30.5 |
| EURUSD | long | 2026-01-29 | 2026-01-29 | 0 | 12 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-02-04 | 2026-02-09 | 5 | 67 | zamknięta | TP | 30.5 |
| EURUSD | long | 2026-02-10 | 2026-02-24 | 14 | 240 | zamknięta | czas | -135.6 |
| EURUSD | long | 2026-02-11 | 2026-02-25 | 14 | 240 | zamknięta | czas | -133.1 |
| EURUSD | long | 2026-02-12 | 2026-02-26 | 14 | 240 | zamknięta | czas | -66.9 |
| EURUSD | long | 2026-02-13 | 2026-02-27 | 14 | 240 | zamknięta | czas | -61.1 |
| EURUSD | long | 2026-02-16 | 2026-03-02 | 14 | 240 | zamknięta | czas | -151.2 |
| EURUSD | long | 2026-02-17 | 2026-03-03 | 14 | 240 | zamknięta | czas | -277.8 |
| EURUSD | long | 2026-02-18 | 2026-03-04 | 14 | 240 | zamknięta | czas | -208.7 |
| EURUSD | long | 2026-02-19 | 2026-02-23 | 4 | 36 | zamknięta | TP | 27.7 |
| EURUSD | long | 2026-02-23 | 2026-02-26 | 3 | 63 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-02-24 | 2026-02-26 | 2 | 38 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-02-25 | 2026-02-25 | 0 | 7 | zamknięta | TP | 31.9 |
| EURUSD | long | 2026-02-26 | 2026-03-12 | 14 | 240 | zamknięta | czas | -273.1 |
| EURUSD | long | 2026-02-27 | 2026-03-13 | 14 | 240 | zamknięta | czas | -320.7 |
| EURUSD | long | 2026-03-02 | 2026-03-16 | 14 | 240 | zamknięta | czas | -238.6 |
| EURUSD | long | 2026-03-03 | 2026-03-03 | 0 | 9 | zamknięta | TP | 27.8 |
| EURUSD | long | 2026-03-04 | 2026-03-10 | 6 | 102 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-03-05 | 2026-03-09 | 4 | 59 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-03-10 | 2026-03-24 | 14 | 240 | zamknięta | czas | -52.2 |
| EURUSD | long | 2026-03-11 | 2026-03-23 | 12 | 192 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-03-12 | 2026-03-19 | 7 | 127 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-03-16 | 2026-03-16 | 0 | 8 | zamknięta | TP | 31.7 |
| EURUSD | long | 2026-03-18 | 2026-03-19 | 1 | 32 | zamknięta | TP | 27.8 |
| EURUSD | long | 2026-03-20 | 2026-03-23 | 3 | 23 | zamknięta | TP | 30.4 |
| EURUSD | long | 2026-03-24 | 2026-03-24 | 0 | 10 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-03-25 | 2026-04-07 | 14 | 225 | zamknięta | TP | 27.8 |
| EURUSD | long | 2026-03-26 | 2026-04-01 | 6 | 90 | zamknięta | TP | 27.8 |
| EURUSD | long | 2026-03-30 | 2026-03-31 | 1 | 28 | zamknięta | TP | 31.7 |
| EURUSD | long | 2026-04-03 | 2026-04-07 | 4 | 46 | zamknięta | TP | 27.8 |
| EURUSD | long | 2026-04-06 | 2026-04-07 | 1 | 33 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-04-07 | 2026-04-07 | 0 | 10 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-04-10 | 2026-04-13 | 3 | 31 | zamknięta | TP | 27.7 |
| EURUSD | long | 2026-04-14 | 2026-04-16 | 2 | 41 | zamknięta | TP | 26.3 |
| EURUSD | long | 2026-04-15 | 2026-04-16 | 1 | 17 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-04-16 | 2026-04-17 | 1 | 27 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-04-22 | 2026-05-01 | 9 | 171 | zamknięta | TP | 30.5 |
| EURUSD | long | 2026-04-23 | 2026-04-24 | 2 | 35 | zamknięta | TP | 27.7 |
| EURUSD | long | 2026-04-27 | 2026-05-01 | 4 | 101 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-04-28 | 2026-04-30 | 2 | 53 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-04-29 | 2026-04-30 | 1 | 29 | zamknięta | TP | 30.5 |
| EURUSD | long | 2026-05-04 | 2026-05-06 | 2 | 47 | zamknięta | TP | 30.5 |
| EURUSD | long | 2026-05-05 | 2026-05-06 | 1 | 14 | zamknięta | TP | 30.5 |
| EURUSD | long | 2026-05-06 | 2026-05-20 | 14 | 240 | zamknięta | czas | -186.6 |
| EURUSD | long | 2026-05-07 | 2026-05-21 | 14 | 240 | zamknięta | czas | -175.7 |
| EURUSD | long | 2026-05-08 | 2026-05-22 | 14 | 240 | zamknięta | czas | -166.3 |
| EURUSD | long | 2026-05-11 | 2026-05-25 | 14 | 240 | zamknięta | czas | -118.8 |
| EURUSD | long | 2026-05-12 | 2026-05-26 | 14 | 240 | zamknięta | czas | -115.8 |
| EURUSD | long | 2026-05-13 | 2026-05-27 | 14 | 240 | zamknięta | czas | -63.6 |
| EURUSD | long | 2026-05-14 | 2026-05-28 | 14 | 240 | zamknięta | czas | -70.4 |
| EURUSD | long | 2026-05-15 | 2026-05-18 | 4 | 33 | zamknięta | TP | 30.5 |
| EURUSD | long | 2026-05-18 | 2026-05-29 | 11 | 220 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-05-19 | 2026-05-25 | 6 | 97 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-05-21 | 2026-05-27 | 6 | 98 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-05-22 | 2026-05-25 | 3 | 13 | zamknięta | TP | 27.8 |
| EURUSD | long | 2026-05-25 | 2026-05-29 | 4 | 101 | zamknięta | TP | 27.7 |
| EURUSD | long | 2026-05-26 | 2026-05-29 | 3 | 78 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-05-27 | 2026-05-29 | 2 | 54 | zamknięta | TP | 30.5 |
| EURUSD | long | 2026-06-01 | 2026-06-15 | 14 | 240 | zamknięta | czas | -36.1 |
| EURUSD | long | 2026-06-02 | 2026-06-16 | 14 | 240 | zamknięta | czas | -42.8 |
| EURUSD | long | 2026-06-03 | 2026-06-04 | 1 | 26 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-06-04 | 2026-06-18 | 14 | 240 | zamknięta | czas | -157.0 |
| EURUSD | long | 2026-06-05 | 2026-06-19 | 14 | 240 | zamknięta | czas | -169.2 |
| EURUSD | long | 2026-06-09 | 2026-06-15 | 6 | 85 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-06-10 | 2026-06-12 | 2 | 48 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-06-11 | 2026-06-11 | 0 | 9 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-06-12 | 2026-06-15 | 3 | 19 | zamknięta | TP | 30.4 |
| EURUSD | long | 2026-06-15 | 2026-06-29 | 14 | 240 | zamknięta | czas | -197.0 |
| EURUSD | long | 2026-06-16 | 2026-06-30 | 14 | 240 | zamknięta | czas | -204.7 |
| EURUSD | long | 2026-06-17 | 2026-07-01 | 14 | 240 | zamknięta | czas | -209.9 |
| EURUSD | long | 2026-06-18 | 2026-07-02 | 14 | 240 | zamknięta | czas | -28.5 |
| EURUSD | long | 2026-06-19 | 2026-07-03 | 14 | 240 | zamknięta | czas | -23.2 |
| EURUSD | long | 2026-06-22 | 2026-07-06 | 14 | 240 | zamknięta | czas | -45.4 |
| EURUSD | long | 2026-06-23 | 2026-07-02 | 9 | 169 | zamknięta | TP | 27.8 |
| EURUSD | long | 2026-06-24 | 2026-06-25 | 1 | 29 | zamknięta | TP | 30.4 |
| EURUSD | long | 2026-06-25 | 2026-06-26 | 1 | 23 | zamknięta | TP | 30.4 |
| EURUSD | long | 2026-06-26 | 2026-07-02 | 6 | 97 | zamknięta | TP | 27.8 |
| EURUSD | long | 2026-06-29 | 2026-06-29 | 0 | 12 | zamknięta | TP | 27.8 |
| EURUSD | long | 2026-07-01 | 2026-07-02 | 1 | 23 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-07-06 | 2026-07-06 | 0 | 9 | zamknięta | TP | 27.8 |
| EURUSD | long | 2026-07-07 | 2026-07-10 | 3 | 65 | zamknięta | TP | 30.4 |
| EURUSD | long | 2026-07-08 | 2026-07-09 | 1 | 21 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-07-09 | 2026-07-10 | 1 | 17 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-07-16 | 2026-07-30 | 14 | 240 | zamknięta | czas | 7.0 |
| EURUSD | long | 2026-07-17 | 2026-07-29 | 12 | 200 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-07-20 | 2026-07-29 | 9 | 176 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-07-21 | 2026-07-29 | 8 | 152 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-07-22 | 2026-07-23 | 1 | 19 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-07-23 | 2026-07-29 | 6 | 103 | zamknięta | TP | 27.8 |
| EURUSD | long | 2026-07-24 | 2026-07-29 | 5 | 79 | zamknięta | TP | 27.8 |
| EURUSD | long | 2026-07-27 | 2026-07-29 | 2 | 57 | zamknięta | TP | 30.4 |
| EURUSD | long | 2026-07-29 | 2026-07-29 | 0 | 9 | zamknięta | TP | 30.4 |
| EURUSD | long | 2026-07-31 | 2026-07-31 | 0 | 8 | zamknięta | TP | 30.4 |
| EURUSD | long | 2026-08-03 | 2026-08-05 | 2 | 50 | zamknięta | TP | 30.4 |
| EURUSD | long | 2026-08-04 | 2026-08-05 | 1 | 17 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-08-05 | 2026-08-07 | 2 | 51 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-08-06 | 2026-08-07 | 1 | 27 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-08-10 | 2026-08-17 | 7 | 113 | zamknięta | TP | 30.4 |
| EURUSD | long | 2026-08-11 | 2026-08-14 | 3 | 74 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-08-12 | 2026-08-14 | 2 | 50 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-08-13 | 2026-08-14 | 1 | 26 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-08-17 | 2026-08-19 | 2 | 51 | zamknięta | TP | 30.4 |
| EURUSD | long | 2026-08-18 | 2026-08-19 | 1 | 25 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-08-20 | 2026-09-03 | 14 | 240 | zamknięta | czas | -79.9 |
| EURUSD | long | 2026-08-21 | 2026-09-04 | 14 | 240 | zamknięta | czas | -98.7 |
| EURUSD | long | 2026-08-24 | 2026-09-07 | 14 | 240 | zamknięta | czas | -40.3 |
| EURUSD | long | 2026-08-25 | 2026-09-08 | 14 | 240 | zamknięta | czas | -49.7 |
| EURUSD | long | 2026-08-26 | 2026-09-09 | 14 | 240 | zamknięta | czas | -21.3 |
| EURUSD | long | 2026-08-27 | 2026-09-10 | 14 | 240 | zamknięta | czas | -37.4 |
| EURUSD | long | 2026-08-28 | 2026-09-11 | 14 | 240 | zamknięta | czas | -40.1 |
| EURUSD | long | 2026-08-31 | 2026-09-03 | 3 | 75 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-09-01 | 2026-09-03 | 2 | 51 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-09-03 | 2026-09-03 | 0 | 7 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-09-04 | 2026-09-09 | 5 | 68 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-09-07 | 2026-09-09 | 2 | 51 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-09-08 | 2026-09-09 | 1 | 21 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-09-09 | 2026-09-23 | 14 | 240 | zamknięta | czas | -227.6 |
| EURUSD | long | 2026-09-10 | 2026-09-24 | 14 | 240 | zamknięta | czas | -261.7 |
| EURUSD | long | 2026-09-11 | 2026-09-25 | 14 | 240 | zamknięta | czas | -195.4 |
| EURUSD | long | 2026-09-14 | 2026-09-28 | 14 | 240 | zamknięta | czas | -179.4 |
| EURUSD | long | 2026-09-15 | 2026-09-29 | 14 | 240 | zamknięta | czas | -199.9 |
| EURUSD | long | 2026-09-16 | 2026-09-30 | 14 | 240 | zamknięta | czas | -184.5 |
| EURUSD | long | 2026-09-17 | 2026-10-01 | 14 | 240 | zamknięta | czas | -177.3 |
| EURUSD | long | 2026-09-18 | 2026-10-02 | 14 | 240 | zamknięta | czas | -210.8 |
| EURUSD | long | 2026-09-21 | 2026-10-05 | 14 | 240 | zamknięta | czas | -270.0 |
| EURUSD | long | 2026-09-22 | 2026-10-06 | 14 | 240 | zamknięta | czas | -208.8 |
| EURUSD | long | 2026-09-23 | 2026-10-07 | 14 | 240 | zamknięta | czas | -236.8 |
| EURUSD | long | 2026-09-24 | 2026-09-25 | 1 | 26 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-09-25 | 2026-10-09 | 14 | 240 | zamknięta | czas | -194.9 |
| EURUSD | long | 2026-09-28 | 2026-10-12 | 14 | 240 | zamknięta | czas | -199.3 |
| EURUSD | long | 2026-09-29 | 2026-09-30 | 1 | 27 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-09-30 | 2026-10-14 | 14 | 240 | zamknięta | czas | -233.6 |
| EURUSD | long | 2026-10-05 | 2026-10-06 | 1 | 22 | zamknięta | TP | 30.4 |
| EURUSD | long | 2026-10-07 | 2026-10-09 | 2 | 40 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-10-09 | 2026-10-16 | 7 | 116 | zamknięta | TP | 27.8 |
| EURUSD | long | 2026-10-12 | 2026-10-14 | 2 | 42 | zamknięta | TP | 30.4 |
| EURUSD | long | 2026-10-13 | 2026-10-14 | 1 | 17 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-10-14 | 2026-10-15 | 1 | 17 | zamknięta | TP | 30.4 |
| EURUSD | long | 2026-10-15 | 2026-10-16 | 1 | 22 | zamknięta | TP | 31.6 |
| EURUSD | long | 2026-10-16 | 2026-10-30 | 14 | 240 | zamknięta | czas | -106.4 |
| EURUSD | long | 2026-10-19 | 2026-10-20 | 1 | 29 | zamknięta | TP | 30.4 |
| EURUSD | long | 2026-10-21 | 2026-10-22 | 1 | 18 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-10-22 | 2026-11-04 | 13 | 203 | zamknięta | TP | 30.4 |
| EURUSD | long | 2026-10-23 | 2026-11-02 | 10 | 139 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-10-26 | 2026-11-02 | 7 | 116 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-10-27 | 2026-10-29 | 2 | 58 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-10-28 | 2026-10-28 | 0 | 8 | zamknięta | TP | 30.3 |
| EURUSD | long | 2026-10-29 | 2026-10-29 | 0 | 10 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-10-30 | 2026-11-02 | 3 | 20 | zamknięta | TP | 30.4 |
| EURUSD | long | 2026-11-02 | 2026-11-04 | 2 | 39 | zamknięta | TP | 30.4 |
| EURUSD | long | 2026-11-03 | 2026-11-04 | 1 | 14 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-11-04 | 2026-11-18 | 14 | 240 | zamknięta | czas | -272.7 |
| EURUSD | long | 2026-11-05 | 2026-11-19 | 14 | 240 | zamknięta | czas | -234.3 |
| EURUSD | long | 2026-11-06 | 2026-11-09 | 3 | 25 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-11-09 | 2026-11-09 | 0 | 9 | zamknięta | TP | 29.1 |
| EURUSD | long | 2026-11-10 | 2026-11-24 | 14 | 240 | zamknięta | czas | -251.1 |
| EURUSD | long | 2026-11-11 | 2026-11-25 | 14 | 240 | zamknięta | czas | -198.4 |
| EURUSD | long | 2026-11-12 | 2026-11-26 | 14 | 240 | zamknięta | czas | -119.2 |
| EURUSD | long | 2026-11-13 | 2026-11-27 | 14 | 240 | zamknięta | czas | -101.4 |
| EURUSD | long | 2026-11-16 | 2026-11-30 | 14 | 240 | zamknięta | czas | -121.9 |
| EURUSD | long | 2026-11-17 | 2026-11-17 | 0 | 7 | zamknięta | TP | 30.3 |
| EURUSD | long | 2026-11-18 | 2026-11-19 | 1 | 24 | zamknięta | TP | 29.1 |

Tabela pokazuje wszystkie otwarte i najdłuższe zamknięte (400 z 527); pełna lista: trades.parquet i tabela transakcji w dashboardzie (kolumny „dni” i „status”).

## Walidacja

- **Benchmark losowych wejść** (1000 losowań, te same pary, kierunki i wyjście): wynik -2.36 pips/transakcję, percentyl **30.6** (losowe: 5%=-6.02, mediana=-0.67, 95%=4.71).

- **Deflated Sharpe Ratio**: 0.277 (Sharpe na transakcję 0.046, próg przy 36 próbach 0.077).

- **PBO** (CSCV, 16 bloków, 36 wariantów): 0.581 — szansa, że najlepszy wariant IS wypada poniżej mediany poza próbą.

- **Walk-forward** (okna kotwiczone, wybór najlepszego wariantu przed każdym oknem): 298 transakcji, śr. -4.84 pips, -0.79 R.

- **Bootstrap 95%** średnich pipsów: całość [-8.88; 3.88], OOS [-42.54; -10.47].

- **Spread**: ×1 -2.36, ×1,5 -2.81, ×2 -3.26 pips/transakcję.

- TP i SL w tej samej świecy bez rozstrzygnięcia: 0.00% transakcji.

- **Noce (swap pominięty, O5)**: średnio 4.4 nocy na transakcję, 68% transakcji przez 21:00 UTC; wynik netto przy koszcie nocy 0,5 pipsa: -4.58, 1 pips: -6.80 pips/transakcję.

- **Korelacja z innymi strategiami** (D-075, tygodniowe sumy R najlepszego wariantu, min. 26 wspólnych tygodni): CRT v2 +0.21, Simple v2 +0.17, RSI 3 +0.16, RSI D1 +0.15, Alma v.1 +0.14, Gigant +0.14, RSI - Dzienne v.1 +0.13, clean average -0.12. Niska (|r| < 0,3) = dobry składnik księgi.

## Znane ograniczenia

- Dane: świece H1 Yahoo (jedno źródło, D-039) — historia od ok. 2 lat wstecz i rośnie; krótka historia = mało transakcji w OOS, a wyniki są wrażliwe na jeden reżim rynku. Yahoo nie podaje bid/ask ani wolumenu.

- Swapy: tabela 0 (O5: swapy = 0, tabela niewypełniona) (D-075; przy 0 — pominięte, O5). Spread stały z tabeli. TP i SL w tej samej świecy H1 — przyjmowany SL (brak danych wewnątrz świecy).

- Kapitał: zwrot liczony na nominale w walucie kwotowanej (dla EUR/GBP, EUR/JPY, USD/JPY, USD/CHF, USD/CAD przybliżenie — pomija zmianę kursu przeliczenia w trakcie transakcji).

- Benchmark losowy nie stosuje reguły jednej pozycji na parę.

## Kod strategii

```python

HYPOTHESIS = """Codziennie o 12:00 czasu polskiego otwieramy na EUR/USD pozycję long i pozycję short (0,01 lota ≈ 39 USD depozytu).
Każda ma tylko mały cel zysku (TP w pipsach) i nie ma stopu cenowego — gdy w ciągu ok. 4 tygodni nie dojdzie do TP,
zamykamy po cenie rynkowej. Szukamy TP, przy którym suma zysków z celów przewyższa straty z pozycji zamykanych po czasie
(EUR/USD przez większość czasu oscyluje, więc mały cel zwykle zostaje osiągnięty w kilka dni)."""

SIDES = ["long", "short"]                 # dwie transakcje dziennie = wariant long + wariant short (sumuj oba)
TP_PIPS = [5, 10, 15, 20, 30, 50]
PARAMS = {"side": SIDES, "tp": TP_PIPS}   # 2 × 6 = 12 wariantów wejścia

# „SL czasowy”: zamknięcie po cenie rynkowej po 120 / 240 / 480 świecach H1 (≈ 1 / 2 / 4 tygodnie handlu; 480 = maksimum silnika)
EXITS = [{"kind": "level", "cap": 120}, {"kind": "level", "cap": 240}, {"kind": "level", "cap": 480}]
SIZING = [0.4]      # 0,01 lota EUR/USD ≈ 1 160 USD nominału / 30 ≈ 39 USD ≈ 0,4% kapitału 10 000 USD
PYRAMID = 25        # nowa pozycja codziennie, choć poprzednie jeszcze trwają (do ~20 naraz przy 4 tygodniach)
EXPLORE = False     # reguła stała: codziennie o 12:00, bez filtrów


def _is_signal_bar(df):
    # sygnał na świecy otwartej o 11:00 czasu polskiego (zamyka się o 12:00) → wejście na open świecy 12:00 (B1)
    return pd.Series(df.index.tz_convert("Europe/Warsaw").hour == 11, index=df.index)


def signals(df, p, ind):
    if df.attrs.get("pair") != "EURUSD":
        return pd.Series(0, index=df.index, dtype="int8")
    d = 1 if p["side"] == "long" else -1
    return (_is_signal_bar(df).astype("int8") * d).astype("int8")


def levels(df, p, ind):
    d = 1 if p["side"] == "long" else -1
    tp = df.close + d * p["tp"] * 0.0001     # close świecy 11:00 ≈ open świecy 12:00 (cena wejścia)
    return pd.DataFrame({"tp": tp, "sl": np.nan}, index=df.index)

```

## Pytania do recenzenta

1. Czy OOS i walk-forward potwierdzają IS, czy najlepszy wariant to efekt przeszukania?

2. Czy sąsiednie warianty (podobne TP/SL) dają podobny wynik — płaskowyż czy pojedynczy pik?

3. Czy wynik nie opiera się na jednej parze lub jednym roku?

4. Co w kodzie wejścia może być dopasowane do historii?
