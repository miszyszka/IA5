"""Zestaw wybrany Z GÓRY (tylko po odkryciu + potwierdzeniu, środek płaskowyżu) — odłożone 2022–2026 otwierane raz."""
import sys, json
import pandas as pd
sys.path.insert(0, "/home/claude/work")
from drill import prep, backtest, score

SET = [  # (trend, q_tr, cofnięcie, q_pb)
    ("ret60", 0.8, "dsma20", 0.30),
    ("sila60", 0.7, "dsma20", 0.10),
    ("sila250", 0.8, "dsma10", 0.20),
    ("ret250", 0.9, "ret3", 0.10),
    ("ret60", 0.8, "rsi3", 0.25),
    ("ret120", 0.7, "dsma10", 0.05),
]
EXITS = [("sma", 0, 0, 20), ("level", -1, 0, 20)]   # powrót do średniej (zamknięcie) | TP = SMA z dnia sygnału (jak silnik)
if __name__ == "__main__":
    P = prep()
    rows = []
    for r in SET:
        for ex in EXITS:
            tr = backtest(P, (*r, "sym"), ex)
            s = score(tr)
            rows.append(dict(rule=f"{r[0]}≥{r[1]} & {r[2]}≤{r[3]}", exit=ex[0], **{k: s[k] for k in s}))
            tr.to_parquet(f"/home/claude/work/tr_{r[0]}_{r[2]}_{ex[0]}.parquet")
    df = pd.DataFrame(rows)
    pd.set_option("display.width", 250)
    print(df[["rule","exit","n0","m0","t0","n1","m1","t1","n2","m2","t2","R2","lata+","pary+","dni"]].round(3).to_string())
    df.to_csv("/home/claude/work/final.csv", index=False)
