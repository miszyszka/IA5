import sys, pandas as pd
from pathlib import Path
sys.path.insert(0, "/home/claude/IA5/runner")
from ia5.ready import build, build_d1
src = Path("/home/claude/ia5data")
pairs = ["EURUSD","USDJPY","GBPUSD","EURGBP","AUDUSD","USDCHF","USDCAD","EURJPY"]
h1 = {p: pd.concat([pd.read_parquet(f) for f in sorted((src/"candles"/p).glob("*.parquet"))]).drop_duplicates("ts").sort_values("ts").reset_index(drop=True) for p in pairs}
d1 = {p: pd.read_parquet(src/"candles_d1"/f"{p}.parquet") for p in pairs}
build(h1, Path("/home/claude/work/h1_ready"), log=lambda *a: None)
build_d1(d1, Path("/home/claude/work/d1_ready"), h1=h1, log=print)
