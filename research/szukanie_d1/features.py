"""Cechy dzienne (tylko przeszłość, wartość na zamknięciu dnia t) i kubełki warunków dla szerokiego przeszukania D1."""
import numpy as np
import pandas as pd
from pathlib import Path

PAIRS = ["EURUSD", "USDJPY", "GBPUSD", "EURGBP", "AUDUSD", "USDCHF", "USDCAD", "EURJPY"]
SPREAD = {"EURUSD": 0.9, "USDJPY": 1.4, "GBPUSD": 1.5, "EURGBP": 1.7, "AUDUSD": 1.7, "USDCHF": 1.9, "USDCAD": 2.0,
          "EURJPY": 2.1}
CCYS = ["EUR", "USD", "JPY", "GBP", "AUD", "CHF", "CAD"]
HS = np.array([1, 2, 3, 5, 10, 20])
DATA = Path("/home/claude/work/d1_ready")


def pip(pair):
    return 0.01 if "JPY" in pair else 0.0001


def rsi(x, n):
    d = x.diff()
    up = d.clip(lower=0).ewm(alpha=1 / n, adjust=False, min_periods=n).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False, min_periods=n).mean()
    return 100 - 100 / (1 + up / dn)


def atr(df, n):
    pc = df.close.shift(1)
    tr = pd.concat([df.high - df.low, (df.high - pc).abs(), (df.low - pc).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1 / n, adjust=False, min_periods=n).mean()


def prank(x, n=250):
    return x.rolling(n, min_periods=120).rank(pct=True)


def streak(sign):
    s = sign.fillna(0).to_numpy()
    out = np.zeros(len(s))
    for i in range(1, len(s)):
        out[i] = out[i - 1] + s[i] if s[i] != 0 and np.sign(out[i - 1]) in (0, s[i]) else s[i]
    return pd.Series(out, index=sign.index)


def load():
    out = {}
    for p in PAIRS:
        d = pd.read_parquet(DATA / f"{p}.parquet")
        d["day"] = pd.to_datetime(d.ts, unit="s", utc=True).dt.tz_convert("Europe/London").dt.normalize().dt.tz_localize(None)
        d["day"] = d["day"] + pd.Timedelta(hours=12)   # znacznik = północ w Londynie; +12 h = data dnia
        d["day"] = d["day"].dt.normalize()
        out[p] = d.set_index("day")
    return out


def strength(data, k):
    """Siła waluty: średnia zmian log z k dni ze wszystkich par (tylko dni wspólne)."""
    closes = pd.DataFrame({p: np.log(data[p].close) for p in PAIRS})
    rets = closes.diff(k)
    s = {}
    for c in CCYS:
        cols = []
        for p in PAIRS:
            if p[:3] == c:
                cols.append(rets[p])
            elif p[3:] == c:
                cols.append(-rets[p])
        s[c] = pd.concat(cols, axis=1).mean(axis=1, skipna=True)
    return pd.DataFrame(s)


def buckets_for(p, d, strg):
    """Zwraca (nazwy, macierz bool) kubełków dla pary p."""
    c, h, lo = d.close, d.high, d.low
    a20 = atr(d, 20)
    B = {}

    def pct_buckets(name, x, n=250):
        r = prank(x, n)
        B[f"{name}<=10"] = r <= 0.10
        B[f"{name}<=25"] = r <= 0.25
        B[f"{name}>=75"] = r >= 0.75
        B[f"{name}>=90"] = r >= 0.90

    for k in (1, 2, 3, 5, 10, 20, 60, 120, 250):
        pct_buckets(f"ret{k}", np.log(c).diff(k), 500 if k >= 60 else 250)
    for n in (5, 10, 20, 50, 100, 200):
        pct_buckets(f"dsma{n}", (c - c.rolling(n).mean()) / a20)
    for n, lo_, hi_ in ((2, 10, 90), (3, 15, 85), (5, 25, 75), (14, 30, 70)):
        r = rsi(c, n)
        B[f"rsi{n}<{lo_}"] = r < lo_
        B[f"rsi{n}>{hi_}"] = r > hi_
    ibs = (c - lo) / (h - lo).replace(0, np.nan)
    B["ibs<0.2"], B["ibs>0.8"] = ibs < 0.2, ibs > 0.8
    pct_buckets("range", (h - lo) / a20)
    pct_buckets("atr", a20 / c)
    pct_buckets("atr5_50", atr(d, 5) / atr(d, 50))
    er = (c - c.shift(20)).abs() / c.diff().abs().rolling(20).sum()
    B["er20<0.15"], B["er20>0.35"] = er < 0.15, er > 0.35
    st = streak(np.sign(c.diff()))
    for k in (3, 4, 5):
        B[f"down{k}"] = st <= -k
        B[f"up{k}"] = st >= k
    for n in (10, 20, 55, 250):
        B[f"hi{n}"] = c >= c.rolling(n).max()
        B[f"lo{n}"] = c <= c.rolling(n).min()
    for n in (20, 55):
        mx, mn = h.rolling(n).max(), lo.rolling(n).min()
        pos = (c - mn) / (mx - mn)
        B[f"don{n}<0.2"], B[f"don{n}>0.8"] = pos < 0.2, pos > 0.8
    sma200 = c.rolling(200).mean()
    B["sma200up"] = sma200 > sma200.shift(20)
    B["sma200dn"] = sma200 < sma200.shift(20)
    B["c>sma200"], B["c<sma200"] = c > sma200, c < sma200
    s50 = c.rolling(50).mean()
    B["s50>s200"], B["s50<s200"] = s50 > sma200, s50 < sma200
    B["inside"] = (h <= h.shift(1)) & (lo >= lo.shift(1))
    rng = h - lo
    B["nr7"] = rng <= rng.rolling(7).min()
    # kalendarz (dzień sygnału = dzień t, wejście następnego dnia handlu)
    wd = pd.Series(d.index.weekday, index=d.index)
    for i, nm in enumerate(["pn", "wt", "sr", "cz", "pt"]):
        B[f"dzien_{nm}"] = wd == i
    m = pd.Series(d.index.to_period("M"), index=d.index)
    rank_in_month = m.groupby(m).cumcount()
    left_in_month = m.groupby(m).cumcount(ascending=False)
    B["mies_koniec1"] = left_in_month == 0
    B["mies_koniec3"] = left_in_month <= 2
    B["mies_poczatek3"] = rank_in_month <= 2
    B["mies_srodek"] = (rank_in_month >= 8) & (left_in_month >= 8)
    for q in (1, 2, 3, 4):
        B[f"kw{q}"] = pd.Series(d.index.quarter, index=d.index) == q
    # siła walut (przekrojowo)
    base, quote = p[:3], p[3:]
    for k in (5, 20, 60, 250):
        sg = strg[k].reindex(d.index)
        diff = sg[base] - sg[quote]
        pct_buckets(f"sila{k}", diff, 500)
    names = list(B)
    M = np.vstack([B[k].reindex(d.index).fillna(False).to_numpy(bool) for k in names])
    return names, M, a20


def forward(d, a20, pair):
    """fwd[h, t] = (open[t+1+h] − open[t+1]) / ATR20[t]; NaN przy przerwie w danych. Koszt spreadu w R."""
    o = d.open.to_numpy()
    gap = d.gap_before.to_numpy().astype(bool)
    T = len(o)
    A = a20.to_numpy()
    fwd = np.full((len(HS), T), np.nan)
    cg = np.cumsum(gap)
    for i, hh in enumerate(HS):
        e, x = np.arange(T) + 1, np.arange(T) + 1 + hh
        ok = x < T
        r = np.full(T, np.nan)
        r[ok] = (o[x[ok]] - o[e[ok]]) / A[ok]
        bad = np.zeros(T, bool)
        bad[ok] = (cg[x[ok]] - cg[np.minimum(e[ok], T - 1)]) > 0
        r[bad] = np.nan
        fwd[i] = r
    cost = SPREAD[pair] * pip(pair) / A
    return fwd, cost
