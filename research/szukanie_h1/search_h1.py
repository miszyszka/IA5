"""Szerokie przeszukanie H1: warunek A (∧ B) × kierunek (long/short/symetrycznie) × trzymanie 1–24 h, 8 par.
Wejście tylko na świecy otwartej 07–16 czasu polskiego (B11). Ocena na TYGODNIOWYM wyniku portfela (suma R, R = ruch /
ATR24, po spreadzie). Podział: odkrycie do 2025-08-31, potwierdzenie do 2026-03-31, odłożone od 2026-04-01 (raz, na końcu).
Przebiegi zerowe: przyszłe wyniki przesunięte o wspólny losowy odstęp godzin."""
import re
import sys
import time
import numpy as np
import pandas as pd

sys.path.insert(0, "/home/claude/work")
from features import PAIRS, load as load_d1, strength as strength_d1  # noqa: E402
from features_h1 import HS, TZ, load, strength_h1, d1_background, buckets_for, forward  # noqa: E402
from search2 import kernel, mirror_name  # noqa: E402

CUT = (pd.Timestamp("2025-09-01", tz="UTC"), pd.Timestamp("2026-04-01", tz="UTC"))
W0 = pd.Timestamp("2024-10-21", tz="UTC")     # poniedziałek przed początkiem danych


def shift_by_date(fwd, idx, grid, K):
    df = pd.DataFrame(fwd.T, index=idx).reindex(grid)
    df = pd.DataFrame(np.roll(df.to_numpy(), K, axis=0), index=grid)
    return df.reindex(idx).to_numpy().T


_CACHE = {}


def prepare(shift_seed=None):
    if "base" not in _CACHE:
        data = load()
        d1 = load_d1()
        strg_d1 = {k: strength_d1(d1, k) for k in (60, 250)}
        strg = {k: strength_h1(data, k) for k in (6, 24, 120)}
        base = []
        names = None
        for p in PAIRS:
            d = data[p]
            bg = d1_background(d1, strg_d1, p, d.index)
            nm, M, a24 = buckets_for(p, d, strg, bg)
            names = names or nm
            fwd, cost = forward(d, a24, p)
            nxt = (d.index + pd.Timedelta(hours=1)).tz_convert(TZ)
            wk = ((d.index - W0).days // 7).to_numpy().astype(np.int32)
            wk[(nxt.hour < 7) | (nxt.hour > 16)] = -1
            wk[:500] = -1                                       # rozgrzewka cech
            base.append((M, fwd, np.nan_to_num(np.asarray(cost, float), nan=1.0), wk, d.index))
        grid = pd.DatetimeIndex(sorted(set().union(*[set(b[4]) for b in base])))
        _CACHE["base"] = (names, base, grid)
    names, base, grid = _CACHE["base"]
    rng = np.random.default_rng(shift_seed) if shift_seed is not None else None
    K = int(rng.integers(1500, len(grid) - 1500)) if rng is not None else 0
    per = []
    for M, fwd, cost, wk, idx in base:
        f = shift_by_date(fwd, idx, grid, K) if rng is not None else fwd
        per.append((M, f, cost, wk))
    nwk = int(max(b[3].max() for b in base)) + 1
    return names, per, nwk


def make_combos(names):
    fam = [re.split(r"[<>]", n)[0].split("_")[0] for n in names]
    nb = len(names)
    out = [(i, -1) for i in range(nb)] + [(i, j) for i in range(nb) for j in range(i + 1, nb) if fam[i] != fam[j]]
    return np.array(out, np.int32)


def run(per, combos, nwk):
    acc = None
    for M, fwd, cost, wk in per:
        o = kernel(combos, M, fwd, cost, wk, HS, nwk)
        acc = o if acc is None else acc + o
    return acc


def week_split(nwk):
    starts = W0 + pd.to_timedelta(np.arange(nwk) * 7, unit="D")
    s = np.full(nwk, 2)
    s[starts < CUT[0]] = 0
    s[(starts >= CUT[0]) & (starts < CUT[1])] = 1
    return s


def kinds(acc, combos, names):
    n, r, c = acc[..., 0], acc[..., 1], acc[..., 2]
    out = {"long": (r - c, n), "short": (-r - c, n)}
    key = {(int(a), int(b)): i for i, (a, b) in enumerate(combos)}
    idx = {nm: i for i, nm in enumerate(names)}
    mir = np.full(len(combos), -1)
    for i, (a, b) in enumerate(combos):
        ma = idx.get(mirror_name(names[a]), -1)
        mb = idx.get(mirror_name(names[b]), -1) if b >= 0 else -1
        if ma < 0 or (b >= 0 and mb < 0) or (ma == a and (b < 0 or mb == b)):
            continue
        mir[i] = key.get((min(ma, mb), max(ma, mb)) if mb >= 0 else (ma, -1), -1)
    ok = mir >= 0
    sym = np.zeros_like(r); nsym = np.zeros_like(n)
    sym[ok] = (r[ok] - c[ok]) + (-r[mir[ok]] - c[mir[ok]])
    nsym[ok] = n[ok] + n[mir[ok]]
    out["sym"] = (sym, nsym)
    return out


def sieve(ser, n, split, t0=3.0, t1=2.0):
    res = {}
    for s in (0, 1):
        x = ser[..., split == s]
        res[s] = (x.mean(-1) / (x.std(-1) + 1e-9) * np.sqrt(x.shape[-1]), n[..., split == s].sum(-1), x.mean(-1))
    ok = (res[0][1] >= 100) & (res[0][0] >= t0) & (res[1][1] >= 60) & (res[1][0] >= t1)
    return ok, res


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "real"
    seeds = [None] if mode == "real" else list(range(int(sys.argv[2])))
    counts = []
    for sd in seeds:
        t0 = time.time()
        names, per, nwk = prepare(sd)
        combos = make_combos(names)
        acc = run(per, combos, nwk)
        split = week_split(nwk)
        tot, rows = 0, []
        for kind, (ser, nn) in kinds(acc, combos, names).items():
            ok, res = sieve(ser, nn, split)
            tot += int(ok.sum())
            if sd is None:
                for ci, hi in zip(*np.nonzero(ok)):
                    a, b = combos[ci]
                    rows.append(dict(kind=kind, rule=names[a] + ("" if b < 0 else " & " + names[b]), H=int(HS[hi]),
                                     n0=int(res[0][1][ci, hi]), w0=float(res[0][2][ci, hi]), t0=float(res[0][0][ci, hi]),
                                     n1=int(res[1][1][ci, hi]), w1=float(res[1][2][ci, hi]), t1=float(res[1][0][ci, hi])))
        counts.append(tot)
        print(f"{'prawdziwe' if sd is None else 'zerowy ' + str(sd)}: kubełków {len(names)}, reguł "
              f"{len(combos) * len(HS) * 3:,}, przez sito {tot} ({time.time() - t0:.0f} s)", flush=True)
        if sd is None:
            pd.DataFrame(rows).to_csv("/home/claude/work/h1_survivors.csv", index=False)
            np.savez_compressed("/home/claude/work/h1_acc.npz", acc=acc, combos=combos, names=np.array(names))
    if mode != "real":
        print("zerowe:", sorted(counts), "średnio", np.mean(counts))
