"""Przeszukanie v2: ocena na MIESIĘCZNYCH wynikach portfela (suma R ze wszystkich par w miesiącu wyjścia... wejścia),
istotność z miesięcy — uwzględnia, że pary ruszają się razem. Reguły jednostronne (long/short) i symetryczne
(long na warunku, short na lustrzanym — bez zarabiania na dryfie dolara). Przebiegi zerowe: wspólne przesunięcie dat."""
import re
import sys
import time
import numpy as np
import pandas as pd
from numba import njit, prange

sys.path.insert(0, "/home/claude/work")
from features import PAIRS, HS, load, strength, buckets_for, forward  # noqa: E402

SPLITS = (pd.Timestamp("2015-01-01"), pd.Timestamp("2022-01-01"))
M0 = 1995 * 12


def mirror_name(n):
    swaps = [("sma200up", "sma200dn"), ("c>sma200", "c<sma200"), ("s50>s200", "s50<s200"), ("ibs<0.2", "ibs>0.8"),
             ("<=10", ">=90"), ("<=25", ">=75"), ("<0.2", ">0.8"), ("down", "up"), ("hi", "lo")]
    for a, b in swaps:
        if a in n:
            return n.replace(a, b)
        if b in n:
            return n.replace(b, a)
    m = re.match(r"rsi(\d+)([<>])(\d+)$", n)
    if m:
        k, op, v = m.groups()
        return f"rsi{k}{'>' if op == '<' else '<'}{100 - int(v)}"
    return n   # kalendarz, nr7, inside, zmienność, ER — bez lustra


@njit(parallel=True, cache=True)
def kernel(combos, M, fwd, cost, month, hs, nmon):
    nc = combos.shape[0]
    nH = hs.shape[0]
    T = M.shape[1]
    out = np.zeros((nc, nH, nmon, 3), np.float32)   # n, suma r, suma kosztu — po miesiącu wejścia
    for ci in prange(nc):
        a = combos[ci, 0]
        b = combos[ci, 1]
        for hi in range(nH):
            hh = hs[hi]
            nxt = -1
            for t in range(T):
                if t < nxt or not M[a, t]:
                    continue
                if b >= 0 and not M[b, t]:
                    continue
                r = fwd[hi, t]
                if np.isnan(r) or month[t] < 0:
                    continue
                nxt = t + hh
                mo = month[t]
                out[ci, hi, mo, 0] += 1
                out[ci, hi, mo, 1] += r
                out[ci, hi, mo, 2] += cost[t]
    return out


def shift_by_date(fwd, idx, grid, K):
    df = pd.DataFrame(fwd.T, index=idx).reindex(grid)
    df = pd.DataFrame(np.roll(df.to_numpy(), K, axis=0), index=grid)
    return df.reindex(idx).to_numpy().T


def prepare(shift_seed=None):
    data = load()
    strg = {k: strength(data, k) for k in (5, 20, 60, 250)}
    grid = pd.DatetimeIndex(sorted(set().union(*[set(data[p].index) for p in PAIRS])))
    rng = np.random.default_rng(shift_seed) if shift_seed is not None else None
    K = int(rng.integers(750, len(grid) - 750)) if rng is not None else 0
    per, names = [], None
    for p in PAIRS:
        d = data[p]
        nm, M, a20 = buckets_for(p, d, strg)
        names = names or nm
        fwd, cost = forward(d, a20, p)
        if rng is not None:
            fwd = shift_by_date(fwd, d.index, grid, K)
        mon = (d.index.year * 12 + d.index.month - 1 - M0).to_numpy().astype(np.int32)
        mon[:250] = -1
        per.append((M, fwd, np.nan_to_num(np.asarray(cost, float), nan=1.0), mon))
    nmon = int(max(m.max() for *_, m in per)) + 1
    return names, per, nmon


def make_combos(names, triples=False):
    fam = [re.split(r"[<>]", n)[0].split("_")[0] for n in names]
    nb = len(names)
    out = [(i, -1) for i in range(nb)] + [(i, j) for i in range(nb) for j in range(i + 1, nb) if fam[i] != fam[j]]
    return np.array(out, np.int32)


def run(per, combos, nmon):
    acc = None
    for M, fwd, cost, mon in per:
        o = kernel(combos, M, fwd, cost, mon, HS, nmon)
        acc = o if acc is None else acc + o
    return acc


def month_split(nmon):
    yrs = (np.arange(nmon) + M0) // 12
    s = np.full(nmon, 2)
    s[yrs < SPLITS[0].year] = 0
    s[(yrs >= SPLITS[0].year) & (yrs < SPLITS[1].year)] = 1
    return s


def stats(series, n, split):
    """series[..., mon] = miesięczny wynik netto; t ze średniej miesięcznej (miesiące bez transakcji = 0)."""
    res = {}
    for s in (0, 1, 2):
        x = series[..., split == s]
        k = x.shape[-1]
        m = x.mean(-1)
        sd = x.std(-1) + 1e-9
        res[s] = dict(mean=m, t=m / sd * np.sqrt(k), n=n[..., split == s].sum(-1),
                      pos_years=None)
    return res


def evaluate(acc, combos, names, nmon):
    """Zwraca słownik rodzajów reguł → (miesięczne wyniki netto [nr, nH, nmon], n [nr, nH, nmon], opis)."""
    n, r, c = acc[..., 0], acc[..., 1], acc[..., 2]
    out = {"long": (r - c, n), "short": (-r - c, n)}
    # symetryczne: long na (A,B) + short na lustrze (A',B')
    key = {(int(a), int(b)): i for i, (a, b) in enumerate(combos)}
    idx = {nm: i for i, nm in enumerate(names)}
    mir = np.full(len(combos), -1)
    for i, (a, b) in enumerate(combos):
        ma = idx.get(mirror_name(names[a]), -1)
        mb = idx.get(mirror_name(names[b]), -1) if b >= 0 else -1
        if ma < 0 or (b >= 0 and mb < 0):
            continue
        if ma == a and (b < 0 or mb == b):
            continue          # warunek bez lustra — symetria nic nie znaczy
        k = (min(ma, mb), max(ma, mb)) if mb >= 0 else (ma, -1)
        mir[i] = key.get(k, -1)
    ok = mir >= 0
    sym = np.zeros_like(r)
    sym[ok] = (r[ok] - c[ok]) + (-r[mir[ok]] - c[mir[ok]])
    nsym = np.zeros_like(n)
    nsym[ok] = n[ok] + n[mir[ok]]
    out["sym_rev"] = (sym, nsym)       # long na warunku (zwykle „nisko”), short na lustrze („wysoko”)
    sym2 = np.zeros_like(r)
    sym2[ok] = (-r[ok] - c[ok]) + (r[mir[ok]] - c[mir[ok]])
    out["sym_mom"] = (sym2, nsym)
    return out, mir


def sieve_month(series, n, split, t_disc=3.0, t_conf=2.0):
    st = stats(series, n, split)
    yrs = (np.arange(series.shape[-1]) + M0) // 12
    ok = ((st[0]["n"] >= 80) & (st[0]["t"] >= t_disc) & (st[1]["n"] >= 40) & (st[1]["t"] >= t_conf))
    return ok, st


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "real"
    seeds = [None] if mode == "real" else list(range(int(sys.argv[2])))
    counts = []
    for sd in seeds:
        t0 = time.time()
        names, per, nmon = prepare(shift_seed=sd)
        combos = make_combos(names)
        acc = run(per, combos, nmon)
        split = month_split(nmon)
        kinds, mir = evaluate(acc, combos, names, nmon)
        tot = 0
        rows = []
        for kind, (ser, nn) in kinds.items():
            ok, st = sieve_month(ser, nn, split)
            tot += int(ok.sum())
            for ci, hi in zip(*np.nonzero(ok)):
                a, b = combos[ci]
                rows.append(dict(kind=kind, rule=names[a] + ("" if b < 0 else " & " + names[b]), ci=int(ci), H=int(HS[hi]),
                                 n0=int(st[0]["n"][ci, hi]), m0=float(st[0]["mean"][ci, hi]), t0=float(st[0]["t"][ci, hi]),
                                 n1=int(st[1]["n"][ci, hi]), m1=float(st[1]["mean"][ci, hi]), t1=float(st[1]["t"][ci, hi])))
        counts.append(tot)
        print(f"{'prawdziwe' if sd is None else 'zerowy ' + str(sd)}: reguł {len(combos) * len(HS) * 4:,}, przez sito {tot} "
              f"({time.time() - t0:.0f} s)", flush=True)
        if sd is None:
            pd.DataFrame(rows).sort_values("t1", ascending=False).to_csv("/home/claude/work/survivors2.csv", index=False)
            np.savez_compressed("/home/claude/work/acc2.npz", acc=acc, combos=combos, names=np.array(names), nmon=nmon)
    if mode != "real":
        print("zerowe: średnio", np.mean(counts), "mediana", np.median(counts), "max", max(counts),
              "rozkład", sorted(counts))
