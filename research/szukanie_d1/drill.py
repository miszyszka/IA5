"""Drążenie rodziny „cofnięcie w silnym trendzie waluty” — symulacja transakcji z różnymi wyjściami, 8 par, D1.

Wejście: na open dnia po sygnale. Sygnał long: trend waluty bazowej względem kwotowanej silny (percentyl ≥ q_tr) ORAZ
cena daleko pod SMA(n) (percentyl odległości ≤ q_pb). Short — lustro. Wyjścia: czas H; powrót do SMA(n) (zamknięcie po
drugiej stronie → wyjście na open następnego dnia) z limitem; TP/SL w ATR20. SL i TP w tej samej świecy → SL (B5).
Ocena: miesięczny wynik portfela (suma R), t z miesięcy, osobno odkrycie / potwierdzenie / odłożone."""
import itertools
import sys
import numpy as np
import pandas as pd
from numba import njit

sys.path.insert(0, "/home/claude/work")
from features import PAIRS, SPREAD, load, strength, atr, prank, pip, rsi  # noqa: E402

SPLITS = (pd.Timestamp("2015-01-01"), pd.Timestamp("2022-01-01"))


@njit(cache=True)
def simulate(sig, o, h, lo, c, a, exitflag, gap, tp, sl, cap, cost, tplev):
    """sig: +1/−1/0 na dniu t. Zwraca listę (t_sygnału, wynik R netto, dni). Jedna pozycja naraz."""
    T = len(o)
    res_t = np.empty(T, np.int64)
    res_r = np.empty(T)
    res_d = np.empty(T, np.int64)
    k = 0
    t = 0
    while t < T - 2:
        d = sig[t]
        if d == 0 or np.isnan(a[t]):
            t += 1
            continue
        e = t + 1
        px = o[e]
        R = a[t]
        tpp = px + d * tp * R if tp > 0 else (tplev[t] if tp < 0 else np.nan)
        if tp < 0 and (np.isnan(tpp) or (tpp - px) * d <= 0):
            t += 1
            continue
        slp = px - d * sl * R if sl > 0 else np.nan
        x = -1
        xpx = 0.0
        bad = False
        j = e
        while j < T:
            if j > e and gap[j]:
                bad = True
                break
            hit_sl = sl > 0 and ((d > 0 and lo[j] <= slp) or (d < 0 and h[j] >= slp))
            hit_tp = tp != 0 and ((d > 0 and h[j] >= tpp) or (d < 0 and lo[j] <= tpp))
            if hit_sl:
                xpx = slp
                if j > e and ((d > 0 and o[j] < slp) or (d < 0 and o[j] > slp)):
                    xpx = o[j]
                x = j
                break
            if hit_tp:
                xpx = tpp
                x = j
                break
            if j - e + 1 >= cap:
                xpx = c[j]
                x = j
                break
            if exitflag[j] * d > 0 and j + 1 < T:   # warunek wyjścia na zamknięciu j → open j+1
                xpx = o[j + 1]
                x = j + 1
                break
            j += 1
        if x < 0 or bad:
            t = (j if j > t else t) + 1
            continue
        res_t[k] = t
        res_r[k] = d * (xpx - px) / R - cost[t]
        res_d[k] = x - e + 1
        k += 1
        t = x                     # następny sygnał najwcześniej na zamknięciu dnia wyjścia
    return res_t[:k], res_r[:k], res_d[:k]


def prep():
    data = load()
    strg = {k: strength(data, k) for k in (20, 60, 120, 250)}
    P = {}
    for p in PAIRS:
        d = data[p].copy()
        a20 = atr(d, 20)
        base, quote = p[:3], p[3:]
        feats = {}
        for k in (20, 60, 120, 250):
            sg = strg[k].reindex(d.index)
            feats[f"sila{k}"] = prank(sg[base] - sg[quote], 500)
            feats[f"ret{k}"] = prank(np.log(d.close).diff(k), 500)
        for n in (5, 10, 20, 50):
            feats[f"dsma{n}"] = prank((d.close - d.close.rolling(n).mean()) / a20)
        for n in (2, 3, 5):
            feats[f"rsi{n}"] = rsi(d.close, n) / 100
        feats["ret5"] = prank(np.log(d.close).diff(5))
        feats["ret3"] = prank(np.log(d.close).diff(3))
        P[p] = dict(d=d, a=a20, f=feats, cost=(SPREAD[p] * pip(p) / a20).fillna(1.0).to_numpy())
    return P


def rule_signal(P, p, trend, q_tr, pb, q_pb, mode="sym"):
    f = P[p]["f"]
    tr, pbv = f[trend], f[pb]
    long_ = (tr >= q_tr) & (pbv <= q_pb)
    short = (tr <= 1 - q_tr) & (pbv >= 1 - q_pb)
    if mode == "long":
        short = short & False
    if mode == "short":
        long_ = long_ & False
    return (long_.fillna(False).astype(int) - short.fillna(False).astype(int)).to_numpy().astype(np.int64)


def exit_flag(P, p, kind, n=20):
    d = P[p]["d"]
    if kind != "sma":
        return np.zeros(len(d), np.int64)
    s = d.close.rolling(n).mean()
    # dla long: wyjście gdy zamknięcie ≥ SMA (flaga +1), dla short gdy ≤ SMA (flaga −1)
    return ((d.close >= s).astype(int) - (d.close <= s).astype(int)).to_numpy().astype(np.int64)


def backtest(P, rule, ex):
    """rule = (trend, q_tr, pb, q_pb, mode); ex = (kind, tp, sl, cap). Zwraca DataFrame transakcji."""
    rows = []
    for p in PAIRS:
        d = P[p]["d"]
        sig = rule_signal(P, p, *rule)
        sig[:500] = 0
        kind, tp, sl, cap = ex
        ef = exit_flag(P, p, kind, int(rule[2][4:]) if kind == "sma" and rule[2].startswith("dsma") else 20)
        t, r, dd = simulate(sig, d.open.to_numpy(), d.high.to_numpy(), d.low.to_numpy(), d.close.to_numpy(),
                            P[p]["a"].to_numpy(), ef, d.gap_before.to_numpy().astype(np.bool_), tp, sl, cap, P[p]["cost"],
                            d.close.rolling(int(rule[2][4:]) if rule[2].startswith("dsma") else 20).mean().to_numpy())
        if len(t):
            rows.append(pd.DataFrame({"pair": p, "day": d.index[t], "r": r, "days": dd, "dir": sig[t]}))
    return pd.concat(rows, ignore_index=True) if rows else pd.DataFrame(columns=["pair", "day", "r", "days", "dir"])


def score(tr):
    if not len(tr):
        return None
    m = tr.set_index("day").r.groupby(pd.Grouper(freq="ME")).sum()
    full = m.reindex(pd.date_range("2005-01-31", "2026-11-30", freq="ME"), fill_value=0.0)
    out = {}
    for s, (a, b) in enumerate([(None, SPLITS[0]), (SPLITS[0], SPLITS[1]), (SPLITS[1], None)]):
        x = full[(full.index >= a) if a is not None else slice(None)]
        x = x[(x.index < b)] if b is not None else x
        tt = tr[(tr.day >= a) if a is not None else tr.day.notna()]
        tt = tt[tt.day < b] if b is not None else tt
        out[f"n{s}"] = len(tt)
        out[f"m{s}"] = tt.r.mean() if len(tt) else np.nan
        out[f"t{s}"] = x.mean() / (x.std() + 1e-9) * np.sqrt(len(x))
        out[f"R{s}"] = tt.r.sum()
    is_ = tr[tr.day < SPLITS[1]]
    y = is_.groupby(is_.day.dt.year).r.sum()
    out["lata+"] = f"{(y > 0).sum()}/{len(y)}"
    out["lata_frac"] = (y > 0).mean()
    pp = is_.groupby("pair").r.mean()
    out["pary+"] = int((pp > 0).sum())
    out["dni"] = tr.days.mean()
    return out


if __name__ == "__main__":
    P = prep()
    trends = ["sila20", "sila60", "sila120", "sila250", "ret60", "ret120", "ret250"]
    pbs = ["dsma5", "dsma10", "dsma20", "dsma50", "rsi2", "rsi3", "rsi5", "ret3", "ret5"]
    q_trs = [0.6, 0.7, 0.8, 0.9]
    q_pbs = [0.05, 0.10, 0.20, 0.30]
    exits = [("time", 0, 0, H) for H in (2, 5, 10)] + [("sma", 0, 0, 20)] + \
            [("atr", tp, sl, 20) for tp, sl in ((1, 1), (1.5, 1.5), (1, 2), (2, 2))]
    out = []
    grid = list(itertools.product(trends, q_trs, pbs, q_pbs, ["sym"], exits))
    print("konfiguracji:", len(grid), flush=True)
    for i, (trd, qt, pb, qp, mode, ex) in enumerate(grid):
        q_pb = qp if not pb.startswith("rsi") else {0.05: 0.10, 0.10: 0.15, 0.20: 0.25, 0.30: 0.35}[qp]
        tr = backtest(P, (trd, qt, pb, q_pb, mode), ex)
        s = score(tr)
        if s:
            out.append(dict(trend=trd, q_tr=qt, pb=pb, q_pb=q_pb, mode=mode, exit=f"{ex[0]} tp{ex[1]} sl{ex[2]} cap{ex[3]}",
                            **{k: v for k, v in s.items() if not k.endswith("2")}))
        if i % 1000 == 0:
            print(i, flush=True)
    # odłożone (m2, t2) NIE są zapisywane w tym przebiegu — otwieramy je raz, na końcu, dla wybranych z góry
    pd.DataFrame(out).to_csv("/home/claude/work/drill.csv", index=False)
