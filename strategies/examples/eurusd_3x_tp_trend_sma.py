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
