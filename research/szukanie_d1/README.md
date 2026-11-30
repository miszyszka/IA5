# Szerokie przeszukanie D1 — 2026-11-30

Na prośbę Michała („pomyśl dużo szerzej, setki tysięcy pomysłów, drąż tam, gdzie działa”). Dane: świece D1 Yahoo z gałęzi
`data` po tej samej warstwie czyszczenia co silnik (`build.py` → `ready.build_d1`), 8 par, 2003–2026.
To **badanie hipotez** (D-036/D7): wynik liczy dopiero silnik na Macu.

## Metoda
1. `search2.py` — 139 warunków (zmiany ceny 1–250 dni, odległość od SMA 5–200, RSI 2–14, IBS, zakres, zmienność, ER,
   serie, wybicia, Donchian, trend SMA200/50, świeca wewnętrzna, NR7, kalendarz, **siła walut 5–250 dni**) pojedynczo i
   parami × trzymanie 1/2/3/5/10/20 dni × long / short / symetryczne (long na dole + short na górze, bez dryfu dolara)
   = **229 728 reguł**, te same zasady na 8 parach, jedna pozycja naraz.
   Ocena na **miesięcznym wyniku portfela** (suma R, R = ruch / ATR20, po spreadzie) — pary ruszają się razem, więc t z
   transakcji byłoby zawyżone. Sito: odkrycie 2005–2014 t ≥ 3 i potwierdzenie 2015–2021 t ≥ 2.
2. **Przebiegi zerowe** (20×): przyszłe wyniki przesunięte o losowy, wspólny dla par odstęp dat. Prawdziwe dane:
   **19 reguł** przez sito; zerowe: mediana 0, średnio 1,1, max 17. (Pierwsza wersja z t z transakcji: 6 vs zerowe
   średnio 4,5, max 63 — nieodróżnialne od szczęścia; dlatego ocena miesięczna.)
3. Wszystkie 19 to jedna rodzina: **cofnięcie w trendzie waluty** — waluta silna 2–12 miesięcy (siła walut albo
   zmiana ceny 60–250 dni) chwilowo daleko pod średnią 10–20 dni → long; lustro → short. Działa przy każdym H 1–10.
4. `drill.py` — 8 008 konfiguracji rodziny (7 miar trendu × 4 progi × 9 miar cofnięcia × 4 progi × 8 wyjść), symulacja
   transakcji (SL przed TP w tej samej świecy). Wnioski: wyjście **„powrót do średniej”** zdecydowanie najlepsze
   (mediana min(t) 1,0 vs ≤ 0,5 dla czasu i TP/SL w ATR); trend 20-dniowy **nie działa** (mediana −0,66);
   cofnięcie najlepiej mierzone odległością od SMA10/20. Najlepsze: 18–22 z 23 lat na plusie, 8/8 par.
5. `final.py` — 6 reguł ze środka płaskowyżu wybranych przed otwarciem lat **2022–2026** (odłożonych przez kroki 1–4),
   dwa wyjścia (powrót do średniej na zamknięciu / TP = SMA z dnia sygnału, jak `level` w silniku), otwarte raz:

| rule                     | exit   |   n0 |   m0 |   t0 |   n1 |   m1 |   t1 |   n2 |   m2 |   t2 | lata+   |   pary+ |
|:-------------------------|:-------|-----:|-----:|-----:|-----:|-----:|-----:|-----:|-----:|-----:|:--------|--------:|
| ret60≥0.8 & dsma20≤0.3   | sma    |  251 | 0.36 | 2.78 |  169 | 0.45 | 3.66 |  120 | 0.18 | 0.85 | 22/23   |       8 |
| ret60≥0.8 & dsma20≤0.3   | level  |  293 | 0.3  | 2.73 |  197 | 0.31 | 3.09 |  140 | 0.14 | 0.76 | 22/23   |       8 |
| sila60≥0.7 & dsma20≤0.1  | sma    |  140 | 0.65 | 3.51 |   81 | 0.79 | 2.96 |   71 | 0.25 | 0.72 | 19/21   |       8 |
| sila60≥0.7 & dsma20≤0.1  | level  |  145 | 0.65 | 3.34 |   85 | 0.71 | 2.61 |   73 | 0.26 | 0.62 | 19/21   |       7 |
| sila250≥0.8 & dsma10≤0.2 | sma    |  468 | 0.27 | 2.98 |  355 | 0.27 | 2.41 |  225 | 0.22 | 1.33 | 21/23   |       7 |
| sila250≥0.8 & dsma10≤0.2 | level  |  475 | 0.24 | 2    |  357 | 0.22 | 1.69 |  227 | 0.35 | 1.82 | 18/23   |       7 |
| ret250≥0.9 & ret3≤0.1    | sma    |  342 | 0.26 | 2.8  |  239 | 0.33 | 2.83 |  145 | 0.11 | 0.85 | 18/23   |       8 |
| ret250≥0.9 & ret3≤0.1    | level  |  258 | 0.34 | 2.96 |  166 | 0.37 | 3.4  |  104 | 0.18 | 0.86 | 19/22   |       7 |
| ret60≥0.8 & rsi3≤0.25    | sma    |  376 | 0.28 | 3.3  |  254 | 0.27 | 2.74 |  192 | 0.14 | 0.99 | 21/24   |       8 |
| ret60≥0.8 & rsi3≤0.25    | level  |  339 | 0.24 | 3.06 |  231 | 0.19 | 1.98 |  178 | 0.11 | 0.82 | 19/23   |       8 |
| ret120≥0.7 & dsma10≤0.05 | sma    |  175 | 0.46 | 2.68 |  120 | 0.38 | 2.61 |   85 | 0.16 | 0.63 | 18/23   |       7 |
| ret120≥0.7 & dsma10≤0.05 | level  |  169 | 0.67 | 2.6  |  116 | 0.36 | 1.65 |   84 | 0.12 | 0.39 | 20/23   |       7 |

(m = średnio R na transakcję, t z miesięcy; 0 = 2005–2014, 1 = 2015–2021, 2 = 2022–2026.)

## Wniosek
Wszystkie 12 wersji dodatnie na odłożonych latach, przewaga ok. połowy z lat 2005–2021, pojedynczo jeszcze nieistotna
(t 0,4–1,8). Obiecujące, nie udowodnione. Strategia: `strategies/examples/cofniecie_w_trendzie_waluty.py`.
Uwaga: OOS silnika (ostatnie 25% D1, ok. od 2021) pokrywa się z latami 2022–2026, które tu już raz otwarto —
rozstrzyga forward test po zamrożeniu (W4).
