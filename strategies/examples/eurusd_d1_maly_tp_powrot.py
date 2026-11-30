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
