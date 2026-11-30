# STATUS — stan prac IA5

Aktualizowany na koniec każdej sesji (zasada G5 w `CLAUDE.md`).

## 2026-11-30 — przeszukanie H1 (187 tys. reguł + 28 testów z góry), strategia „cofnięcie w trendzie waluty H1”, CLAUDE.md 0.76

- Przeszukanie H1 na ślepo nieodróżnialne od przebiegów zerowych; sygnał D1 wykonany na H1 o 8/12/16: 18/18 dodatnich; mechanizm w skali godzin i zakres Azji ujemne. Zrobione: `research/szukanie_h1/`, `strategies/examples/cofniecie_w_trendzie_waluty_h1.py`. Następne: liczenie na Macu obu wersji, porównanie i korelacja.

## 2026-11-30 — szerokie przeszukanie D1 (230 tys. reguł + 8 tys. drążenia), strategia „cofnięcie w trendzie waluty”, CLAUDE.md 0.75

- v3 mały TP (EUR/USD, z-score) — do policzenia. Zrobione: `research/szukanie_d1/` (ocena miesięczna, przebiegi zerowe: 19 vs mediana 0), `strategies/examples/cofniecie_w_trendzie_waluty.py`. Lata 2022–2026 otwarte raz: 12/12 wersji dodatnich, przewaga ~½ z IS. Następne: liczenie na Macu, zamrożenie i forward.

## 2026-11-30 — strategia v3 mały TP na D1: powrót po odjechaniu od średniej, CLAUDE.md 0.74

- v2 (kierunek z nachylenia SMA, 8/12/16) 🔴: wejścia na końcu ruchów, serie strat. Zrobione: `strategies/examples/eurusd_d1_maly_tp_powrot.py` (20 lat D1, z-score 10 dni, filtr ER albo SMA100). Następne: liczenie na Macu.

## 2026-11-30 — strategia v2 EUR/USD 8/12/16 z kierunkiem z SMA D1, PYRAMID do 70 (D-080), CLAUDE.md 0.73

- Zrobione: `strategies/examples/eurusd_3x_tp_trend_sma.py` (v1 🔴: brak przewagi, wynik zależał od trendu). Następne: liczenie na Macu po `git pull`.

## 2026-11-30 — strategia EUR/USD 12:00: mały TP + wyjście po czasie, PYRAMID do 30 (D-079), CLAUDE.md 0.72

- Zrobione: `strategies/examples/eurusd_12_tp_czas.py`, `MAX_PYRAMID = 30`. Następne: Michał wkleja strategię do dashboardu i ocenia raport (wariant long + short dla tego samego TP i limitu czasu razem).

## 2026-11-30 — REV: wykresy wartości konta i wypłata kapitału (D-078), CLAUDE.md 0.71

**Zrobione (na prośbę Michała)**
- Trzy wykresy w REV, dzień po dniu: (1) wartość konta po przewalutowaniu na PLN po kursie z danego dnia, (2) gdyby cały kapitał leżał w złotówkach, (3) złotówki z 2% rocznie i dzienną kapitalizacją. Przy każdym: wartość teraz i różnica wobec konta.
- Panel „Wpłata i wypłata kapitału” (przełącznik Wpłacam / Wypłacam, „całe saldo”, potwierdzenie, usuwanie z historii, CSV).
- `rev/state.json` ma nowe pole `fx_hist` (dzienne kursy do PLN, ~800 dni); liczy je `ia5 live` w Actions co godzinę, wykresy liczy strona.
- Data „od” przy wykresach: domyślnie dzień pierwszego wejścia na REV z saldami, można cofnąć.
- Testy: `tests/web/rev.test.mjs` (wypłata, trzy krzywe na policzonym przykładzie), `tests/test_rev_live.py::test_fx_hist_…`.

**Do zrobienia przez Michała:** `git pull` na Macu + restart `ia5 start` (Actions policzą `fx_hist` same po wdrożeniu); wykresy pojawią się po pierwszym przeliczeniu. Zmiany kapitału wpisuj we wpłacie/wypłacie, nie w saldach.

**Znane ograniczenia:** wykres kończy się na ostatnim zamkniętym dniu; wpłata dziś pojawi się na wykresie po zamknięciu dnia; widok w przeglądarce nie był sprawdzony na żywej stronie (tylko logika w testach).

## 2026-11-29 — REV: dodatkowy kapitał (D-077), CLAUDE.md 0.70

**Zrobione (na prośbę Michała: „w oknie REV musi też być opcja dodania dodatkowego kapitału”)**
- Nowy panel **Dodatkowy kapitał** w zakładce REV (między „Moje waluty” a „Zapisz przewalutowanie”): kwota + waluta, podgląd „saldo przed → po” i wartość w zł, okno potwierdzenia.
- Wpłata zwiększa saldo, a plan przewalutowań („Przepływy…”) i pierścień zgodności przeliczają się od razu.
- Zapis jako element `tx` z `type: "dep"` — **bez zmiany reguł Firestore** i bez nowych pól; widoczne w „Moje przewalutowania” („wpłata kapitału”), w CSV, usuwalne (✕ cofa saldo; blokada, gdy waluta spadłaby poniżej zera).
- Test: `tests/web/rev.test.mjs` (wpłata, cofnięcie, walidacja, CSV, naprawa zapisu).

**Do zrobienia przez Michała:** `git pull` (strona wdroży się sama po pushu).

**Znane ograniczenia:** brak „wypłaty” (usunięcie wpłaty cofa saldo); 2 testy `metrics.test.mjs` wymagają fixture z Pythona — w tej sesji go nie było, nie dotyczą REV.

## 2026-11-28 — zakładka Zasięg: prognoza zasięgu ruchu i wybicia z ściśnięcia (D-076), CLAUDE.md 0.69, STRATEGIE.md 0.53

**Zrobione (na prośbę Michała: „zakładka, która pokazuje przewidywany zakres ruchu… sygnały wybicia po konwergencjach z TP 3 × SL”)**
- `ind.range_forecast` (model HAR na dziennych zakresach, pasmo 80%, bez look-ahead), `ind.realized_range` (tylko do pomiaru), `ind.squeeze` (pudełko 24 h, percentyl wysokości).
- Strategia `strategies/examples/zasieg_wybicie.py` — wybicie z ściśnięcia na H1, SL za drugą stroną pudełka (albo w połowie, gdy cel byłby za daleko), TP = 2 / 3 / 4 × SL, wejście tylko gdy cel mieści się w prognozie 3 dni; 3 warianty; kontrola OK.
- `runner/ia5/zasieg.py` + `handle_zasieg` — co godzinę w Actions (`ia5 live`), Mac zapasowo → `range/state.json`.
- Zakładka **Zasięg**: karty par (zasięg 1/3/5 dni, ściśnięcie, poziomy wybicia), wykres prognozy wobec rzeczywistości, sygnały z 7 dni z wynikiem; sprawdzona w przeglądarce na danych syntetycznych.
- Testy: `test_range_d076.py`, `test_zasieg_d076.py` (reguła zakładki = kod strategii), `tests/web/zasieg.test.mjs`.

**Do zrobienia przez Michała**
1. Nic na Macu nie jest konieczne — zakładkę policzy GitHub Actions po najbliższej pełnej godzinie (przy rynku otwartym). Mac: `git pull`, `uv tool install -e runner --force`, restart `ia5 start` — dla zapasu i dla strategii.
2. Wkleić `strategies/examples/zasieg_wybicie.py` w dashboard — backtest pokaże, czy wybicia z TP 3 × SL zarabiają po kosztach (porównaj tp = 2 / 3 / 4).
3. Jeśli wynik będzie 🟢/🟡 — zamrozić wariant i dodać inwestora (maile z sygnałami).

**Znane ograniczenia:** na danych syntetycznych (stała zmienność) model jest tylko ~2% lepszy od naiwnego — na prawdziwych kursach (zmienność skupia się w czasie) powinien być wyraźnie lepszy; liczba na stronie to pokaże. H1 ma ~2 lata historii.

## 2026-11-26 — narzędzia do strategii o małych spadkach, silnik 0.15.0 (D-075), CLAUDE.md 0.68, STRATEGIE.md 0.52

**Zrobione (na prośbę Michała: „czego brakuje… zrób całość i odpowiednio udokumentuj”)** — wszystko opcjonalne; strategia bez nowych ustawień liczy się jak dotąd.
- **Portfel:** `SIZING_MODE = "risk"` (stawka = % kapitału do SL), `VOL_TARGET` (cel zmienności kapitału), `MAX_CCY` (limit pozycji na walutę), `BRAKE` (pauza po spadku) — w Pythonie i w karcie strategii (ta sama logika, test zgodności JS = Python); u inwestora limit walut, cel zmienności i hamulec.
- **Wyjścia:** opcje `be` (breakeven), `stale` (bez zysku po N świecach), `weekend` (zamknięcie przed weekendem), `tp1` + `part` (częściowe TP) dla każdego rodzaju wyjścia.
- **Swapy:** tabela `config.SWAP_PIPS` (dziś zera — O5 otwarte) odejmowana w silniku, benchmarku, `ia5 search` i u inwestorów.
- **Wskaźniki:** `roc`, `kama`, `willr`, `cci` (TA-Lib), `efficiency_ratio`, `ibs`, `keltner`, `zscore`, `pct_rank`, `inside_bar`, `narrowest`.
- **Wszystkie pary w strategii:** `ind.pairs`, `ind.pair_close`, `ind.strength` (siła walut) — detektor look-ahead tnie i zaburza też inne pary.
- **Interwały:** `TIMEFRAME = "W1"` (tygodniowe z dziennych); `EXECUTE = "H1"` + `ENTRY_HOUR` — sygnał D1, wejście rano na H1.
- **Korelacja:** w walidacji, karcie i raporcie; `ia5 korelacja` — macierz wszystkich strategii.
- **Przykład:** `strategies/examples/ksiega_v2.py` (trzy składniki `d1_skladana` + trend Donchian 55, stawka od ryzyka, cel zmienności 8%, max 3 na walutę); kontrola OK; liczy się na danych syntetycznych (~40 s, 0,3 MB transakcji).
- Testy: 6 nowych plików (`tests/test_*_d075.py`), rozszerzony test zgodności kapitału JS = Python.

**Do zrobienia przez Michała**
1. Mac: `git pull`, `uv tool install -e runner --force`, restart `ia5 start`. Silnik 0.15.0 oznaczy stare wyniki jako nieaktualne — przy domyślnych ustawieniach liczby wyjdą te same.
2. Wkleić `strategies/examples/ksiega_v2.py` w dashboard; porównać cfg 0 (pełna) / 1 (bez trendu) / 2 (sam trend) i korelację z `d1_skladana` w walidacji.
3. Swapy (O5): gdy wybierzesz brokera — podaj stawki swap long/short dla 8 par, wpiszę je do `SWAP_PIPS`.

**Znane ograniczenia:** eksploracja Maca pomija W1 i `EXECUTE`; zapowiedź sygnału inwestora tylko dla H1; u inwestora `SIZING_MODE = "risk"` nie działa (jego % to depozyt); silnik liczony tylko na danych syntetycznych w tej sesji (bez dostępu do świec Yahoo).
## 2026-11-26 — naprawa publikacji strony (Pages), CLAUDE.md 0.67

- Wdrożenie strony padało: `deploy-pages` nie widział paczki z `upload-pages-artifact@v3` („No artifacts named github-pages”), także po ponowieniu. Workflow `pages.yml` przeszedł na `actions/upload-pages-artifact@v5`. Strona na żywo stała na wersji REV z tabelą — po tej poprawce pojawią się karty walut.

## 2026-11-25 — REV uproszczony do „Moje konto”, zakładka Stocks usunięta ze strony (D-074), CLAUDE.md 0.65

**Zrobione (na prośbę Michała)**
- **Stocks** zniknęło ze strony (zakładka, kod, test, style). Dane spółek i liczenie w tle zostają (pilotaż OOS z D-072).
- **REV** pokazuje tylko: nagłówek (metoda, dzień podziału, kursy, następne przeliczenie) → **Moje konto** (pole na każdą walutę; obok na żywo w zł, mam %, system %, „kup / sprzedaj … / ✓”, zgodność) → **Przewalutuj teraz** („X PLN → ok. Y CHF”, „Wpisz wykonanie”) → **Zapisz przewalutowanie** (sprzedaję → dostaję + opłata, kurs i koszt wobec rynku na żywo, okno potwierdzenia ze stanami przed → po) → **Moje przewalutowania** (✕ cofa saldo, CSV).
- **Wygląd:** wersja „Karty” wybrana z 4 prototypów — karty walut, pierścień zgodności, przepływy „X → ok. Y” z „Zrobione — wpisz”. CLAUDE.md 0.66.
- Usunięte z REV: wynik wirtualnego portfela, wykresy, ranking, dziennik systemu, badanie metody, historia.
- Zapis: Firestore `wallet/rev` + kopia w przeglądarce. Testy logiki w Node (`tests/web/rev.test.mjs`): plan przewalutowań, kurs i koszt, salda przed/po, cofnięcie, CSV.
- Sprawdzone w przeglądarce (bez Firebase) na prawdziwym `rev/state.json`: wpisanie sald → plan → zapis wymiany z opłatą → salda i reszta planu przeliczone.

**Do zrobienia przez Michała**
1. **Reguły Firestore:** Firebase → Firestore → Rules → wklej nowy `firestore.rules` (z `<OWNER_UID>` zamienionym na Twój UID) → **Publish**. Bez tego REV zapisuje konto tylko w tej przeglądarce (napis w panelu „Moje konto”).
2. Na Macu nic nie trzeba.

**Znane ograniczenia:** kursy z ostatniego zamknięcia (kwota do otrzymania to „ok.”); HKD i DKK bez osobnych pól (system trzyma USD i EUR).

## 2026-11-25 (wieczór) — strategia `eurusd_codziennie_24h`, STRATEGIE.md 0.51

- Na prośbę Michała: tylko EUR/USD, codziennie jedna transakcja na dokładnie 24 h (open dnia D1 → zamknięcie dnia), kierunek z RSI(n) albo EMA(n) rosnącej/malejącej względem k dni temu; 56 wersji, jedno wyjście; eksploracja wyłączona. Sprawdzone na danych syntetycznych: transakcja w każdym dniu po rozgrzewce, każda 24 h, wynik ok. 7 MB.
- ALMA (wersja 2) policzona: 🟡 4/5, DSR 0,56; najlepsza wersja trzyma pozycję 120 dni i traci przy koszcie nocy 0,5 pipsa, kapitał nie przeżywa przy żadnej wielkości pozycji — nie zamrażać.

## 2026-11-25 — wskaźnik ALMA i strategia `alma_d1_zwrot` (D-073), CLAUDE.md 0.64

- `ind.alma(x, n, offset, sigma)` w bibliotece wskaźników z testem z wzorem z definicji (`tests/test_alma.py`).
- Nowa strategia D1 `strategies/examples/alma_d1_zwrot.py`: zwrot ALMA albo przejście ceny przez ALMA; 12 wariantów wejścia; kontrola `scripts/check_strategy.py` = OK.
- **Do zrobienia przez Michała:** Mac — `git pull`, `uv tool install -e runner --force`, restart `ia5 start`; potem wkleić strategię w dashboardzie.
- **Wersja 2:** wersja 1 dała 444 MB transakcji (limit GitHub 100 MB) i zablokowała publikację; teraz 3 wersje, sam zwrot po ≥ 3–5 dniach. **Znany problem:** `publish.py` nie chroni przed plikiem > 100 MB — do naprawy.

## 2026-11-23 — eksploracja Maca, OOS na akcjach (pilotaż), dziennik OOS strategii (D-072), CLAUDE.md 0.63

**Zrobione (na prośbę Michała: „żeby Mac liczył dłużej, więcej kreatywnych podejść… luki… świece akcji jako dodatkowy OOS”)**
- **Eksploracja** (`runner/ia5/explore.py`): po każdym liczeniu Mac w tle sprawdza odmiany strategii — 13 przekształceń sygnału, stop kroczący, szersza siatka parametrów, połączenia; wybór tylko po IS (stałość w obu połowach IS), 5 kandydatów raz na OOS, DSR względem wszystkich prób, benchmark losowy, kod kandydata sprawdzony w piaskownicy. Do 60 min, ustępuje nowym strategiom. Na starcie kolejkuje strategie policzone bez eksploracji.
- **OOS na akcjach** (`runner/ia5/stk_oos.py`): strategie D1 na świecach dziennych spółek z Stocks, koszt 0,1%/stronę, losowe wejścia na tych samych spółkach — informacja poza werdyktem.
- **Dziennik OOS strategii** (`runner/ia5/oos_log.py`): każde liczenie zapisane; raport i karta mówią, ile wersji kodu widziało ten okres OOS.
- **Strona:** panel „Eksploracja Maca” w karcie strategii (kandydaci, akcje, „Kopiuj kod”, „Jako nowa strategia”), wiersz „OOS oglądany”.
- `ia5 run plik.py --eksploracja [--minuty N]` — lokalnie. 15 nowych testów (`tests/test_explore.py`), m.in.: zmiana cen w OOS nie zmienia wyboru kandydatów.
- Sprawdzone tylko na danych syntetycznych (piaskownica bez dostępu do Twoich świec): na losowych danych eksploracja uczciwie nic nie znajduje.

**Następne / do zrobienia przez Michała**
1. Mac: `git pull`, `uv tool install -e runner --force`, restart `ia5 start` — po starcie Mac sam zacznie eksplorację policzonych strategii (po kolei, do godziny każda).
2. Zajrzeć do panelu „Eksploracja Maca” w kartach strategii D1 (np. `d1_skladana`) — tam też wynik na akcjach.

**Znane ograniczenia:** w czasie eksploracji cogodzinna kopia świec czeka (do 60 min; inwestorów, REV i Stocks liczy GitHub Actions); odmiany H1 bez tła D1; akcje tylko dla D1, dzisiejsza lista spółek.

## 2026-11-22 — Stocks: dane od 2010, rozliczenie gotówki, odliczanie i transakcje jako zdania (STK_VERSION 3), CLAUDE.md 0.62

- Komunikat „Ten backtest liczono bez: …” — Mac nadal działał na kodzie sprzed 2026-11-16 (badanie wersji 1 na 5 spółkach; ostatnie przeliczenie portfela przez Maca 2026-11-22 11:50). Po `git pull` i restarcie `ia5 start` badanie liczy się od nowa na 14 spółkach.
- Dane od 2010; wykres zwykły; reszta gotówki zainwestowana w paśmie; sprzedaże przed kupnami, kupno zmniejszane przy braku gotówki; rozliczenie gotówki w planie i wykonaniu; „Portfel dziś” z wierszem gotówki i sumą 100%; odliczanie do rebalansu; transakcje jako zdania.
- Sprawdzone na prawdziwych notowaniach 14 spółek Michała (12 300 USD): backtest 2011–2026 🔴 2/5 — nadwyżka OOS +0,17% r. nad stałym podziałem, ale percentyl losowych 79, DSR 0,13, PBO 0,48; pierwszy podział zostawia ok. 5 USD gotówki.

## 2026-11-16 (wieczór) — Stocks: bez liczenia na niepełnej liście, STK_VERSION 2, CLAUDE.md 0.61

- Pierwszy backtest Michała (14 spółek, 12 300 USD) policzył się na 5 spółkach (reszta jeszcze się pobierała) z przeskalowanymi udziałami — werdykt 🔴 0/5 dotyczył więc innego portfela. Teraz backtest czeka na komplet danych i sam się liczy, gdy dojdą; pobrane już są wszystkie 14 spółek, więc po `git pull` i restarcie `ia5 start` policzy się od razu.
- Wykonanie pierwszego podziału zrobionego po otwarciu sesji — na następnym otwarciu (nie na otwarciu sprzed planu).
- Apps Script: status spółki od razu po jej pobraniu; 2 spółki / 60 s na `tick()`.

## 2026-11-16 — poprawka Stocks po pierwszym uruchomieniu, CLAUDE.md 0.60

- **Apps Script:** `tick()` dochodził do limitu 6 min (backfill spółek formatował strefę czasu dla każdej świecy, stan zapisywany dopiero na końcu → wieczne zaczynanie od nowa). Teraz: bez formatowania na świecę, najwyżej 3 spółki i 90 s na uruchomienie, stan po każdej spółce. Test w Node sprawdza liczbę wywołań formatowania i zapis stanu.
- **Mac:** znacznik spółki do liczenia = północ dnia sesji (Yahoo stempluje 09:30); porównanie z Firestore po liczbie dni (wpisy z przerwanych uruchomień nie wymuszają pełnego odczytu).
- **Stan systemu:** „Dane lokalne” nie zgłasza już folderów kursów PLN i spółek jako obcych.
- **Do zrobienia:** wkleić nowy `Code.gs` w Apps Script (Ctrl+A, wklej, zapisz) — wyzwalacz zostaje; na Macu `git pull` i restart `ia5 start`.

## 2026-11-15 — FOREST usunięty, nowa zakładka Stocks (D-071), CLAUDE.md 0.59

**Zrobione (na prośbę Michała: „wywalmy FOREST… dodajmy zakładkę Stocks… cotygodniowe rebalansowanie portfolio ±20%”)**
- **FOREST usunięty:** kod (`forest*.py`), testy, zakładka, `ia5 forest`; `ia5 start` usuwa `~/.ia5/forest/` i `forest/` z gałęzi `data` (historia gita zostaje).
- **Dane spółek:** Apps Script `tickSTK_` — lista ze strony (`stocks/config`, co 5 min), cała historia świec dziennych z dywidendami i splitami, potem nowe dni co godzinę, święta USA, nowy split = historia od nowa; test w Node (`tests/apps_script_stk.sim.js`). Mac: kopia `data/yahoo_stk/`, czyszczenie `data/stk_ready/`, publikacja `candles_stk/`, kontrola „Spółki (Stocks)” w Stats.
- **Backtest:** 4 374 konfiguracje (27 ocen przeceny × normalizacja × siła × wygładzenie × filtr × próg), wybór po IR nadwyżki nad stałym podziałem tylko na IS, walidacja (DSR, PBO, 1000 losowych przesunięć, bootstrap, koszt × 2), werdykt, raport dla Claude. Na syntetycznych danych 27 spółek × 30 lat: ok. 10–15 s.
- **Portfel na żywo:** plan we wtorek 08:00 z zamknięcia poprzedniej sesji, wykonanie na otwarciu wtorku (święto → środa), całe akcje, dywidendy, obok stały podział i „kup i trzymaj”; nadrabianie po przerwie = ten sam wynik (test).
- **Zakładka Stocks:** kapitał, pasmo, lista spółek z udziałami (+ dodaj, ✕ usuń, „Rozłóż równo”, „Dopasuj do 100%”, szkic w przeglądarce), **Policz backtest**, zlecenia na wtorek, portfel dziś (słupki z pasmem), kapitał na żywo, historia transakcji z CSV, wykres skuteczności backtestu (log), rok po roku, walidacja.
- **Naprawione przy okazji:** `alerts.yml` nie checkoutował `rev/` ani kursów PLN — portfel REV w GitHub Actions nie mógł się liczyć (liczył tylko Mac); teraz także `stocks/` i `candles_stk/`.

**Następne / do zrobienia przez Michała**
1. Firebase → Firestore → Rules: wkleić nowy `firestore.rules` (z UID) → Publish.
2. Apps Script: wkleić nowy `Code.gs`, uruchomić `installTrigger()` — spółki pobiorą się same w kilka minut.
3. Mac: `git pull`, `uv tool install -e runner --force`, restart `ia5 start` — pierwszy backtest dla listy startowej (równe udziały, 10 000 USD).
4. Na stronie (Stocks): wpisać kapitał i udziały → Policz backtest.
5. Potwierdzić interpretację: ±20% = ±20% *udziału* spółki (5% → 4–6%), nie ±20 punktów (D-071).

**Znane ograniczenia:** błąd przetrwania (dzisiejsza lista spółek), tylko spółki w USD, bez podatków; backtest na udziałach ciągłych, na żywo całe akcje. Silnik i dane nie były liczone na prawdziwych notowaniach w tej sesji (piaskownica bez dostępu do Yahoo) — tylko na danych syntetycznych.

## 2026-11-13 — naprawa zamknięć D1 (D-068), limit świec na wejście (D-070), strategia składana na D1; CLAUDE.md 0.58

**Zrobione (na prośbę Michała: „najlepsza, najbardziej stabilna, wzrastająca strategia na świecach dziennych… tysiące kombinacji”)**
- **D-068 wdrożone** (zgoda „Tak, napraw”): `clean_d1` wersja 2 — zamknięcie dnia z ostatniej świecy H1 albo z otwarcia następnego dnia; kolumna `close_src`; `build_d1(h1=…)`; 4 nowe testy.
- **D-070, silnik 0.14.0:** `levels()` może podać `bars` — własną liczbę świec każdego wejścia; przechodzi przez piaskownicę, silnik, inwestorów i benchmark losowy; 3 nowe testy.
- **`research/d1/`**: 75 924 + 191 100 reguł strukturalnych (połowy IS + niezależne dane brokera), 6 216 konfiguracji składników silnikiem, 60 zestawów głosowania, 19 odmian odporności. Zostały trzy rodziny: poniedziałek, cofnięcie w trendzie, początek miesiąca.
- **`strategies/examples/d1_skladana.py`** (5 wariantów, kontrola OK): IS Sharpe 1,16 (połowy 1,09 / 1,29), 231 transakcji rocznie, 8/8 par na plusie; **OOS (2019-05 → 2026-11) Sharpe 0,73, +6,3 pipsa netto, 6 z 8 lat na plusie**; dane brokera 1,46 / 0,72. Pełne liczenie w piaskownicy: werdykt 🟢 (DSR zawyżony — liczy 5 wariantów).
- **Uczciwie:** składnik poniedziałkowy po 2019 nie zarabia; wynik OOS trzymają cofnięcie w trendzie i początek miesiąca.

**Następne / do decyzji Michała**
1. `git pull` na Macu i `ia5 start` — dane D1 przebudują się same (wersja 2); **strategie D1 policzyć ponownie** (silnik 0.14.0 oznaczy stare wyniki jako nieaktualne).
2. Wkleić `d1_skladana.py`; jeśli wynik na Macu zgadza się z piaskownicą — zamrozić wariant cfg 0 i dodać inwestora.
3. Do rozważenia przy następnej wersji (nowy OOS dopiero z nowymi danymi): czy poniedziałek zostaje w księdze.

**Znane problemy:** pełne testy trwają ok. 16 min w piaskownicy (2 rdzenie); w starszej historii „zamknięcie piątku” = otwarcie poniedziałku (opis w D-068).

## 2026-11-12 (noc) — badanie „co steruje rynkiem”: poniedziałkowy powrót, księga trzech przewag (D-069), CLAUDE.md 0.57

**Zrobione (na prośbę Michała: „przeanalizuj to jak rasowy trader… pomyśl out of the box, jak trzeba, zmodyfikuj silnik”)**
- `research/rynek/` — hipotezy o przepływach (koniec tygodnia, zamknięcie Nowego Jorku, fixing, koniec miesiąca, sesje, siła walut, VIX) na **niezależnych świecach H1 brokera 2012–2022** i świecach dziennych 2003–2019; ok. 95 tys. reguł; okres C (świece Yahoo H1 2024-10 → 2026-11) otwarty raz dla listy z `LISTA_PRZED_TESTEM.md`. Pełny opis i tabele: `research/rynek/README.md`.
- **Główne znalezisko — poniedziałkowy powrót:** para rozciągnięta na zamknięciu piątku wraca w poniedziałek (w inne dni nie). D1: t −3,5 / −3,3 / −2,2 w 2003–11 / 2012–19 / 2019–26; H1 brokera: +8,3 / +5,1 pipsa netto (t 3,3 / 2,1), ~160 transakcji rocznie. Na Yahoo H1 2024–26: +2,6 pipsa netto (t 0,7) — znak zgodny, nierozstrzygające; ostatnie pół roku płaskie.
- Słabsze: powrót w sesji azjatyckiej (+3,9 / +1,75 pipsa netto; C +1,9). Niepotwierdzone: fixing w końcu miesiąca, polowania na stopy, wybicia Azji, VIX, cechy międzyparowe — **zmiana silnika nie była potrzebna**.
- Strategie: `strategies/examples/poniedzialek_powrot.py` (9 wariantów) i `azja_powrot.py` (9 wariantów), obie H1 z `HOURS = False`; kontrola OK. Silnikiem lokalnie na świecach Yahoo: obie 🔴 (OOS karty = ostatnie 6 miesięcy).
- **Księga** (poniedziałek + Azja + seria D1, równa zmienność): Sharpe 1,52 i 9/10 lat na plusie w 2013–2022 (dla dwóch pierwszych to okres badania), 1,30 w 2024-11 → 2026-10; korelacje −0,22…+0,29. Seria D1 po raz pierwszy sprawdzona na niezależnych danych z prawdziwymi zamknięciami: Sharpe 0,58.

**Następne / do decyzji Michała**
1. Wkleić `poniedzialek_powrot.py`; zamrozić wariant próg 15, 20 godzin (lista sprzed testu) i dodać go razem z serią D1 do jednego inwestora — tak działa księga na żywo.
2. D-068 (zamknięcia D1) nadal czeka; z nią poniedziałkowy powrót można policzyć także na 23 latach świec dziennych.
3. Jeśli chcesz większej przewagi niż „płacą nam za płynność”: potrzebne dane o stopach procentowych (carry) i decyzja o swapach (O5).

**Naprawione przy okazji:** testy `tests/test_rev_cli.py` zależały od dnia uruchomienia (dane testowe kończą się 2026-11-10, a kod brał bieżący czas) — od 2026-11-12 jeden test był czerwony. Zegar w tych testach jest teraz zatrzymany na 2026-11-11; logika REV bez zmian.

## 2026-11-12 (wieczór) — RSI D1 wersja 2 z diagnozy wejść; błąd zamknięć D1 Yahoo (D-068), CLAUDE.md 0.56

**Zrobione (na prośbę Michała: „przeanalizuj, co poszło nie tak, co łączy stratne i zyskowne wejścia; potrzebuję czegoś lepszego”)**
- **Znalezione w danych (D-068):** od ~2011 świeca D1 Yahoo par FX ma `close` ≈ `open` tego samego dnia; prawdziwe zamknięcie to open następnego dnia (EUR/USD 2025–26 vs H1: 3,4 pipsa mediany zamiast 26). Wskaźniki „na zamknięciu” D1 liczą się od 2011 z ceny z początku dnia, a wyjścia „na zamknięciu” wypadają na otwarciu dnia. Wersja 1 na poprawionych zamknięciach: OOS Sharpe +0,31 zamiast −0,04. Propozycja naprawy `clean_d1` czeka na decyzję — dane i silnik bez zmian.
- Diagnoza (tylko IS, połowy 1996–2011 i 2012–2019): straty łączy pierwszy dzień wyprzedania, dzień-szok (zakres ≥ 1,5–2 ATR), głęboki krach przeciw trendowi; zyski — trend po stronie transakcji i kolejny dzień wyprzedania z rzędu (3. dzień ok. 3× lepszy niż 1.). Model ML (A → B) nie znalazł nic więcej; trend-following zjada koszt nocy.
- `strategies/examples/rsi_d1_seria_w_trendzie.py` — wersja 2: od 2. dnia z rzędu RSI5 < 25 nad SMA200, bez dni-szoków, wyjście po 3–5 dniach, PYRAMID 3, SIZING 1–5%; 12 wersji × 3 limity = 36 wariantów; kontrola OK. Wybór po IS: cfg 0, 3 dni (najwyższe minimum Sharpe z 2 połów IS × 2 wersji zamknięć).
- Wynik OOS (otwarcie nr 3 tej rodziny, zapisane w `research/rsi_d1/README.md`): wszystkie 36 wariantów dodatnie na poprawionych zamknięciach, 34/36 na danych silnika; cfg 0 / 3 dni: Sharpe 0,44 (poprawione) / 0,18 (Yahoo), 4 dni: 0,58 / 0,40. Silnikiem lokalnie: 🟡 4/5 na obu wersjach (PBO ✘). Słabe lata 2023–2024, odbicie 2025–2026.

**Następne / do decyzji Michała**
1. **D-068:** czy naprawić zamknięcie D1 w warstwie czyszczenia (wersja `clean_d1` 2: close dnia = ostatni close H1 przed północą w Londynie, gdzie jest H1; wcześniej open następnego dnia). Dotyczy wszystkich strategii D1 i tła D1 dla H1.
2. Wkleić `rsi_d1_seria_w_trendzie.py` w dashboard; zamrozić cfg 0 (3 dni) albo cfg 0 (4 dni) jako forward test.

**Znane problemy:** `test_rev_cli.py::test_handle_rev_runs_research_when_missing` zależy od dnia tygodnia (bez zmian od poprzedniego wpisu).

## 2026-11-12 — strategia RSI na świecach dziennych z poszukiwaniem (~492 tys. prób), CLAUDE.md 0.55

**Zrobione (na prośbę Michała: progi RSI, TP/SL w ATR albo od szczytu/dołka, wyjście po X dniach na zamknięciu, stawka od głębokości RSI / numeru świecy / liczby otwartych, piramidowanie; „najbardziej stabilna, mało okresów stratnych, dużo transakcji”)**
- `research/rsi_d1/` — poszukiwanie na świecach D1 Yahoo (gałąź `data`, `clean_d1`), transakcje `engine.simulate` (wyjście `level` + limit dni), koszt 0,5 pipsa za noc, wybór tylko na IS po stabilności z miesięcy (Sharpe, zyskowne kwartały/lata, transakcje, pary). Wnioski i tabela IS | OOS: `research/rsi_d1/README.md`.
- `strategies/examples/rsi_d1_powrot_w_trendzie.py` — 12 wersji (`CONFIGS`) × 3 limity dni (3/5/10) = 36 wariantów, `PYRAMID = 3`, `SIZING = [1, 2, 3, 5]` (D-067). Kontrola `check_strategy.py`: OK (ostrzeżenie „stan, nie zdarzenie” — celowe: dokładanie w każdej świecy wyprzedania).
- Wybór po IS: cfg 0, limit 3 dni (RSI3 < 15 lub RSI14 < 40 nad rosnącą SMA200, stawka 1/2/3 z kolejną świecą).

**Wynik — uczciwie:** w IS rodzina „wyprzedanie RSI w trendzie” ma Sharpe z miesięcy ≈ 0,5 i ~60% zyskownych kwartałów, ale **w OOS 2019–2026 jest koło zera** (cfg 0: −0,04). Silnikiem lokalnie (ten sam kod co Mac): 🔴 — #1 IS według R to cfg 11 (stop pod dołkiem), OOS −12 pipsów. Jedyna wyraźnie dodatnia w OOS: cfg 9 (RSI5 < 25, TP 1,5 / SL 1 ATR, stawka z liczbą otwartych) — wybór po OOS byłby nieuczciwy (W1), można ją zamrozić i patrzeć na forward (W4).

**Następne / do uwagi Michała**
1. Wkleić strategię w dashboard (Nowa strategia) — Mac policzy kartę; porównać cfg 0 / limit 3 (wybór) z #1 IS.
2. Decyzja: zamrozić cfg 9 jako forward test albo odpuścić RSI na D1 i szukać innej hipotezy.

**Znane problemy:** `tests/test_rev_cli.py::test_handle_rev_runs_research_when_missing` czerwony w czwartek 2026-11-12 także bez zmian z tej sesji (test zależny od dnia tygodnia — liczba przewalutowań od startu); do poprawki osobno.

## 2026-11-11 (późny wieczór) — odporność na pustą próbę IS/OOS (D-066), CLAUDE.md 0.54

**Zrobione**
- `variant_table`: próba IS albo OOS bez transakcji = puste metryki, nie `KeyError` (D-066). Powód: strategia D1 „bez dźwigni, cały kapitał, jedna pozycja naraz, wyjście tylko na średniej” ma na prawdziwych danych 9 transakcji i zero w OOS. Silnik bez zmian (0.13.0).

**Następne / do uwagi Michała**
1. Na Macu: `git pull && uv tool install -e runner --force`, restart `ia5 start`; wkleić strategię i policzyć ponownie.
2. Ta strategia prawie nie handluje (jedna pozycja wisi od 2014) — ewentualny wariant: kapitał dzielony na 8 par (każda 1/8 nominału, nadal bez dźwigni).

## 2026-11-11 (wieczór) — REV wersja 2 (D-064, D-065), CLAUDE.md 0.53

**Pierwsze badanie na prawdziwych kursach (REV 1):** 8 walut obcych + PLN (AUD, CHF, EUR, GBP, JPY, NZD, SGD, USD); zwycięzca V5-P (przecena 5 lat, proporcjonalnie), 🟡 4/5: nadwyżka OOS +1,5% rocznie nad równym podziałem, percentyl losowych 96,8, PBO 0,29, opóźnienie +1,2%; DSR 0,43. Krzywa spadała w latach umacniania się złotego (2023, 2025) — limit 50% na PLN wymuszał ≥ 50% w walutach obcych.

**Zrobione (na prośbę Michała)**
- **D-064:** pierwszy podział od razu po badaniu (cena z ostatniego zamkniętego dnia), potem co wtorek 08:00.
- **D-065 (REV_VERSION 2):** 61 wariantów — 12 metod × {bez nakładki, zawór złotówkowy 26/52 tyg., hamulec zmienności, „nie sprzedawaj na stracie”} + przełącznik; przy zaworze/hamulcu PLN do 75% (wybór Michała „B”); wybór po Sharpe tygodniowych zwrotów w PLN na IS. Reguły spisane przed liczeniem (projekt §10). Te same odcinki co REV 1 (drugie otwarcie OOS w dzienniku). Portfel REV 1 idzie do archiwum, nowy startuje od razu po badaniu.
- Apps Script: `diagnosePLN()` (tylko odczyt) — dlaczego CAD, CZK, ILS, NOK, SEK, TRY, ZAR wyszły „Yahoo nie zwraca notowań”.

**Następne — kroki Michała**
1. Mac: `git pull && uv tool install -e runner --force`, restart `ia5 start` → badanie REV 2 (kilka minut) i od razu nowy podział.
2. Apps Script: wklej nowy `Code.gs`, uruchom `diagnosePLN()` i wklej Claude'owi wiersze „PLN diagnoza” z arkusza `log` — od tego zależy, czy wrócą CAD, CZK, NOK, SEK, ILS, TRY, ZAR (zbiór koszyków jest zamrożony w badaniu; więcej walut = nowa `REV_VERSION`).

## 2026-11-11 (popołudnie) — REV: kapitał PLN na przecenione waluty (D-063), CLAUDE.md 0.51

**Zrobione (na prośbę Michała; projekt `docs/superpowers/specs/2026-11-11-rev-design.md` zatwierdzony, plan `docs/superpowers/plans/2026-11-11-rev.md`)**
- **R0 Dane:** Apps Script `backfillPLN()` (24 kandydatów `{WALUTA}PLN=X`, bez RUB; reguła przyjęcia: ≥ 10 lat, świeże notowania, < 5% dni bez ruchu — odrzucona waluta nie jest zapisywana) i `tickPLN_` (dzień po dniu jak D1) → Firestore `candles_pln/*`, `meta/status.pln`. Mac i Actions: kopia `data/yahoo_pln/`, warstwa czyszczenia tylko zamknięć (`rev_data.clean_pln`: powtórzenia, wyskoki, przeskalowania ×10/×100, bezpiecznik dnia decyzji) → `data/pln_ready/`, publikacja `candles_pln/`. Kontrola zdrowia „Kursy złotówkowe (REV)” (świeżość, kopia = Firestore, test krzyżowy z D1 FX, sztywne kursy bloków).
- **R1 Badanie metody:** `rev_method` (ceny względem łańcuchowego koszyka z PLN, przecena wobec trendu liniowego 3/5 lat, trend 3/12 mies., kombinacje, podział proporcjonalny / ranking, limit 50% na koszyk i blok, pasmo 2 p.p.), `rev_research` (13 wariantów z przełącznikiem, IS 75% / OOS stałe daty, losowe podziały, DSR, PBO, bootstrap, opóźnienie o dzień, werdykt, raport, dziennik OOS). `ia5 rev badanie|krok|status`; badanie samo przy `ia5 start` (gdy brak albo inna `REV_VERSION`).
- **R2 Portfel na żywo:** `rev_live.live_step` — wtorek 08:00 po zamknięciu poniedziałku (spóźniona świeca: najpóźniej 20:00), wycena każdego dnia roboczego, dziennik tylko dopisywany, równy podział obok, przeskalowania, nadrabianie = krok po kroku (test). Liczy `ia5 live` w GitHub Actions co godzinę, Mac zapasowo (jak inwestorzy).
- **R3 Zakładka REV:** kapitał teraz i od startu, odliczanie do wtorku, słupki „gdzie jest kapitał” z linią 50%, kapitał w złotówkach dzień po dniu (z równym podziałem i 10 000 zł), ranking, transakcje + CSV, badanie metody z walidacją i raportem dla Claude. Sprawdzone w przeglądarce na danych przykładowych (`scripts/rev_fixture.py`, kursy zmyślone).
- Numer decyzji: REV = **D-063** (D-062 zajęła równoległa sesja — czas trwania transakcji).

**Poprawka po pierwszym uruchomieniu (15:37):** Yahoo nie ma kursów AEDPLN, HUFPLN, MXNPLN, QARPLN, RONPLN, SARPLN, THBPLN (HTTP 404) — `backfillPLN()` przerywał się błędem. Teraz 404 przy przyjmowaniu waluty = waluta odrzucona jak rzadki kurs (powód „Yahoo nie ma kursu …” w `meta/status.pln.rejected`), bez ponawiania; reszta walut zapisuje się normalnie, a `tickPLN_` rusza.

**Następne — kroki Michała**
1. Apps Script: wklej nowy `Code.gs`, uruchom raz `backfillPLN()` (ponowne uruchomienie jest bezpieczne — upsert) (kilka minut; w arkuszu `log` przyjęte i odrzucone waluty), potem `installTrigger()`.
2. Mac: `cd /Users/szyszka/IA5 && git pull && uv tool install -e runner --force`, restart `ia5 start` — kopia kursów PLN, potem badanie REV (ok. minuty) i od razu pierwszy podział (D-064, cena z ostatniego zamkniętego dnia); dalej co wtorek 08:00.
3. Napisz Claude'owi po pierwszym badaniu: D-066 z listą przyjętych walut, datami odcinków IS/OOS i werdyktem.

**Znane ograniczenia**
- Badanie i rzadkie kursy sprawdzone tylko na danych syntetycznych i w symulacji Apps Script (Yahoo niedostępne z sesji Claude) — pierwsze prawdziwe pobranie rozstrzygnie, które waluty wejdą.
- Model wymienia po zamknięciu poniedziałku, Michał we wtorek ok. 08:00 (test opóźnienia o dzień w walidacji); bez odsetek od sald.
- Przy rankingu wag zmiany udziałów bywają częste (kilka koszyków tygodniowo mimo pasma 2 p.p.) — liczba zmian rocznie jest w raporcie i w zakładce.

## 2026-11-11 (noc) — czas trwania transakcji i status otwarta/zamknięta (D-062), CLAUDE.md 0.50

**Zrobione (na prośbę Michała)**
- Raport: sekcja „Czas trwania transakcji i pozycje otwarte (D-062)” — ile dni trwała każda transakcja, czy jest zamknięta czy OTWARTA na koniec danych, statystyki obu grup. Dashboard: kolumny „dni” i „status” w tabeli transakcji i w CSV. Silnik bez zmian (0.13.0).
- Strategia „powrót do 5% od średniej z 3 lat” w wersji tylko long (plik w rozmowie, bez zmian w repo).
- Testy: `test_duration_section_d062` + asercje w teście przebiegu końcowego D1.

**Następne / do uwagi Michała**
1. Na Macu: `git pull && uv tool install -e runner --force`, restart `ia5 start`; wkleić strategię long-only i policzyć ponownie.
2. Przy ocenie patrzeć na liczbę i wynik pozycji OTWARTYCH (bez stopu trwają latami) — to największe ryzyko tej strategii.

## 2026-11-11 (wieczór) — wyjście bez limitu czasu (D-061), silnik 0.13.0

**Zrobione (na prośbę Michała: pozycje strategii „powrót do 3-letniej średniej” mają się zamykać tylko na średniej, nigdy czasem)**
- `Exit("level", cap=0)` — bez limitu czasu (wyjątek od B7, tylko `level`, tylko jawnie w strategii). Pozycja niezamknięta na końcu danych: powód „otwarta”, wycena po ostatnim close, **wliczona do wszystkich statystyk**; raport ma linię „Pozycje otwarte”. Wejścia liczone porcjami (pamięć).
- Testy: złote scenariusze (TP po 35 świecach, otwarta na końcu danych, porcjowanie, odrzucenie cap=0 dla innych rodzajów) + przebieg końcowy na D1 z walidacją i raportem. CLAUDE.md 0.49 (B7), STRATEGIE.md 0.43, `ENGINE_VERSION` 0.13.0 (dashboard oznaczy stare wyniki jako nieaktualne).

**Następne / do uwagi Michała**
1. Na Macu: `cd /Users/szyszka/IA5 && git pull && uv tool install -e runner --force`, restart `ia5 start`; wkleić zaktualizowaną strategię (cap = 0) i policzyć ponownie.
2. Cel „średnia” to wartość SMA756 z dnia sygnału, nie ruchoma średnia. Dokładne „przecięcie średniej” = nowy rodzaj wyjścia w silniku — tylko na życzenie.
3. Ocena: najpierw liczba i wynik pozycji „otwartych”, obsunięcie z MAE (D-055), noce (D-054), liczba anulowanych przez przerwy w danych (B12).

## 2026-11-11 (później) — przegląd D1 bez fałszywego alarmu (D-059)

**Zrobione (na prośbę Michała: „napraw co trzeba, przy okazji zobacz co mówi system”)**
- Stats pokazywał czerwone ✕ „Świece dzienne (D1)” z powodu 1 186 świec z Yahoo ze złym OHLC (2,35%, ok. 60–80 rocznie, także dziś). To nie awaria potoku, tylko cecha źródła; warstwa czyszczenia D1 (D-058) takie świece i tak odrzuca. Kontrola jest teraz zielona z liczbą odrzucanych, bursztynowa przy dużym (> 20 pipsów) świeżym naruszeniu, czerwona tylko przy cenie ≤ 0, czasie nie o północy, dublu dnia i braku pary.
- Podpowiedź „Co zrobić” dopasowana do problemu; „Stan bazy” nie twierdzi już, że D1 jest tylko przechowywane; nagłówek Stats poprawiony („i inne poniżej” tylko przy > 1 problemie, bez „d1” małą literą).
- CLAUDE.md 0.47, D-059. Dane i silnik bez zmian (ENGINE_VERSION i CLEAN_D1_VERSION bez podbicia).

**Następne / do decyzji Michała**
1. Czy naprawiać drobne (≤ 3 pips) naruszenia OHLC w `clean_d1` (high/low → max/min z open/close, z jawną flagą i podbiciem `CLEAN_D1_VERSION`)? Dałoby ok. 1 000 świec więcej do liczenia, ale zmienia dane — bez Twojej zgody nie robię.
2. Przegląd H1 zgłasza dziury z maja/lipca 2026 — w Apps Script uruchom `backfill()` (uzupełni, jeśli Yahoo ma te świece).
3. Wynik strategii na D1 oceniaj od kosztu nocy (D-054) i obsunięcia z MAE (D-055).

## 2026-11-11 — samonaprawa danych, „Stan systemu” na zielono (D-060)

**Zrobione (Michał: „niech się flagi i błędy same naprawiają, jak nie ma danych — niech uśrednia, uprość opis”)**
- Apps Script: samonaprawa co 6 h — ponowne pobranie 30 dni i nadpisanie świec; flagi liczone od nowa; korekty Yahoo nie są już flagą. Ręcznie `repair()`. Sprawdzone w Node na symulowanym Yahoo (`tests/test_apps_script.py`).
- Mac: flagi weryfikowane na kopii (naprawione/obsłużone = zielono); każda luka H1 uzupełniana średnią (`CLEAN_VERSION` 6); długie luki nadal anulują transakcje przez nie — wyniki strategii zostają uczciwe.
- Stats: „✓ Wszystko działa” / „Do zrobienia”, reszta w „Szczegółach”; mapa i kalendarz bez bursztynu — uzupełnione = zielone z obwódką. Sprawdzone w headless Chromium.
- `ENGINE_VERSION` 0.12.0, CLAUDE.md 0.48. Testy zielone.

**Następne (Michał)** — `docs/SETUP.md`, „Samonaprawa danych”: wkleić `Code.gs` (opcjonalnie uruchomić `repair`), `git pull` + `uv tool install -e runner --force` + restart `ia5 start`, potem „Policz ponownie” strategie (silnik 0.12.0).

**Znane problemy:** kodu Apps Script nie da się uruchomić z tej sesji na prawdziwym Yahoo — tylko symulacja. Dziury starsze niż 30 dni naprawi jednorazowy `backfill()`, jeśli Yahoo je ma; jeśli nie — zostają uzupełnione średnią (zielone).

## 2026-11-11 — przegląd całości; silnik 0.10.0–0.11.0: uczciwszy pomiar i świece dzienne w liczeniu (D-054–D-058)

**Zrobione (na prośbę Michała: „przejrzyj cały projekt, napraw to, co warto, skup się na zyskownych strategiach”)**
- **D-054 Noce:** każda transakcja ma liczbę nocy (21:00 UTC), walidacja — wynik przy koszcie nocy 0,5 / 1 pips. O5 zostaje 0 w modelu.
- **D-055 Obsunięcie z MAE:** obok obsunięcia z zamknięć — najgorsza chwila z otwartymi pozycjami (Python = JS, test). Dla strategii bez stopu (RSI 2, Powrót) to jest prawdziwe ryzyko.
- **D-056 Uczciwy forward test:** zamrożona strategia oceniana na zamrożonym wariancie (wcześniej runner ignorował `frozenVariant`), blok „Forward test od zamrożenia” (n, średnia, t, bootstrap, z wobec oczekiwania) w karcie i raporcie.
- **D-057 Wyjście `level`:** TP/SL jako ceny z `levels(df, p, ind)` (przez detektor look-ahead) — koniec przybliżania „połowy drogi do bazy” wielokrotnościami ATR. Przykład `powrot_poziom.py`.
- **D-058 Świece dzienne w liczeniu:** `TIMEFRAME = "D1"` — strategia na ~20 latach D1 × 8 par z tą samą walidacją; w strategiach H1 tło D1 (`ind.d1`, `ind.d1_to_h1`) bez look-ahead (test łapie dzień „podglądany” od otwarcia). Warstwa `daily.clean_d1` → `data/d1_ready/`; inwestorzy i GitHub Actions też. Przykłady `d1_trend_pullback.py`, `h1_z_tlem_d1.py`.
- **`docs/ROADMAP.md`** — kierunek rozwoju: najpierw sprawdzić D1 (etap A), potem swapy i forward na żywo (B), dopiero potem `ia5 search --d1` / portfel / nowe dane (C); czego świadomie nie robić.
- CLAUDE.md 0.46, STRATEGIE.md 0.42, `ENGINE_VERSION` 0.11.0 (dashboard oznaczy stare wyniki jako nieaktualne — „Policz ponownie”). Testy: 204 zielone (+12 nowych).

**Następne (Michał)**
1. Na Macu: `cd ~/IA5 && git pull`, `uv tool install -e runner --force`, restart `ia5 start`. Program zbuduje `data/d1_ready/` (jeśli `backfillD1()` był już uruchomiony w Apps Script — jeśli nie, najpierw on, `docs/SETUP.md`).
2. „Policz ponownie” RSI 2 i Powrót (silnik 0.11.0) — zobaczysz noce, koszt nocy i obsunięcie z MAE.
3. Wkleić do dashboardu `strategies/examples/d1_trend_pullback.py` i `h1_z_tlem_d1.py` — pierwsze strategie na długiej historii. Kolejne hipotezy D1 — `docs/ROADMAP.md`, etap A.

**Znane problemy**
- Kodu D1 nie dało się sprawdzić na prawdziwych świecach dziennych Yahoo z tej sesji (brak dostępu do Firestore) — tylko na danych syntetycznych i EUR/USD z backtesting.py. Pierwszy `ia5 start` pokaże w logu, ile dni odrzuciła warstwa czyszczenia; jeśli dużo (np. setki płaskich dni) — do obejrzenia.
- Na D1 wejście jest na open dnia = północ w Londynie, czyli tuż po rolowaniu, gdy spread realnie bywa najszerszy; spread z tabeli jest tu optymistyczny. Rozwiązanie („sygnał D1, wykonanie H1 rano”) opisane w ROADMAP, etap B.
- B5 (TP i SL w tej samej świecy → SL) jest na D1 bardziej pesymistyczne niż na H1.

## 2026-11-10 — świece dzienne D1 (D-053)

**Zrobione:** Apps Script `backfillD1()` + dopisywanie zamkniętego dnia w `tick()`; Firestore `candles_d1/{PARA}_{RRRR}`, `meta/status.d1`; reguła odczytu dla właściciela; Mac: kopia `~/.ia5/data/yahoo_d1/`, kontrola (`ia5/daily.py`), publikacja `candles_d1/` na gałęzi `data`, kontrola „Świece dzienne (D1)” w przeglądzie zdrowia; testy (`tests/test_daily.py`, publikacja). Logika dnia w JS i Pythonie sprawdzona na tych samych przypadkach; Apps Script przetestowany na symulowanym Yahoo (Node). CLAUDE.md 0.44 (D7, D7a), STRATEGIE.md 0.40.

**Następne (Michał):** `docs/SETUP.md`, sekcja „Świece dzienne D1”: Code.gs → `backfillD1()` → `installTrigger()` → reguły → restart `ia5 start`.

**Znane problemy / do sprawdzenia na żywych danych:** nie dało się zapytać Yahoo z tej sesji — znacznik północy w Londynie i początek historii (ok. 2003) to wiedza o Yahoo, nie pomiar. Jeśli Yahoo zwróci inną strefę lub godzinę, `backfillD1` zapisze flagi `ts@…` w arkuszu `log` zamiast świec — wtedy do poprawki. Strategie jeszcze nie widzą D1 (osobna decyzja).


## 2026-11-03 — maile bez Maca (D-052)

**Zrobione:** workflow `alerts.yml`, `ia5 live`, wyzwalacz w Apps Script, mail ostrzegawczy, dziennik maili na gałęzi `data`, stan inwestora niezależny od Maca.

**Następne (Michał):** kroki z `docs/SETUP.md`, sekcja „Maile bez Maca”; `git pull` i restart `ia5 start`.

**Znane problemy:** workflow nieuruchomiony na GitHubie przed dodaniem sekretów. Mail o otwarciu nadal godzinę po wejściu.

## 2026-11-03 — strategia PO3 / knot świecy 4H

- `strategies/examples/po3_swieca_4h.py`: w pierwszych 3 h świecy 4H (UTC) zebrany dołek/szczyt poprzedniej świecy 4H albo 24 h i powrót zamknięciem H1; filtr kierunku = wczorajsza świeca dzienna albo brak; wyjście koniec 4H (2–4 świece) albo ATR14 TP 1/1,5/2 × SL 1. 4 × 6 = 24 warianty, kontrola OK (uwaga: sygnał w ~12% świec w wariancie bez filtra).

## 2026-11-03 — maile inwestorów i zapowiedź sygnału (D-051)

**Zrobione:** przełącznik „Wysyłaj mail” w karcie inwestora; maile o sygnale, otwarciu i zamknięciu przez limit czasu; baner „za x min możliwy sygnał”.

**Następne (Michał):** wkleić `firestore.rules`; utworzyć `~/.ia5/smtp.json` (`docs/SETUP.md`); `git pull`, `uv tool install -e runner --force`, restart `ia5 start`.

**Znane problemy:** zapowiedź działa tylko na ostatniej znanej świecy, a mail o otwarciu ma godzinę opóźnienia (D-051). Do rozwiązania tylko źródłem cen wewnątrz godziny, czego D7 zabrania.

## 2026-11-03 — FOREST v2 (D-049)

**Zrobione**
- Inwestorzy to reguły lustrzane, które milczą, gdy warunki nie są spełnione. Manager wchodzi przy ≥ 5 głosach i ≥ 90% zgody, horyzont 24 albo 48 świec. Las odświeża się co 4 tygodnie, mapy usunięte z decyzji. Zakładka uproszczona. Reguły F1–F9 zastąpione.
- Założenia ustalone na świecach do 2026-05-03 (ok. 100 wariantów), kod zamrożony, potem jedno spojrzenie na świece późniejsze. Liczby sprawdzone osobnym kodem: 48 743 wyniki bez różnic, księgi, progi, B8, 60 decyzji głos po głosie.

| | HISTORIA (do 2026-05-03) | TEST (ostatnie 6 miesięcy) |
|---|---|---|
| Manager: transakcje, netto, t, po nocach | 643, +4,32, 1,1, +2,94 | 377, −1,28, −0,3, −2,65 |
| Kontrola bez progów | 779, +0,55, 0,2, −0,80 | 522, +1,01, 0,3, −0,26 |
| Manager na danych bez przewagi | −0,03; +1,87 | −8,41; −3,67 |

- **Wniosek:** nie ma zyskownej strategii. Wynik z HISTORII się nie powtórzył, a zależność od zgody odwróciła się (≥ 90%: −2,7 pipsa, 50–60%: +5,4). Las skurczył się sam do 83 reguł.

**Następne (Michał)**
1. `git pull`, `uv tool install -e runner --force`, restart `ia5 start`. Mac sam przebuduje las (kilka minut); v1 idzie do archiwum. Do tego czasu zakładka pokazuje informację o starym lesie.
2. Nie stroić progów pod TEST (F6). Czekać na LIVE. Przy odchyleniu ok. 74 pipsów na transakcję pokazanie +3 pipsów netto wymaga ok. 2400 transakcji, czyli ok. 3 lat w tym tempie.

**Znane problemy**
- Przez pomyłkę wykonano `git push --force-with-lease` na `main`, wbrew G4: nadpisał własny commit D-049 sprzed chwili (zmiana opisu). Rodzic ten sam (fd2d255), żaden cudzy commit nie zginął.
- Swapy są tylko szacunkiem (0,5 pipsa za noc), a pozycja trwa średnio 2,8 nocy.

## 2026-11-03 — sesja 7 (analiza: „najbardziej stabilna strategia”)

**Zrobione (bez zmian w kodzie)**
- Prototyp poszukiwania stabilności (poza repo): 3 622 konfiguracje z siatki `duzy` (≥ 200 transakcji, dodatnie w IS-A i IS-B, ≥ 5/8 par) → ranking po stabilności IS ponad dryf par (miesięczny Sharpe, ≥ 70% miesięcy na plusie, zysk/obsunięcie ≥ 2) → koszyk 10 reguł o korelacji dziennej ≤ 0,3.
- **IS koszyka:** 3 894 transakcje, t = 10,0, 90% miesięcy na plusie, zysk/obsunięcie 32. **Ta sama procedura na 3 zestawach danych bez przewagi:** t 7,4–8,4, 95–100% miesięcy na plusie, zysk/obsunięcie 22–31 — stabilność IS koszyka w całości tłumaczy wybór.
- **OOS koszyka otwarty raz** (drugie otwarcie OOS 2026-05-03 – 2026-11-03 po `ia5 search` gigant — liczone w chmurze, nie ma go w `~/.ia5/oos_ledger.json`): 1 210 transakcji, −0,03 R, 2/7 miesięcy na plusie, obsunięcie −67 R (w IS −19 R).
- RSI 2 (#12): poza przestrzenią `ia5 search` (bez okna B11, dokładanie do 5 pozycji z wagą do 3, wyjście „seria RSI”, trend jako nachylenie EMA w ATR). IS t = 3,2 — słabiej niż najlepsze z poszukiwania (4,55); różnica jest w OOS. Profil: 71% wygranych, warianty ze stopem ≈ 0 w IS (przewaga = brak stopu), 5 najgorszych epizodów dokładania = −32% całego zysku, najgorszy −465 pipsów × waga (USD/JPY 29.09.2025).

- Dwie nowe strategie do dashboardu (sesja 7, na prośbę Michała):
  - `strategies/examples/simple_v2_wszystkie_pary.py` — „simple” 1:1 na 8 parach: spadek 50 pipsów z 10 świec + pierwsza zielona, wyjście TP 1 × ATR14, SL 0,5 × ATR14, max 24 (najlepszy wariant IS wersji 1); 1 wariant. (Poprawka: pierwsza wersja pliku była rozbudową z siatką 12 × 233 — nie o to chodziło.)
  - `strategies/examples/rsi_trend_v3_bez_cad_gbp.py` — RSI 2 bez USD/CAD i EUR/GBP (najwyższy spread względem ATR; najsłabsze też w IS). Pary wybrane po obejrzeniu OOS wersji 2 — OOS nie jest czysty, łącznie 1 + 24 + 24 prób.

- `strategies/examples/powrot_v2.py` — FX-POWRÓT v2 (short po impulsie ≥ 2 × ATR100 i pierwszej czerwonej); TP „połowa drogi” przybliżone TP 1/1,5/2/3 × ATR14 + czas 60, bez SL; brakuje w silniku TP jako poziomu ceny z sygnału (do decyzji).

- **D-050:** `MAX_PAIRS` / `PAIR_RANK` w silniku (0.9.0) i u inwestorów; strategia łączona RSI 2 + Powrót = `laczona_rsi2_jedna_para.py` + `laczona_powrot_jedna_para.py` + jeden inwestor z obiema.

- `strategies/examples/crt_trzy_swiece.py` — CRT (3 świece, „Nitro Trades”) na H1: zebranie dołka/szczytu świecy 1 przez świecę 2 z zamknięciem w zakresie, wejście po zamknięciu świecy 3 za świecą 2; sesja NY (15–18 PL), bias z zebrania płynności 24 h, pierwszy układ dnia; zysk/ryzyko 1,5 jako ATR (TP/SL z poziomów ceny wymaga zmiany silnika).

- `strategies/examples/crt_v2_sma200.py` — CRT v2: filtr odległości od SMA200 (blisko ≤ 1 ATR14 / daleko ≥ 3 ATR14 / brak), 12 × 4 = 48 wariantów; filtr dodany po 🔴 wersji 1 (OOS nie jest czysty).

**Następne (Michał)**
1. Nie liczyć kolejnych przeszukiwań na OOS 2026-05 – 2026-11 (otwarty dwa razy).
2. Zamrozić RSI 2 #12 i/lub dać go inwestorowi z małym % — forward test.
3. Nowe przeszukiwanie (stabilność ponad dryf, z testem zerowym w raporcie) dopiero na nowych danych, z `--bez-oos`.

## 2026-11-03 — sesja 6

**Zrobione (D-048: FOREST)**
- `runner/ia5/forest_rules.py` (138 cech, 8 rodzin), `forest.py` (kucie), `forest_manager.py` (Manager, mapy, księgi, zapis stanu), `forest_report.py` (statystyki, raport, stan dla strony), `forest_run.py` (budowa, krok, test zerowy). `ia5 start` buduje las sam i liczy go po każdej kopii świec; `ia5 forest build|krok|status` to tylko sterowanie ręczne. Zakładka FOREST: `web/js/forest.js`. Reguły F1–F9 w `CLAUDE.md`.
- Testy: 22 nowe (cechy bez look-ahead, transakcje = `engine.simulate` co do pipsa, las nie widzi nic po kuciu, decyzje nie znają przyszłości, mapy tylko zamknięte, punkty za/przeciw, B8, B11, B12, nadrabianie co do bajta, ścisły JSON, `ia5 start`, publikacja, kontrola pozytywna lasu i map, szum). Razem z istniejącymi: pytest i Node zielone, CI zielone.
- **Pierwszy przebieg na prawdziwych świecach, 8 par, do 2026-11-03 10:00 UTC, 300 tys. kandydatów, 2 przebiegi zerowe, 7,7 min na 2 rdzeniach, kolejny krok ok. 7 s:**

| | MAPY (2025-10-31 – 2026-05-03) | OOS (2026-05-03 – 2026-11-03) | OOS bez przewagi (2 przebiegi) |
|---|---|---|---|
| Trafność inwestorów, średnia z 5 horyzontów | 49,58% | 49,43% | 49,74% / 49,96% |
| Księga A: brutto / netto na transakcję (pips) | +0,74 / −0,91 (2051) | −0,05 / −1,70 (2064) | −0,06 / −1,71; −0,47 / −2,12 |
| Księga B: brutto / netto | −0,71 / −2,38 (776) | +0,12 / −1,54 (922) | −0,41 / −2,05; +0,03 / −1,60 |
| Księga C: brutto / netto | −0,43 / −2,08 (2062) | +0,06 / −1,59 (2077) | +0,76 / −0,89; −0,81 / −2,46 |
| Czy z przewiduje wynik (ρ, p) | −0,028, p 0,064 | +0,021, p 0,126 | −0,007, p 0,53; +0,018, p 0,16 |

- Kapitał po roku z 10 000 USD: A 4115, B 6557, C 3415. Niemal cała strata to spread: ok. 4100 transakcji × 1,65 pipsa w A. N_eff 61 z 1000 inwestorów, średnia |ρ| 0,089.
- **Wniosek na dziś:** las nie ma przewagi na świecach, których nie widział, a mapy nie mają dowodu na przewidywanie. Manager na prawdziwym rynku wypada tak samo jak na danych bez przewagi. Mechanizm działa: kontrola pozytywna pokazuje, że gdy rynek ma zależność, las i mapy ją znajdują. W kuciu prawdziwe dane wyglądają lepiej niż zerowe (średnia CV 3,91 vs 3,05 / 1,55), ale to nie przetrwało poza próbę, a dane zerowe nie mają też korelacji między parami, więc to porównanie jest słabe.
- Pułapka do zapamiętania: na OOS wygrane rosną z najlepszym z (39,5% → 49,1%), ale na MAPY jest odwrotnie (z ≥ 2: 36,5%). Nie wolno z tego robić reguły.
- Horyzont księgi A to w 99,8% decyzji 5 świec: spread jest stały, a ruch rośnie z czasem. Księga B wybiera horyzont z map.

**Następne (Michał)**
1. `git pull`, `uv tool install -e runner --force`, restart `ia5 start`. Las zbuduje się sam i zastąpi podgląd policzony w tej sesji na gałęzi `data`. Od tej chwili liczy się LIVE.
2. Nie stroić K ani progu z pod wynik OOS (F6). Czekać na LIVE: żeby odróżnić +1 pips netto od zera przy odchyleniu ok. 27 pipsów, trzeba ok. 2900 niezależnych transakcji. Księga A robi ok. 340 miesięcznie, więc minimum 9 miesięcy, a przez zależność między parami raczej dłużej.

**Znane problemy**
- OOS otwarty raz w tej sesji, poza Makiem: dziennik na Macu tego nie liczy (D-048).
- `ia5 forest build` i `krok` nie mogą działać równocześnie z `ia5 start`, bo zapisują ten sam stan; nie ma blokady.
- Las jest zamrożony: nowe dane nie zmieniają inwestorów, tylko mapy. Nowy las = nowy eksperyment, nowa numeracja map.

## 2026-11-03 — sesja 5

**Zrobione (D-044: głębokie poszukiwanie)**
- `ia5 search` (`runner/ia5/search.py`, `search_rules.py`): 13 rodzin wyzwalaczy × za/przeciw × wyjścia silnika × trend × zmienność × sesja × dni × kierunek; siatki `szybki` 7 tys., `duzy` 0,71 mln, `gigant` 3,1 mln konfiguracji (każda na 8 parach naraz). IS-A (FDR 5%) → IS-B (t ≥ 2) → ≥ 5/8 par → płaskowyż → K = 20 wybranych tylko po IS → raz OOS (dziennik `~/.ia5/oos_ledger.json`). `--zero N`: całe poszukiwanie na danych bez przewagi (świece odbite z losowym znakiem), przed OOS. Wynik + `strategy.py` (≤ 12 konfiguracji) do dashboardu.
- Ten sam model co silnik: testy — transakcje = `engine.run` co do pipsa; zmiana cen w OOS nie zmienia rankingu IS; wygenerowana strategia przechodzi `check_code_on` i `checkStrategyCode`, sygnały = sygnały poszukiwania; reguły bez look-ahead; test zerowy zachowuje |ruchy|; podłożony efekt znaleziony, szum — nic.
- **Próba na prawdziwych świecach (kopia z gałęzi `data`, 8 par, do 2026-11-03 06:00 UTC), `duzy`, tylko IS, 2 przebiegi zerowe, OOS NIE otwarty:** 714 816 konfiguracji, 150 431 z wystarczającą liczbą transakcji, 10,7 min na 2 rdzeniach. Po FDR **0 odkrytych** (potrzeba t IS-A ≥ 4,97; najlepsze 4,55). Tylko 20% konfiguracji ma dodatnie R w IS-A po spreadzie, 7,7% w obu połówkach IS. Najlepszy min(t IS-A, t IS-B) = 2,91 vs 2,56 / 2,78 w danych bez przewagi. Wniosek: w tej przestrzeni reguł H1 nie ma przewagi, która przetrwa uczciwą korektę — najbliżej: Bollinger(20, 3) przeciw, wejście 13–17, wyjście po 96 świecach; impuls 1 świecy > 1,5 ATR za ruchem, 07–10.

**Następne (Michał)**
1. `git pull`, `uv tool install -e runner --force`.
2. `ia5 search --rozmiar gigant --zero 30` — 31 przebiegów (prawdziwy + 30 zerowych) po ok. 4–6 min na 8 rdzeniach (zmierzone: 3,6 min na parę na 1 rdzeniu) ≈ 2–3 h; 30 przebiegów zerowych daje p-wartość z rozdzielczością 1/31. OOS otwierany raz, na końcu. Wynik w `~/.ia5/searches/{run}/search.md`.
3. Dopiero potem ewentualnie `strategy.py` z tego katalogu do dashboardu.

**Znane problemy**
- Przy 1,5 roku IS i ~12 tys. świec na parę próg FDR dla setek tysięcy prób to t ≈ 5 — rzadko osiągalny dla prostych reguł H1. Gęstsza siatka podnosi próg, nie szanse.
- DSR w karcie dashboardu dla `strategy.py` widzi tylko jej warianty — prawdziwa liczba prób jest w `search.md`.

## 2026-10-31 — sesja 4

**Zrobione (D-039: tylko świece Yahoo)**
- Dukascopy usunięte z kodu, dokumentów i strony: `ia5 fetch`, `ia5 sync`, pobieranie M1, rozstrzyganie TP/SL na M1, mapa Dukascopy, wskaźnik „Pobieranie”. Jeden proces `ia5 start`: weryfikacja danych → nasłuch strategii; synchronizacja co godzinę.
- Pierwszy start na Macu sam usunie dane i wyniki Dukascopy (lokalnie i z gałęzi `data`) i wyśle policzone strategie do ponownego liczenia na Yahoo.
- Warstwa czyszczenia dla Yahoo sprawdzona na prawdziwych świecach (2 lata × 8 par): stare płaskie świece po zamknięciu i w święta odrzucane, granica tygodnia nie jest przerwą, 3 przerwy Yahoo (26, 6, 66 h) oznaczone — transakcje przez nie są anulowane.
- Kopia świec bez dziur po dłuższej przerwie Maca (wcześniej tylko 2 ostatnie miesiące). Przegląd zdrowia: kontrola „Kopia danych na Macu”, trójkąty skalibrowane na Yahoo, zamrożone notowania tylko w sesji. Strona i Apps Script: pierwsze ≤ 3 h tygodnia to „otwarcie tygodnia”, nie awaria.
- Pełny przebieg na prawdziwych świecach: `do_prepare` < 1 s, strategia „poranna sesja Europy” (18 wariantów × 8 par) 12 s. 116 testów + Node zielone.

- **D-040:** Stats — kalendarz danych dzień po dniu całej historii (miesiąc po miesiącu) zamiast dziennika 30 dni.

- **D-041:** lokalnie tylko świece Yahoo (8 par) i dane do liczenia z nich — reszta usuwana przy każdym starcie i synchronizacji; silnik odmawia liczenia na danych spoza Yahoo; kontrola „Dane lokalne” w przeglądzie zdrowia.

- **Strategia 5b** (`strategies/examples/donchian_d1_trail_v2.py`): strategia 5 na Yahoo — 0/48 wariantów na plusie, percentyl 44, mediana trzymania 18 h (stop 2–4 × ATR H1 ≈ 0,3–0,7 dziennego zakresu, nie mierzył hipotezy tygodniowych trendów). 5b: to samo wejście, stop początkowy 10/15 i kroczący 10/15/20 × ATR14(H1) (≈ 2–4 dzienne ATR), D1 bez niedzielnych skrawków. Zmiana po obejrzeniu OOS wersji 5 — OOS 5b nie jest czysty, łącznie 96 prób; rozstrzyga forward test.

- **Apps Script:** Yahoo 30.10.2026 17:59–18:25 UTC zwróciło dla USD/CAD i USD/CHF 63 notowania z czasem nie na pełnej godzinie; trafiły do Firestore (świece godzinowe obok są całe), warstwa czyszczenia je odrzuca (D5). Od teraz `tick` ich nie zapisuje (flaga `ts` + wpis w logu), a `lastTs` jest zawsze pełną godziną. Michał zgodził się je usunąć: funkcja `removeOffGrid()` w Apps Script (D-042); kopia na Macu zastępuje doczytane miesiące w całości.

- **RSI w wyraźnym trendzie** (1 wariant, Yahoo): 🟡 3/5 — OOS +9,7 pipsa, percentyl 99,7, bootstrap dodatni w IS i OOS; DSR był „—” (naprawione, D-043, PSR ≈ 0,9995), PBO przy 1 wariancie nie istnieje (decyzja otwarta). Do zamrożenia. Wersja 2 (`rsi_trend_pyramid_v2.py`, 24 warianty): filtr szoku, stop cenowy 2/3 ATR, łagodniejszy trend / EMA100 — OOS nie jest czysty.

- **RSI 2** (24 warianty): 🟡 4/5 — płaskowyż (8/8 wariantów bez stopu dodatnich w IS i OOS), PBO 0,03, percentyl 99,8; stop cenowy i filtr szoku nie pomogły, łagodniejszy trend dał 599 transakcji zamiast 358. Najlepszy wariant w oknie 07–17 (`rsi_trend_v2_okno.py`, liczone na kopii z gałęzi `data`): 286 transakcji, OOS +6,8 pipsa, percentyl 95,2, werdykt formalnie 🟢 — ale wariant wybrany po 25 próbach. Do zamrożenia: wersja 1, RSI 2 #1, wersja w oknie.

- **Inwestorzy (D-045, 2026-11-03):** zakładka Inwestorzy — dodawanie (nazwa, kapitał, % na wejście, strategie z wariantem), usuwanie, stan INWESTOR DZIAŁA, wykres kapitału, chronologiczna lista paper transakcji; liczenie na Macu (`ia5/investors.py`) co godzinę i po każdej zmianie listy; publikacja na gałęzi `data`. Wymaga nowych reguł Firestore (sekcja `investors`).

- **D-046:** nieudany forward test nie wyłącza już zamrożonej strategii na zawsze (RSI 2 wróci do forward testu przy starcie); przegląd zdrowia sprawdza wersję programu na Macu; zwijane panele w kartach.

- **D-047:** koniec fałszywych flag `ts@…` (bieżąca świeca Yahoo); błąd „Proces strategii przerwany” podaje powód (kod wyjścia).

**Następne (Michał)**
0. Wkleić nowe `firestore.rules` (Firebase → Firestore → Rules, `<OWNER_UID>` → swój UID → Publish), na Macu `cd ~/IA5 && git pull` i ponownie `ia5 start`.
1. Wkleić nowy `apps_script/Code.gs` do Apps Script (bez fałszywych flag „luka” na otwarciu tygodnia). Opcjonalnie raz `backfill()` — uzupełni 3 przerwy Yahoo, jeśli Yahoo ma już te świece.
2. Na Macu: zatrzymać `ia5 fetch` i `ia5 start` (Ctrl+C), `git pull`, potem tylko `ia5 start` (jeden terminal). Pierwszy start usunie dane Dukascopy i przeliczy strategie.

**Znane problemy**
- Historia krótka (od 2024-10): OOS ≈ 6 miesięcy, mało transakcji w rzadkich strategiach — werdykty będą częściej 🟡/🔴 z braku mocy, nie z braku przewagi.
- TP i SL w tej samej świecy zawsze SL (brak danych wewnątrz świecy) — pesymizm rośnie przy ciasnych wyjściach ATR.

## 2026-10-27 — sesja 3

**Zrobione**
- Stats: **mapa pokrycia danych** (D-022) — 8 par × miesiące, Dukascopy od 2003 i Yahoo 730 dni; statusy miesięcy, dziury tylko jednej pary vs luki wspólne, potwierdzenie z drugiego źródła, cienkie godziny, lista luk co do godziny po kliknięciu, „największe dziury”, pokrycie % i ile miesięcy / godzin jeszcze brakuje. W trakcie pierwszego pobierania wypełnia się na żywo.
- Mac: `ia5/coverage.py`, publikacja `coverage/coverage.json` na gałąź `data`, `heartbeat.sync`; naprawione kasowanie `job` w heartbeacie po każdej parze.
- Testy: kalendarz wektorowy vs `is_expected_bar` (każda godzina 2003–2026), podłożone luki, przepływ `do_sync` bez sieci, publikacja tylko przy zmianie, logika mapy w Node. Zrzuty w headless Chromium 1440 / 390 px (spoczynek, pobieranie na żywo, klik w miesiąc, klik w parę, Yahoo).

- **Przegląd zdrowia** (D-023): `ia5/health.py`, `ia5 health`, co godzinę w `ia5 start`, panel „Stan systemu” w Stats, liczba problemów w nagłówku (zamiast kafelka „Kontrola krzyżowa”).

- **Dźwignia 30:1** (D-024, zmiana B4 na polecenie Michała), `ENGINE_VERSION` 0.1.0.
- **Pobieranie Dukascopy (D-025):** niepełne miesiące zapisywane od razu z listą brakujących dni, kolejne przebiegi pobierają tylko brakujące; szybciej (8 dni naraz, 3 próby); mapa publikowana po każdej parze w trakcie długiego pobierania.

- Stats: audyt Yahoo świeca po świecy (3 tygodnie, D-027), kafelek przeglądu z listą problemów, usunięte flagi jako osobna lista; tempo pobierania Dukascopy dobierane do dławienia (D-026).

- **B11 (D-028):** handel tylko 07:00–17:00 czasu polskiego (silnik + benchmark), `ENGINE_VERSION` 0.2.0; święta 25.12 i 1.01 w kalendarzu; dziury tylko tam, gdzie rynek działał i cena się ruszała; mapa Dukascopy: wysokość = ile pobrano, kolor = wielkość dziur.

- **Pobieranie Dukascopy (D-029):** przebieg szybki + naprawczy, krótkie limity, postęp i szacowany czas w logu. Stan 27.10 13:11 UTC: EUR/USD 99%, USD/JPY ~25%, pozostałe 6 par 0%.

- **B11 (D-030):** zamknięcie najpóźniej 23:00 czasu polskiego, `ENGINE_VERSION` 0.3.0; Dukascopy czeka przy pełnej blokadzie serwera (503).

- **D-031: dwa procesy.** `ia5 fetch` pobiera Dukascopy para po parze do końca (EUR/USD najpierw), dni odrzucane długo → niedostępne; `ia5 start` liczy tylko na zatwierdzonych miesiącach EUR/USD (`data/h1_ready/`). Luki ≤ 3 h uzupełnione i oznaczone, dłuższe anulują transakcje (B12, D8), także w benchmarku. `ENGINE_VERSION` 0.4.0. Nagłówek dashboardu: nowy wskaźnik „Pobieranie”; mapa na żywo z pobieracza. 101 testów + Node zielone.

- **D-032:** wyjście na dowolnej świecy (bez 23:00), anuluje tylko przerwa w dostępie do danych; weekend/święto/cisza nie. `ENGINE_VERSION` 0.5.0.
- **D-033:** Apps Script co 1 min + rundy co 15 s po pełnej godzinie; nagłówek i Stats → Yahoo: czerwony zegar od pełnej godziny do zapisu, audyt ostatniej doby z godzinami.
- Wykres transakcji: okna zamiast sklejonych wycinków, nawigacja ← → (D-031a). 107 testów + Node zielone.

- **D-034:** dokładanie pozycji (`PYRAMID`), wagi pozycji (|sygnał| mnoży depozyt), wyjście `rsi_streak`, `HOURS = False` dla strategii; `ENGINE_VERSION` 0.6.0. Strategie „RSI 70/30 w silnym trendzie” w dwóch wersjach: `strategies/examples/rsi_trend_pyramid.py` i `rsi_trend_single.py`. 122 testy + Node zielone.

- Analiza „RSI 70/30 w silnym trendzie” (obie wersje 🔴): straty z braku stopu cenowego (do −332 pips), wejście w chwili przebicia łapie początki odwróceń, dokładanie powiększa obsunięcie (−25% przy 5% depozytu), OOS 2021–2024 ujemny, tylko EUR/USD. Nowa strategia `strategies/examples/trend_pullback_v2.py`: 32 wejścia × 39 wyjść (każde z SL) = 1248 wariantów, ok. 70 s na 23 latach EUR/USD.

- Strategia 3 (🔴): stopy zadziałały (max obsunięcie −2,5% przy 5%), ale brak przewagi w całej siatce (średnio −0,04 R, 27% wariantów dodatnich, korelacja IS–OOS 0,12, PBO 0,79). Filtr H4 (EMA50) dublował EMA200 H1 — identyczne wyniki; poprawione w nowych strategiach na D1.
- **D-035:** stop kroczący (`trail`), limit czasu w `EXITS` do 480 świec, `ENGINE_VERSION` 0.7.0. Strategie 4 i 5: `donchian_d1_trend.py` (8 × 12 = 96 wariantów), `donchian_d1_trail.py` (8 × 6 = 48).

- Strategia 4 (🔴): trend-following IS +0,04 R, OOS −0,11 R, korelacja IS–OOS −0,19 — EUR/USD trendował do ~2014, potem nie.
- **D-036:** badanie na niezależnych danych (`research/`): jedyny efekt, który przeszedł filtr na 8 parach — EUR/USD słabnie w porannej sesji Europy. Strategia `eurusd_europe_morning.py` (3 × 6 = 18 wariantów); na danych badania (nie niezależny test) 🟡 4/5.

- Strategia 5 (sezon EUR/USD, Dukascopy): 🟡 4/5 — percentyl 100, PBO 0,07, OOS +0,7 pips; lata 2003–2011 (niewidziane w badaniu) w 7/9 dodatnie. DSR 0,60 — przewaga na transakcję mała (+1,7 pips), słabnie od 2020.
- **D-037:** `ia5 scan` — skaner hipotez (5,7 tys. / z `--duzy` 160 tys. reguł na parę), FDR + potwierdzenie, OOS pominięty; `df.attrs["pair"]` w strategiach.

- **Skan 2026-10-27 22:06** (`--duzy`, tylko EUR/USD + USD/JPY z danymi): 312 tys. reguł, próg t ≥ 4,23, 7 odkrytych, 1 potwierdzona (EUR/USD long w grudniu 01–08 Londynu). Poranny short EUR/USD nie przeszedł progu duże siatki — za dużo słabych reguł podnosi poprzeczkę.
- **D-038:** silnik liczy wszystkie pary z zatwierdzonymi miesiącami (zmiana D8 za zgodą Michała). Skaner: lata dodatnie, „najbliżej progu”, opis danych per para.

- **Skany 2026-10-28** (standard 11 tys. i duży 313 tys. reguł; dane nadal tylko EUR/USD i USD/JPY ~ połowa historii): potwierdzona 1 reguła (EUR/USD long w grudniu nocą, 17/18 lat dodatnich); najbliżej progu — poranny short EUR/USD (15–16/18 lat, płaskowyż). Reguły o 22–23 Londynu (godzina rolowania, realny spread wyższy) odrzucone jako artefakt kosztów. Strategia `eurusd_seasonal_pair.py`: oba składniki, 2 warianty, `HOURS = False` (wymaga zgody na wyjątek B11).

**Następne (Michał)**
0. Wkleić nowy `apps_script/Code.gs` do Apps Script, zapisać i **raz uruchomić `installTrigger()`** (wyzwalacz co 1 min zamiast co 5).
1. Na Macu: przerwij działające `ia5 start` (Ctrl+C), `git pull`. Potem **dwa terminale**: w pierwszym `ia5 fetch` (pobiera, działa bez końca), w drugim `ia5 start` (liczy).
2. Strategie policzone przed 0.5.0 dashboard oznaczy jako nieaktualne — „Policz ponownie” (bez limitu 23:00 wyniki się zmienią).

**Znane problemy**
- `ia5 start` ładuje całe M1 EUR/USD do pamięci przy przebudowie danych do liczenia (kilkaset MB, raz po zmianie plików).
- Miesiąc, z którego nic nie zeszło (pełna blokada), nie jest nigdy uznawany za niedostępny — pobieracz wraca do niego co obieg; do tego czasu jest długą luką.
- Próg „wspólnej” luki (≥ połowa par) i „bez ruchu” (≤ 3 h, < 1 pips) to założenia; do kalibracji na prawdziwych danych Dukascopy.

## 2026-10-26 — sesja 2

**Zrobione**
- Dashboard: nowy design (D-019) — płasko, jeden akcent, poświata tylko na kropkach stanu. Nagłówek: zakładki + Dane i Mac obok siebie + flagi (tylko gdy są) + jeden kafelek „8 par”. Kafle KPI usunięte.
- Nowa zakładka **Stats**: świece w bazie, latencja, kontrola krzyżowa, flagi, **dziennik dzień po dniu** (30 dni, dodane / oczekiwane, per para), tabela par, lista flag.
- Apps Script: `meta/status.daily` (D-020) + ręczne `rebuildDaily()`.
- Dukascopy: naprawiona trwała luka na końcu miesiąca, gdy `ia5 start` nie działał w ostatnim dniu miesiąca (D-021); test regresji.
- Sprawdzone w headless Chromium na 1440 / 1100 / 390 px (lista, Stats, karta DEMO), bez błędów JS (błędy w logu to tylko blokowane czcionki i limit API GitHub w sesji Claude).

**Następne (Michał)**
1. Wkleić nowy `apps_script/Code.gs` do Apps Script (zapisz). Najbliższy `tick()` sam zasieje dziennik z bazy — Stats pokaże go od razu.
2. Na Macu `git pull` — poprawka luk Dukascopy działa przy następnym `ia5 start`.

**Znane problemy**
- Dziennik w Stats liczy świece Yahoo. Kompletność Dukascopy dzień po dniu (dane do backtestów) — do zrobienia: Mac mógłby publikować ją na gałąź `data`.

## 2026-10-26 — sesja 1

**Zrobione (kod w repo, testy zielone — 75)**
- E0: infrastruktura, CI, Pages, reguły Firestore, SETUP.
- E1: Apps Script (Yahoo → Firestore co 5 min, kontrola jakości, latencja) — uruchomione przez Michała.
- E2: `ia5 start` — Dukascopy M1 → H1, sync Yahoo, kontrole, gałąź `data`, heartbeat, kolejka, resync co 6 h, forward test zamrożonych.
- E3: wskaźniki zgodne z TA-Lib, silnik 233 wyjść (B1–B8, resolver M1), zgodność z backtesting.py, sandbox + detektor look-ahead (cięcia + zaburzenie przyszłości).
- E4: dashboard — status, lista (szukaj, sortuj, usuń), okno nowej strategii z kontrolą na żywo, karta strategii (werdykt, walidacja, filtry par/kierunku/próby/depozytu, ranking, heatmapa TP×SL, krzywa wyjść czasowych, kapitał + obsunięcie, świece z transakcjami, rozbicia, tabela + CSV, raport dla Claude, zamrażanie, ponowne liczenie). Przetestowany w headless Chromium (bez błędów konsoli), także na szerokości telefonu.
- E5: walidacja — benchmark losowych wejść, DSR, PBO (CSCV), walk-forward, bootstrap, spread ×1,5/×2/faktyczny, kapitał 5–30%, werdykt.
- Reguła „zrób mi strategię” (K1–K3, `docs/STRATEGIE.md`), `scripts/check_strategy.py`, `ia5 check`, 6 przykładów w `strategies/examples/`.
- Sprawdzone na żywej stronie (przeglądarka w aplikacji Claude): status z Firestore (DZIAŁA, 97 808 świec, 0 flag), karta DEMO z gałęzi `data` (fragmenty Parquet zakresami HTTP), 0 błędów konsoli.
- DEMO na gałęzi `data`: strategia z przykładu CLAUDE.md policzona na prawdziwym EUR/USD H1 2017–2018 (dane z backtesting.py) — do podglądu, usuwa się przyciskiem.

**Następne (Michał)**
1. ✅ Logowanie, UID w regułach, usuwanie strategii — działa.
2. ✅ Dukascopy pobiera się na Macu.
3. Na Macu: `~/.ia5/config.json` = `{"owner_uid": "<UID>"}`, instalacja i `ia5 start` (docs/SETUP.md).
4. Pierwsza własna strategia z dashboardu → sprawdzić cały obieg.

**Znane problemy / ryzyka**
- Format plików Dukascopy potwierdzony na Macu (2026-10-26): EURUSD 2003-06 bid 1,17815 / ask 1,17825, spread 1 pips, minuty bez wolumenu pomijane przy budowie H1.
- Windows: `403 Missing or insufficient permissions` ustąpiło po dodaniu roli w IAM (z opóźnieniem propagacji) — o 15:44 heartbeat z hosta `1h85476gv9` w stanie `syncing`, czyli `ia5 start` przeszedł przez Firestore i zaczął pobierać Dukascopy. Do potwierdzenia pełnym przebiegiem.
- Yahoo bez oficjalnego API (tylko monitoring). Święta poza kalendarzem sesji (D-009).
- `clasp` nieustawiony — kod Apps Script wklejany z repo.
- O5 (swapy) otwarte.
