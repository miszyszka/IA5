# Raport strategii: z szerokiego przeszukania H1

Run `20261130-214151` · silnik 0.15.0 · kod `52222003c5ba7693` · dane `ef44d42c3ab870c9`

## Werdykt: 🔴 CZERWONY — brak przewagi

| test | wynik | wartość |
|---|---|---|
| expectancy netto OOS > 0 | ✘ | -27.29 |
| percentyl benchmarku ≥ 95 | ✘ | 90.50 |
| PBO < 0,3 | ✘ | 0.96 |
| DSR ≥ 0,95 | ✘ | 0.44 |
| dodatni przy spreadzie ×1,5 | ✔ | 26.27 |

## Hipoteza

Wersja H1 (wykonanie sygnału dziennego o 12:00, research/szukanie_h1/). Z szerokiego przeszukania (230 tys. reguł D1, ocena na miesięcznych wynikach portfela, przebiegi zerowe,
research/szukanie_d1/). Waluta silna od 2–12 miesięcy, która chwilowo mocno spadła poniżej swojej krótkiej średniej, częściej
wraca do średniej, niż spada dalej — i lustrzanie dla słabej waluty, która chwilowo wzrosła. Płatnik: krótkie ruchy przeciw
trendowi to głównie realizacja zysków i zamykanie pozycji; duzi gracze trzymający trend dokupują na cofnięciu.
Wyjście: cel = średnia z dnia sygnału (powrót do średniej), bez stopu cenowego, najwyżej 20 dni handlu.
Trend 20-dniowy w przeszukaniu NIE działał — tylko 60–250 dni. Wersje = środek płaskowyżu, wybrane przed testem 2022–2026.

## Dane i model wykonania

- Pary: AUDUSD, EURGBP, EURJPY, EURUSD, GBPUSD, USDCAD, USDCHF, USDJPY; świece D1 od 2024-10-28 do 2026-11-30; źródło: yahoo.

- In-sample do 2026-05-23, out-of-sample (ostatnie 25%) od tej daty. Ranking i wybór wariantu tylko po IS. OOS tego okresu widziało już 10 wersji kodu strategii i 15 kandydatów eksploracji; ta strategia: 1 wersji. To dużo — OOS traci czystość; prawdziwym testem jest forward od zamrożenia (W4).

- Sygnał na zamknięciu dnia (D1, D-058), wejście na open świecy H1 o 12:00 czasu polskiego następnego dnia handlu (EXECUTE = H1, D-075); wyjścia na świecach H1, liczenie tylko w okresie świec H1; wyjście na dowolnej świecy, także po nocy i weekendzie (D-032). TP i SL w tej samej świecy: przyjęty SL (pesymistycznie — świece D1 nie mówią, co padło pierwsze; transakcja z flagą `ambiguous`, B5) — na świecach dziennych ten pesymizm jest większy niż na H1: ciasne TP/SL w ATR dziennym często mieszczą się w jednej świecy..

- Spread raz na transakcję (pips): EURUSD 0.9, USDJPY 1.4, GBPUSD 1.5, EURGBP 1.7, AUDUSD 1.7, USDCHF 1.9, USDCAD 2, EURJPY 2.1. Swapy pominięte (O5) — liczba nocy i stres „koszt nocy” w walidacji (D-054).

- Jedna pozycja na parę naraz (B8).

- Świece H1 Yahoo po warstwie czyszczenia (D8, D-039): AUDUSD: odrzucone 0, uzupełnione 102 (luki ≤ 3 h), 3 przerw w danych (99 h); EURGBP: odrzucone 0, uzupełnione 101 (luki ≤ 3 h), 3 przerw w danych (98 h); EURJPY: odrzucone 0, uzupełnione 101 (luki ≤ 3 h), 3 przerw w danych (98 h); EURUSD: odrzucone 0, uzupełnione 103 (luki ≤ 3 h), 3 przerw w danych (98 h); GBPUSD: odrzucone 0, uzupełnione 102 (luki ≤ 3 h), 3 przerw w danych (98 h); USDCAD: odrzucone 0, uzupełnione 105 (luki ≤ 3 h), 3 przerw w danych (99 h); USDCHF: odrzucone 0, uzupełnione 104 (luki ≤ 3 h), 4 przerw w danych (98 h); USDJPY: odrzucone 0, uzupełnione 105 (luki ≤ 3 h), 3 przerw w danych (99 h). Transakcja nachodząca na przerwę w danych albo na świecę uzupełnioną jest anulowana; weekendy, święta i godziny, których brakuje we wszystkich parach, nie są przerwą (B12).

- Kapitał 10,000 USD, dźwignia 30:1, depozyt na pozycję: 2%, 5%, 10%; suma depozytów ≤ 100% kapitału.

- Zasady portfela (D-075): najwyżej 3 pozycji w jedną stronę na walutę.

## Skala przeszukiwania

- **Przetestowane warianty: 6** (6 wejścia × 1 wyjść).

- Pominięte sygnały, średnio na wariant: 83 (limit otwartych pozycji w parze), 0.5 (brak danych do wyjścia); 0 wejść w rozgrzewce ATR, 0 sygnałów poza oknem 07:00–17:00 czasu polskiego (B11), anulowane transakcje, średnio na wariant: 5.2 (przerwa w dostępie do danych), 0.0 (sygnał, wejście lub wyjście na świecy uzupełnionej) — D-032.

## Top 10 wariantów (ranking po IS, min. 30 transakcji IS)

| # | wyjście | parametry | IS trans. | IS śr. R | IS śr. pips | IS win % | OOS trans. | OOS śr. R | OOS śr. pips |
|---|---|---|---|---|---|---|---|---|---|
| 1 | poziomy TP/SL ze strategii, max 480 | cfg=4 | 50 | 3.42 | 42.32 | 74.0 | 14 | -4.16 | -27.29 |
| 2 | poziomy TP/SL ze strategii, max 480 | cfg=0 | 41 | 2.49 | 43.60 | 80.5 | 14 | -1.11 | -16.53 |
| 3 | poziomy TP/SL ze strategii, max 480 | cfg=2 | 86 | 1.89 | 26.00 | 76.7 | 9 | 3.88 | 43.32 |
| 4 | poziomy TP/SL ze strategii, max 480 | cfg=3 | 38 | -2.44 | -40.98 | 52.6 | 2 | 2.43 | 23.48 |

## Najlepszy wariant IS: poziomy TP/SL ze strategii, max 480 (cfg=4)

### Według pary

| para | transakcje | śr. pips | suma pips | win % |
|---|---|---|---|---|
| AUDUSD | 10 | 13.7 | 137.1 | 70.0 |
| EURGBP | 10 | 24.5 | 245.1 | 80.0 |
| EURJPY | 7 | 35.0 | 245.2 | 85.7 |
| EURUSD | 9 | 108.9 | 980.0 | 77.8 |
| GBPUSD | 8 | -47.6 | -380.5 | 62.5 |
| USDCAD | 7 | -56.3 | -394.0 | 42.9 |
| USDCHF | 8 | 66.2 | 529.8 | 75.0 |
| USDJPY | 5 | 74.3 | 371.3 | 60.0 |

### Według roku

| rok | transakcje | śr. pips | suma pips | win % |
|---|---|---|---|---|
| 2024 | 4 | 121.0 | 483.9 | 100.0 |
| 2025 | 38 | 40.0 | 1 518.4 | 68.4 |
| 2026 | 22 | -12.2 | -268.3 | 68.2 |

### IS i OOS

| próba | transakcje | śr. pips | suma pips | win % |
|---|---|---|---|---|
| IS | 50 | 42.3 | 2 116.2 | 74.0 |
| OOS | 14 | -27.3 | -382.1 | 57.1 |

### Kapitał

| depozyt | kapitał końcowy | zwrot % | CAGR % | max obsunięcie % | obsunięcie z otwartymi (MAE) % | Sharpe | pominięte (depozyt) | pominięte (limit walut) | pominięte (hamulec) |
|---|---|---|---|---|---|---|---|---|---|
| 2.0% | 10 846 | 8.5 | 4.0 | -6.1 | -6.5 | 0.67 | 0 | 6 | 0 |
| 5.0% | 12 054 | 20.5 | 9.4 | -14.9 | -15.7 | 0.66 | 0 | 6 | 0 |
| 10.0% | 13 856 | 38.6 | 17.0 | -28.2 | -29.7 | 0.65 | 0 | 6 | 0 |

### Czas trwania transakcji i pozycje otwarte (D-062)

Dni = dni kalendarzowe od wejścia (open świecy) do wyjścia. Pozycja **OTWARTA** nie zamknęła się do końca danych (2026-11-27): jej „wyjście” to wycena po ostatnim close, a dni liczą się do tej daty. Zamknięte: **64**, otwarte: **0** (razem 64).

| grupa | transakcje | min | mediana | średnia | p90 | max | śr. pips netto | suma pips netto |
|---|---|---|---|---|---|---|---|---|
| zamknięte | 64 | 0 | 10 | 13 | 28 | 30 | 27.1 | 1 734 |
| OTWARTE na koniec danych | 0 | — | — | — | — | — | — | — |
| wszystkie | 64 | 0 | 10 | 13 | 28 | 30 | 27.1 | 1 734 |

| para | kier. | wejście | wyjście / stan na | dni | dni handlu | status | powód | pips netto |
|---|---|---|---|---|---|---|---|---|
| EURGBP | short | 2024-10-31 | 2024-11-06 | 6 | 87 | zamknięta | TP | 15.6 |
| GBPUSD | short | 2024-11-28 | 2024-12-27 | 29 | 480 | zamknięta | czas | 82.3 |
| EURUSD | short | 2024-12-02 | 2024-12-31 | 29 | 480 | zamknięta | czas | 165.9 |
| USDCHF | long | 2024-12-02 | 2024-12-31 | 29 | 480 | zamknięta | czas | 220.1 |
| USDJPY | long | 2025-01-14 | 2025-02-11 | 28 | 480 | zamknięta | czas | -540.9 |
| AUDUSD | short | 2025-01-16 | 2025-01-16 | 0 | 1 | zamknięta | TP | -19.3 |
| USDCAD | long | 2025-01-16 | 2025-01-16 | 0 | 1 | zamknięta | TP | -2.3 |
| USDCHF | long | 2025-01-21 | 2025-01-21 | 0 | 1 | zamknięta | TP | -32.3 |
| AUDUSD | short | 2025-01-22 | 2025-01-29 | 7 | 121 | zamknięta | TP | 69.1 |
| EURUSD | short | 2025-01-22 | 2025-02-03 | 12 | 179 | zamknięta | TP | 107.3 |
| GBPUSD | short | 2025-01-27 | 2025-02-03 | 7 | 108 | zamknięta | TP | 134.2 |
| USDCHF | long | 2025-01-27 | 2025-01-29 | 2 | 57 | zamknięta | TP | 105.8 |
| AUDUSD | short | 2025-02-06 | 2025-02-28 | 22 | 368 | zamknięta | TP | 30.5 |
| EURGBP | long | 2025-02-06 | 2025-03-06 | 28 | 476 | zamknięta | TP | 45.7 |
| GBPUSD | short | 2025-02-06 | 2025-02-11 | 5 | 62 | zamknięta | TP | 66.9 |
| USDCHF | long | 2025-02-06 | 2025-02-07 | 1 | 27 | zamknięta | TP | 35.8 |
| USDCAD | long | 2025-02-07 | 2025-02-27 | 20 | 335 | zamknięta | TP | 53.2 |
| EURJPY | short | 2025-02-14 | 2025-03-14 | 28 | 480 | zamknięta | czas | -183.6 |
| USDJPY | short | 2025-03-18 | 2025-04-15 | 28 | 480 | zamknięta | czas | 644.7 |
| EURUSD | long | 2025-03-24 | 2025-04-21 | 28 | 480 | zamknięta | czas | 673.3 |
| EURGBP | long | 2025-03-25 | 2025-04-22 | 28 | 480 | zamknięta | czas | 211.9 |
| GBPUSD | long | 2025-04-08 | 2025-04-10 | 2 | 51 | zamknięta | TP | 197.2 |
| EURGBP | long | 2025-04-24 | 2025-05-22 | 28 | 480 | zamknięta | czas | -156.2 |
| USDJPY | short | 2025-05-02 | 2025-05-02 | 0 | 1 | zamknięta | TP | -12.1 |
| EURUSD | long | 2025-05-09 | 2025-05-09 | 0 | 2 | zamknięta | TP | 10.2 |
| USDCAD | short | 2025-05-09 | 2025-05-21 | 12 | 189 | zamknięta | TP | 48.1 |
| USDCHF | short | 2025-05-09 | 2025-05-09 | 0 | 5 | zamknięta | TP | 34.0 |
| USDJPY | short | 2025-05-09 | 2025-05-21 | 12 | 182 | zamknięta | TP | 147.9 |
| USDCHF | short | 2025-05-12 | 2025-05-20 | 8 | 155 | zamknięta | TP | 172.5 |
| EURUSD | long | 2025-05-13 | 2025-05-19 | 6 | 95 | zamknięta | TP | 172.1 |
| GBPUSD | long | 2025-05-13 | 2025-05-13 | 0 | 6 | zamknięta | TP | 52.6 |
| EURGBP | long | 2025-05-26 | 2025-06-10 | 15 | 259 | zamknięta | TP | 63.0 |
| USDCAD | short | 2025-06-19 | 2025-07-17 | 28 | 480 | zamknięta | czas | -41.5 |
| AUDUSD | long | 2025-07-08 | 2025-07-08 | 0 | 1 | zamknięta | TP | -18.4 |
| GBPUSD | long | 2025-07-08 | 2025-08-05 | 28 | 480 | zamknięta | czas | -287.0 |
| EURUSD | long | 2025-07-11 | 2025-08-08 | 28 | 480 | zamknięta | czas | -41.8 |
| EURGBP | long | 2025-07-31 | 2025-07-31 | 0 | 5 | zamknięta | TP | 12.7 |
| EURGBP | long | 2025-08-12 | 2025-09-02 | 21 | 352 | zamknięta | TP | 54.5 |
| EURJPY | long | 2025-08-26 | 2025-08-26 | 0 | 1 | zamknięta | TP | 2.7 |
| EURJPY | long | 2025-08-27 | 2025-08-27 | 0 | 4 | zamknięta | TP | 15.1 |
| EURJPY | long | 2025-08-28 | 2025-08-28 | 0 | 3 | zamknięta | TP | 28.9 |
| GBPUSD | short | 2025-11-26 | 2025-12-24 | 28 | 480 | zamknięta | czas | -336.1 |
| USDJPY | long | 2025-12-03 | 2026-01-02 | 30 | 480 | zamknięta | czas | 131.7 |
| EURGBP | short | 2026-02-11 | 2026-03-06 | 23 | 402 | zamknięta | TP | 17.3 |
| GBPUSD | long | 2026-02-18 | 2026-03-18 | 28 | 480 | zamknięta | czas | -290.6 |
| USDCAD | short | 2026-02-19 | 2026-02-27 | 8 | 147 | zamknięta | TP | 43.4 |
| AUDUSD | long | 2026-03-04 | 2026-03-04 | 0 | 2 | zamknięta | TP | 11.0 |
| AUDUSD | long | 2026-03-06 | 2026-03-09 | 3 | 31 | zamknięta | TP | 54.5 |
| AUDUSD | long | 2026-03-16 | 2026-03-16 | 0 | 4 | zamknięta | TP | 23.4 |
| AUDUSD | long | 2026-03-26 | 2026-04-08 | 12 | 202 | zamknięta | TP | 123.0 |
| USDCHF | long | 2026-07-06 | 2026-07-06 | 0 | 1 | zamknięta | TP | -27.5 |
| EURJPY | short | 2026-07-10 | 2026-07-10 | 0 | 1 | zamknięta | TP | 1.3 |
| EURUSD | short | 2026-07-16 | 2026-07-20 | 4 | 51 | zamknięta | TP | 49.6 |
| USDCAD | long | 2026-07-16 | 2026-08-13 | 28 | 480 | zamknięta | czas | -105.4 |
| AUDUSD | short | 2026-07-17 | 2026-07-29 | 12 | 187 | zamknięta | TP | 27.8 |
| EURGBP | short | 2026-07-23 | 2026-08-20 | 28 | 480 | zamknięta | czas | -30.8 |
| EURUSD | short | 2026-07-30 | 2026-08-27 | 28 | 480 | zamknięta | czas | -185.3 |
| USDCHF | long | 2026-07-31 | 2026-07-31 | 0 | 3 | zamknięta | TP | 21.5 |
| AUDUSD | short | 2026-08-06 | 2026-09-03 | 28 | 480 | zamknięta | czas | -164.7 |
| USDCAD | short | 2026-09-14 | 2026-10-12 | 28 | 480 | zamknięta | czas | -389.6 |
| EURJPY | short | 2026-09-22 | 2026-10-20 | 28 | 480 | zamknięta | czas | 237.9 |
| EURJPY | short | 2026-11-04 | 2026-11-05 | 2 | 35 | zamknięta | TP | 142.9 |
| EURUSD | short | 2026-11-05 | 2026-11-06 | 1 | 18 | zamknięta | TP | 28.8 |
| EURGBP | short | 2026-11-20 | 2026-11-27 | 7 | 117 | zamknięta | TP | 11.4 |

## Walidacja

- **Benchmark losowych wejść** (1000 losowań, te same pary, kierunki i wyjście): wynik 27.09 pips/transakcję, percentyl **90.5** (losowe: 5%=-29.39, mediana=1.20, 95%=33.59).

- **Deflated Sharpe Ratio**: 0.442 (Sharpe na transakcję 0.290, próg przy 4 próbach 0.309).

- **PBO** (CSCV, 16 bloków, 5 wariantów): 0.955 — szansa, że najlepszy wariant IS wypada poniżej mediany poza próbą.

- **Walk-forward** (okna kotwiczone, wybór najlepszego wariantu przed każdym oknem): 23 transakcji, śr. -26.28 pips, -3.16 R.

- **Bootstrap 95%** średnich pipsów: całość [-17.14; 72.92], OOS [-106.61; 45.20].

- **Spread**: ×1 27.09, ×1,5 26.27, ×2 25.45 pips/transakcję.

- TP i SL w tej samej świecy bez rozstrzygnięcia: 0.00% transakcji.

- **Noce (swap pominięty, O5)**: średnio 13.3 nocy na transakcję, 73% transakcji przez 21:00 UTC; wynik netto przy koszcie nocy 0,5 pipsa: 20.43, 1 pips: 13.77 pips/transakcję.

- **Korelacja z innymi strategiami** (D-075, tygodniowe sumy R najlepszego wariantu, min. 26 wspólnych tygodni): 4H +0.34, power of 3 +0.34, simple +0.26, RSI jedna para +0.15, Combined 1 +0.15, D5 -0.14, RSI 2 +0.14 (zamrożona), RSI w wyraźnym trendzie +0.13. Niska (|r| < 0,3) = dobry składnik księgi.

## Znane ograniczenia

- Dane: świece dzienne Yahoo (D-058) — historia od ok. 2003; stara historia Yahoo ma pojedyncze brakujące dni i świece płaskie (odrzucone w warstwie czyszczenia). Yahoo nie podaje bid/ask ani wolumenu.

- Swapy: tabela 0 (O5: swapy = 0, tabela niewypełniona) (D-075; przy 0 — pominięte, O5). Spread stały z tabeli. TP i SL w tej samej świecy D1 — przyjmowany SL (brak danych wewnątrz świecy).

- Kapitał: zwrot liczony na nominale w walucie kwotowanej (dla EUR/GBP, EUR/JPY, USD/JPY, USD/CHF, USD/CAD przybliżenie — pomija zmianę kursu przeliczenia w trakcie transakcji).

- Benchmark losowy nie stosuje reguły jednej pozycji na parę.

## Kod strategii

```python

TIMEFRAME = "D1"   # sygnał z zamkniętego dnia (reguła z 20 lat D1)
EXECUTE = "H1"     # wejście i wyjścia na świecach godzinowych (D-075)
ENTRY_HOUR = 12    # wejście o 12:00 czasu polskiego następnego dnia handlu

HYPOTHESIS = """Wersja H1 (wykonanie sygnału dziennego o 12:00, research/szukanie_h1/). Z szerokiego przeszukania (230 tys. reguł D1, ocena na miesięcznych wynikach portfela, przebiegi zerowe,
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

EXITS = [{"kind": "level", "cap": 480}]  # TP = średnia z dnia sygnału, bez SL, najwyżej 480 świec H1 (≈ 20 dni handlu)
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
