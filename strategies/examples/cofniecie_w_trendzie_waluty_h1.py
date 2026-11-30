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
