"""Cechy H1 (tylko przeszłość, na zamknięciu świecy t) i kubełki warunków dla szerokiego przeszukania godzinowego."""
import numpy as np
import pandas as pd
from pathlib import Path

from features import PAIRS, SPREAD, CCYS, pip, rsi, atr, streak, strength as strength_d1, load as load_d1

HS = np.array([1, 2, 4, 8, 16, 24])          # trzymanie w godzinach
H1 = Path("/home/claude/work/h1_ready")
TZ = "Europe/Warsaw"


def prank(x, n=500):
    return x.rolling(n, min_periods=200).rank(pct=True)


def load():
    out = {}
    for p in PAIRS:
        d = pd.read_parquet(H1 / f"{p}.parquet")
        d.index = pd.to_datetime(d.ts, unit="s", utc=True)
        out[p] = d
    return out


def strength_h1(data, k):
    closes = pd.DataFrame({p: np.log(data[p].close) for p in PAIRS})
    rets = closes.diff(k)
    s = {}
    for c in CCYS:
        cols = [rets[p] if p[:3] == c else -rets[p] for p in PAIRS if c in (p[:3], p[3:])]
        s[c] = pd.concat(cols, axis=1).mean(axis=1, skipna=True)
    return pd.DataFrame(s)


def d1_background(d1, strg_d1, p, h1_index):
    """Cechy z zamkniętych dni (percentyle jak w badaniu D1), przeniesione na H1 od zamknięcia dnia."""
    d = d1[p]
    base, quote = p[:3], p[3:]
    f = pd.DataFrame(index=d.index)
    for k in (60, 250):
        sg = strg_d1[k].reindex(d.index)
        f[f"dsila{k}"] = (sg[base] - sg[quote]).rolling(500, min_periods=200).rank(pct=True)
        f[f"dret{k}"] = np.log(d.close).diff(k).rolling(500, min_periods=200).rank(pct=True)
    a = atr(d, 20)
    f["ddsma20"] = ((d.close - d.close.rolling(20).mean()) / a).rolling(250, min_periods=120).rank(pct=True)
    close_time = pd.to_datetime(d.close_ts, unit="s", utc=True)
    f.index = close_time
    f = f[~f.index.duplicated()].sort_index()
    return f.reindex(h1_index, method="ffill")          # wartość dnia d dostępna od jego zamknięcia


def buckets_for(p, d, strg, bg):
    c, h, lo, o = d.close, d.high, d.low, d.open
    a24 = atr(d, 24)
    B = {}

    def pct(name, x, n=500):
        r = prank(x, n)
        B[f"{name}<=10"], B[f"{name}<=25"] = r <= 0.10, r <= 0.25
        B[f"{name}>=75"], B[f"{name}>=90"] = r >= 0.75, r >= 0.90

    lc = np.log(c)
    for k in (1, 2, 3, 6, 12, 24, 48, 120):
        pct(f"ret{k}", lc.diff(k))
    for n in (6, 12, 24, 48, 120, 240):
        pct(f"dsma{n}", (c - c.rolling(n).mean()) / a24)
    for n, lo_, hi_ in ((2, 10, 90), (3, 15, 85), (6, 25, 75), (14, 30, 70)):
        r = rsi(c, n)
        B[f"rsi{n}<{lo_}"], B[f"rsi{n}>{hi_}"] = r < lo_, r > hi_
    ibs = (c - lo) / (h - lo).replace(0, np.nan)
    B["ibs<0.2"], B["ibs>0.8"] = ibs < 0.2, ibs > 0.8
    pct("range", (h - lo) / a24)
    pct("atr", a24 / c, 1000)
    er = (c - c.shift(24)).abs() / c.diff().abs().rolling(24).sum()
    B["er24<0.15"], B["er24>0.35"] = er < 0.15, er > 0.35
    st = streak(np.sign(c.diff()))
    for k in (3, 4, 5):
        B[f"down{k}"], B[f"up{k}"] = st <= -k, st >= k
    for n in (12, 24, 120):
        B[f"hi{n}"], B[f"lo{n}"] = c >= h.rolling(n).max().shift(1), c <= lo.rolling(n).min().shift(1)
    # poziomy dnia (dzień londyński) i sesji azjatyckiej — tylko świece do t włącznie
    loc = d.index.tz_convert("Europe/London")
    day = pd.Series(loc.normalize(), index=d.index)
    dhi, dlo = h.groupby(day).cummax(), lo.groupby(day).cummin()
    dop = o.groupby(day).transform("first")
    pct("odotw", (c - dop) / a24)                                  # odległość od otwarcia dnia
    prev = pd.DataFrame({"h": h, "l": lo}).groupby(day).agg({"h": "max", "l": "min"}).shift(1)
    ph = day.map(prev["h"])
    pl = day.map(prev["l"])
    B["hi_wczoraj"], B["lo_wczoraj"] = c > ph, c < pl
    asia = (loc.hour >= 0) & (loc.hour < 7)
    ah = h.where(asia).groupby(day).cummax().groupby(day).ffill()
    al = lo.where(asia).groupby(day).cummin().groupby(day).ffill()
    after = pd.Series(~asia, index=d.index)
    B["hi_azja"], B["lo_azja"] = after & (c > ah), after & (c < al)
    B["szczyt_dnia"], B["dolek_dnia"] = c >= dhi, c <= dlo
    # czas: godzina WEJŚCIA (t+1) w czasie polskim i dzień tygodnia
    nxt = (d.index + pd.Timedelta(hours=1)).tz_convert(TZ)
    for hh in range(7, 17):
        B[f"godz_{hh:02d}"] = pd.Series(nxt.hour == hh, index=d.index)
    for i, nm in enumerate(["pn", "wt", "sr", "cz", "pt"]):
        B[f"dzien_{nm}"] = pd.Series(nxt.weekday == i, index=d.index)
    # siła walut na H1 i tło dzienne
    base, quote = p[:3], p[3:]
    for k in (6, 24, 120):
        sg = strg[k].reindex(d.index)
        pct(f"sila{k}", sg[base] - sg[quote])
    for col in bg.columns:
        x = bg[col]
        B[f"{col}<=25"], B[f"{col}>=75"] = x <= 0.25, x >= 0.75
        B[f"{col}<=10"], B[f"{col}>=90"] = x <= 0.10, x >= 0.90
    names = list(B)
    M = np.vstack([B[k].reindex(d.index).fillna(False).to_numpy(bool) for k in names])
    return names, M, a24


def forward(d, a24, pair):
    """fwd[h, t] = (open[t+1+h] − open[t+1]) / ATR24[t]; NaN, gdy przerwa albo świeca uzupełniona po drodze (B12)."""
    o = d.open.to_numpy()
    bad_bar = (d.gap_before.to_numpy() > 0) | d.filled.to_numpy().astype(bool)
    T = len(o)
    A = a24.to_numpy()
    cb = np.cumsum(bad_bar)
    fwd = np.full((len(HS), T), np.nan)
    for i, hh in enumerate(HS):
        e, x = np.arange(T) + 1, np.arange(T) + 1 + hh
        ok = x < T
        r = np.full(T, np.nan)
        r[ok] = (o[x[ok]] - o[e[ok]]) / A[ok]
        bad = np.zeros(T, bool)
        bad[ok] = (cb[x[ok]] - cb[np.maximum(np.minimum(e[ok], T - 1) - 2, 0)]) > 0
        r[bad] = np.nan
        fwd[i] = r
    cost = SPREAD[pair] * pip(pair) / A
    return fwd, cost
