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
