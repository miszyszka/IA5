"""Testy H1 ustalone z góry (bez przeszukiwania): A — reguła D1 „cofnięcie w trendzie waluty” z wejściem o godzinie E
na świecach H1; B — ten sam mechanizm w skali godzin; C — zakres azjatycki na otwarciu Londynu.
Ocena: transakcje na H1 (SL przed TP w tej samej świecy, B5), spread, anulowanie przy przerwie / świecy uzupełnionej,
tygodniowy wynik portfela, t z tygodni, cała historia H1 (~2 lata). Liczba testów podana w wyniku."""
import sys
import numpy as np
import pandas as pd

sys.path.insert(0, "/home/claude/work")
from features import PAIRS, SPREAD, pip, atr  # noqa: E402
from features_h1 import load as load_h1, d1_background, prank  # noqa: E402
from features import load as load_d1, strength as strength_d1  # noqa: E402
from drill import prep as prep_d1, rule_signal, simulate  # noqa: E402
from final import SET  # noqa: E402

TZ = "Europe/Warsaw"


def weekly_t(tr):
    if not len(tr):
        return np.nan, 0, np.nan
    w = tr.set_index("day").r.groupby(pd.Grouper(freq="W-MON")).sum()
    full = w.reindex(pd.date_range(w.index.min(), w.index.max(), freq="W-MON"), fill_value=0)
    return full.mean() / (full.std() + 1e-9) * np.sqrt(len(full)), len(tr), tr.r.mean()


def sim_pair(h, sig, tplev, cap, cost_R, a):
    bad = ((h.gap_before.to_numpy() > 0) | h.filled.to_numpy().astype(bool))
    t, r, dd = simulate(sig.astype(np.int64), h.open.to_numpy(), h.high.to_numpy(), h.low.to_numpy(), h.close.to_numpy(),
                        a, np.zeros(len(h), np.int64), bad, -1.0 if tplev is not None else 0.0, 0.0, cap, cost_R,
                        tplev if tplev is not None else np.full(len(h), np.nan))
    return t, r, dd


def test_A(H1, P1):
    rows = []
    for (trd, qt, pb, qp) in SET:
        for E in (8, 12, 16):
            out = []
            for p in PAIRS:
                h = H1[p]
                d = P1[p]["d"]
                s = pd.Series(rule_signal(P1, p, trd, qt, pb, qp, "sym"), index=d.index)
                n = int(pb[4:]) if pb.startswith("dsma") else 20
                lev = d.close.rolling(n).mean()
                ct = pd.to_datetime(d.close_ts, unit="s", utc=True)
                # pierwsza świeca H1 otwarta o E czasu polskiego po zamknięciu dnia sygnału → sygnał na świecy przed nią
                loc = h.index.tz_convert(TZ)
                cand = np.nonzero(loc.hour == E)[0]
                cand_ts = h.index[cand]
                pos = np.searchsorted(cand_ts.values, ct.values)
                sig = np.zeros(len(h), np.int64)
                tpl = np.full(len(h), np.nan)
                for k in np.nonzero(s.to_numpy() != 0)[0]:
                    j = pos[k]
                    if j >= len(cand):
                        continue
                    e = cand[j]
                    if (h.index[e] - ct.iloc[k]) > pd.Timedelta(days=4) or e == 0:
                        continue
                    sig[e - 1] = s.iloc[k]
                    tpl[e - 1] = lev.iloc[k]
                a = atr(h, 24).to_numpy()
                cost = np.nan_to_num(SPREAD[p] * pip(p) / a, nan=1.0)
                t, r, dd = sim_pair(h, sig, tpl, 480, cost, a)
                # R w jednostkach ATR24 H1 — przeliczamy na ATR20 D1 dla porównania z badaniem D1
                if len(t):
                    a1s = pd.Series(P1[p]["a"].to_numpy(), index=ct).sort_index()
                    a1s = a1s[~a1s.index.duplicated()]
                    a1 = a1s.reindex(h.index, method="ffill").to_numpy()
                    out.append(pd.DataFrame({"pair": p, "day": h.index[t], "r": r * a[t] / a1[t], "dni": dd / 24}))
            tr = pd.concat(out) if out else pd.DataFrame(columns=["day", "r"])
            tt, n, m = weekly_t(tr)
            rows.append(dict(test="A", regula=f"{trd}≥{qt} & {pb}≤{qp}", wejscie=f"{E}:00", n=n, sr_R=m, t=tt))
        # odniesienie: ten sam okres, wejście o północy w Londynie (jak strategia D1)
    return rows


def test_B(H1, D1, strg):
    rows = []
    for trend in ("dsila60", "dret60"):
        for pbn in (24, 48):
            for q in (0.10, 0.20):
                out = []
                for p in PAIRS:
                    h = H1[p]
                    bg = d1_background(D1, strg, p, h.index)
                    a = atr(h, 24)
                    dist = prank((h.close - h.close.rolling(pbn).mean()) / a, 500)
                    nxt = (h.index + pd.Timedelta(hours=1)).tz_convert(TZ).hour
                    win = (nxt >= 7) & (nxt <= 16)
                    lo = (bg[trend] >= 0.7) & (dist <= q) & win
                    hi = (bg[trend] <= 0.3) & (dist >= 1 - q) & win
                    sig = (lo.astype(int) - hi.astype(int)).to_numpy()
                    tpl = h.close.rolling(pbn).mean().to_numpy()
                    cost = np.nan_to_num(SPREAD[p] * pip(p) / a.to_numpy(), nan=1.0)
                    t, r, dd = sim_pair(h, sig, tpl, 48, cost, a.to_numpy())
                    if len(t):
                        out.append(pd.DataFrame({"pair": p, "day": h.index[t], "r": r}))
                tr = pd.concat(out)
                tt, n, m = weekly_t(tr)
                rows.append(dict(test="B", regula=f"{trend}≥0.7 & dsma{pbn}(H1)≤{q}", wejscie="7–16", n=n, sr_R=m, t=tt))
    return rows


def test_C(H1):
    rows = []
    for mode in ("wybicie", "odwrocenie"):
        out = []
        for p in PAIRS:
            h = H1[p]
            loc = h.index.tz_convert("Europe/London")
            day = pd.Series(loc.normalize(), index=h.index)
            asia = (loc.hour < 7)
            ah = h.high.where(asia).groupby(day).transform("max")
            al = h.low.where(asia).groupby(day).transform("min")
            nxt = (h.index + pd.Timedelta(hours=1)).tz_convert(TZ).hour
            first = (loc.hour >= 7) & (loc.hour <= 9) & (nxt <= 16)   # tylko po zamknięciu Azji (transform liczy z godzin 0–6)
            up, dn = first & (h.close > ah), first & (h.close < al)
            d = 1 if mode == "wybicie" else -1
            sig = (d * (up.astype(int) - dn.astype(int))).to_numpy()
            a = atr(h, 24).to_numpy()
            cost = np.nan_to_num(SPREAD[p] * pip(p) / a, nan=1.0)
            t, r, dd = simulate(sig.astype(np.int64), h.open.to_numpy(), h.high.to_numpy(), h.low.to_numpy(),
                                h.close.to_numpy(), a, np.zeros(len(h), np.int64),
                                ((h.gap_before.to_numpy() > 0) | h.filled.to_numpy().astype(bool)), 1.0, 1.0, 12, cost,
                                np.full(len(h), np.nan))
            if len(t):
                out.append(pd.DataFrame({"pair": p, "day": h.index[t], "r": r}))
        tr = pd.concat(out)
        tt, n, m = weekly_t(tr)
        rows.append(dict(test="C", regula=f"zakres Azji — {mode}, TP=SL=1 ATR24, max 12 h", wejscie="8–10", n=n, sr_R=m, t=tt))
    return rows


if __name__ == "__main__":
    H1 = load_h1()
    P1 = prep_d1()
    D1 = load_d1()
    strg = {k: strength_d1(D1, k) for k in (60, 250)}
    rows = test_A(H1, P1) + test_B(H1, D1, strg) + test_C(H1)
    df = pd.DataFrame(rows)
    pd.set_option("display.width", 200)
    print(f"testów: {len(df)} (Bonferroni 5%: |t| ≥ {abs(__import__('scipy').stats.norm.ppf(0.025 / len(df))):.2f})")
    print(df.round(3).to_string())
    df.to_csv("/home/claude/work/h1_prereg.csv", index=False)
