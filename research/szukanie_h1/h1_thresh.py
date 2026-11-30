import sys, numpy as np
sys.path.insert(0, "/home/claude/work")
from search_h1 import prepare, make_combos, run, week_split, kinds, sieve
TH = [(2.0, 1.5), (2.5, 1.5), (2.5, 2.0), (3.0, 1.5)]
def counts(seed):
    names, per, nwk = prepare(seed)
    combos = make_combos(names)
    acc = run(per, combos, nwk)
    split = week_split(nwk)
    out = []
    K = kinds(acc, combos, names)
    for t0, t1 in TH:
        out.append(sum(int(sieve(s, n, split, t0, t1)[0].sum()) for s, n in K.values()))
    return out
real = counts(None)
print("prawdziwe", real, flush=True)
nulls = [counts(s) for s in range(int(sys.argv[1]))]
arr = np.array(nulls)
for i, th in enumerate(TH):
    print(th, "prawdziwe", real[i], "| zerowe mediana", np.median(arr[:, i]), "p90", np.percentile(arr[:, i], 90), "max", arr[:, i].max(),
          "| odsetek zerowych ≥ prawdziwe", (arr[:, i] >= real[i]).mean())
