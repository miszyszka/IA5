"""REV (D-063) — portfel na żywo: przeliczenie we wtorek 08:00 (R2), wycena każdego zamkniętego dnia, dziennik (R7).

Stan (`rev/state.json` na gałęzi data) jest tylko dopisywany: rozliczonych wierszy dziennika i wyceny nigdy się nie
przelicza. Zdarzenia (dni wyceny i wtorki) idą po kolei, więc po przerwie nadrabianie daje ten sam wynik co krok po kroku.
Metoda = zwycięzca badania zamrożony w `research.frozen`; portfel startuje od razu po badaniu — pierwszy podział po
ostatnim zamkniętym dniu (D-064), potem co wtorek. Zmiana metody (id albo hash kodu) = nowy start, stary portfel
trafia do `archive` (R6). Ten sam krok przeliczenia co w badaniu (`rev_method.trade`).
"""
from __future__ import annotations

import copy
from datetime import date, timedelta

import numpy as np
import pandas as pd

from . import rev_method as rm
from .daily import is_expected_day
from .rev_config import BASE, CAP, DEADLINE_HOUR, DECISION_HOUR, DECISION_TZ, START_PLN
from .rev_data import daily_panel, decision_times, next_decision, weekly_panel
from .rev_research import clean_json

GRACE_S = (DEADLINE_HOUR - DECISION_HOUR) * 3600   # wtorek 08:00 → najpóźniej 20:00 bez spóźnionych świec
DAY_GRACE_S = 12 * 3600                              # dzień wyceny: czekamy na komplet świec najwyżej 12 h
TINY = 1e-9


def method_of(research: dict) -> dict:
    fr = research["frozen"]
    return {"id": fr["id"], "label": fr.get("label") or rm.VARIANT_BY_ID[fr["id"]].label, "code_hash": fr["code_hash"],
            "frozen_at": int(fr["at"]), "rev_version": fr.get("rev_version")}


def _warsaw_date(ts: int) -> date:
    return pd.Timestamp(int(ts), unit="s", tz="UTC").tz_convert(DECISION_TZ).date()


def expected_price_day(decision_ts: int) -> str:
    """Dzień świecy, na którą czekamy przy decyzji: ostatni dzień roboczy przed dniem decyzji (zwykle poniedziałek)."""
    d = _warsaw_date(decision_ts) - timedelta(days=1)
    while not is_expected_day(d):
        d -= timedelta(days=1)
    return d.isoformat()


def new_state(research: dict, archive: list | None = None) -> dict:
    m = method_of(research)
    universe = list(research["universe"])
    start = int(m["frozen_at"])   # D-064: pierwszy podział od razu po badaniu (ostatni zamknięty dzień), potem co wtorek 08:00
    units = {b: (START_PLN if b == BASE else 0.0) for b in universe}
    return {"rev_version": research.get("rev_version"), "method": m, "universe": universe,
            "blocs": research.get("blocs", {}), "start_ts": int(start), "capital0": START_PLN,
            "units": dict(units), "equal_units": dict(units), "ledger": [], "rebalances": [], "valuation": [],
            "scale_known": [], "scale_applied": [], "last_px": {BASE: 1.0}, "cost": {}, "last_day": None, "last_decision": None,
            "next_rebalance": int(start), "today": {}, "archive": list(archive or []), "computedAt": None}


def summary(st: dict) -> dict:
    v = st.get("valuation") or []
    return {"method": st.get("method"), "start_ts": st.get("start_ts"), "end_ts": v[-1][0] if v else None,
            "final": v[-1][1] if v else st.get("capital0"), "equal_final": v[-1][2] if v else st.get("capital0")}


def _apply_scale_events(st: dict, infos: dict | None, now: int) -> None:
    """Przeskalowanie historii waluty w warstwie czyszczenia (×10^k) zmienia skalę cen — jednostki trzymane w starej skali
    dzielimy przez czynnik (wartość w złotych bez zmian). Zdarzenia znane w chwili zakupu już są w cenach zakupu."""
    known = {(c, int(t)) for c, t in st["scale_known"]}
    for c, info in sorted((infos or {}).items()):
        for ts, f in info.get("rescaled", []) or []:
            key = (c, int(ts))
            if key in known:
                continue
            if c in st["units"] and (st["units"][c] or st["equal_units"].get(c)):
                st["units"][c] = st["units"][c] / float(f)
                st["equal_units"][c] = st["equal_units"].get(c, 0.0) / float(f)
                st["scale_applied"].append([int(now), c, float(f), int(ts)])
            if c in st.setdefault("last_px", {}):
                st["last_px"][c] = st["last_px"][c] * float(f)
            st["scale_known"].append([c, int(ts)])
            known.add(key)


def _decision(st: dict, research: dict, ready: dict, D: int, exp_day: str) -> None:
    """Wtorkowe przeliczenie zamrożoną metodą na cenach z zamknięcia ostatniego dnia przed D."""
    universe = st["universe"]
    have = [ready[c] for c in universe if c != BASE and ready.get(c) is not None and len(ready[c])]
    first = int(min(int(f["close_ts"].iloc[0]) for f in have))
    times = decision_times(first, D)
    if not len(times) or int(times[-1]) != int(D):   # D-064: pierwszy podział poza wtorkiem — tygodniowa siatka kończąca się w D
        n = (int(D) - first) // (7 * 86400) + 1
        times = (int(D) - 7 * 86400 * np.arange(n)[::-1]).astype("int64")
    prices, pts = weekly_panel(ready, universe, times)
    elig = rm.eligible(prices)
    x = rm.relative(prices)
    mid = st["method"]["id"]
    if mid == "SW":   # przełącznik: wszystkie warianty statyczne od nowa z cen (bez portfeli „w cieniu”)
        start = int(np.searchsorted(times, int(research["periods"]["start_ts"])))
        eqt = rm.equal_targets(elig)
        plans, base, rets = {}, {}, {}
        for v in rm.STATIC:
            plans[v.id] = rm.variant_plan(prices, elig, v, base)
            rets[v.id] = rm.simulate_plan(prices, plans[v.id], start=start).ret.reindex(prices.index)
        plan, chosen = rm.switcher_plan(pd.DataFrame(rets), plans, eqt, start)
        pick = str(chosen.iloc[-1])
        sc = rm.score(x, rm.VARIANT_BY_ID[pick].score, elig).where(elig).iloc[-1] if pick != "equal" else None
    else:
        v = rm.VARIANT_BY_ID[mid]
        plan = rm.variant_plan(prices, elig, v)
        sc = rm.score(x, v.score, elig).where(elig).iloc[-1]
        pick = mid
    target = plan.targets.iloc[-1].to_numpy(float)
    order = plan.orders[-1]
    capv = plan.caps[-1] if plan.caps is not None else np.full(len(universe), CAP)
    no_loss = bool(np.broadcast_to(np.asarray(plan.no_loss, bool), (len(times),))[-1])
    pln_on = bool(plan.on[-1]) if plan.on is not None else False
    value_s = rm.score(x, "V5", elig).where(elig).iloc[-1]
    trend_s = rm.score(x, "M3", elig).where(elig).iloc[-1]
    raw = prices.iloc[-1].to_numpy(float)
    last = prices.ffill().iloc[-1].to_numpy(float)
    known = st.setdefault("last_px", {})
    last = np.array([x if np.isfinite(x) else known.get(b, np.nan) for b, x in zip(universe, last)], float)
    units = np.array([st["units"][b] for b in universe], float)
    cost = np.array([np.nan if st.setdefault("cost", {}).get(b) is None else float(st["cost"][b]) for b in universe], float)
    hold = rm.loss_hold(units, cost, last, target, capv) if no_loss else None   # D-065 „nie sprzedawaj na stracie”
    nu, V, frozen, chg = rm.trade(units, raw, last, target, order, cap=capv, hold=hold)
    pxv0 = np.where(np.isfinite(last), last, 0.0)
    cost = rm.update_cost(cost, units, nu, pxv0)
    cost[universe.index(BASE)] = np.nan
    st["cost"] = {b: (float(c) if np.isfinite(c) else None) for b, c in zip(universe, cost)}
    eu = np.array([st["equal_units"][b] for b in universe], float)
    enu, EV, _, _ = rm.trade(eu, raw, last, rm.equal_targets(elig).iloc[-1].to_numpy(float), order, band=0.0)
    days = {b: (pd.Timestamp(int(t), unit="s", tz="UTC").tz_convert("Europe/London").strftime("%Y-%m-%d")
                if np.isfinite(t) else None) for b, t in zip(universe, pts.iloc[-1].to_numpy(float))}
    rows = []
    for j, b in enumerate(universe):
        if abs(nu[j] - units[j]) > TINY * max(abs(units[j]), 1.0) and (chg[j] or b == BASE):
            px = 1.0 if b == BASE else float(raw[j])
            rows.append({"ts": int(D), "basket": b, "units_before": float(units[j]), "units_after": float(nu[j]),
                         "price": px, "price_day": days[b] if b != BASE else exp_day,
                         "value_pln": float((nu[j] - units[j]) * px)})
    late = [b for b in universe if b != BASE and days.get(b) and np.isfinite(raw[universe.index(b)]) and days[b] != exp_day]
    st["ledger"].extend(rows)
    pxv = np.where(np.isfinite(last), last, 0.0)
    st["rebalances"].append({
        "ts": int(D), "value": float(V), "equal_value": float(EV), "changes": len([r for r in rows if r["basket"] != BASE]),
        "turnover_pln": float(sum(abs(r["value_pln"]) for r in rows) / 2), "variant": pick,
        "targets": {b: float(w) for b, w in zip(universe, target)},
        "weights": {b: float(w) for b, w in zip(universe, nu * pxv / V if V > 0 else nu * 0)},
        "scores": {b: (float(s) if sc is not None and np.isfinite(s) else None)
                   for b, s in zip(universe, (sc.to_numpy(float) if sc is not None else [np.nan] * len(universe)))},
        "value_score": {b: (float(s) if np.isfinite(s) else None) for b, s in zip(universe, value_s.to_numpy(float))},
        "trend_score": {b: (float(s) if np.isfinite(s) else None) for b, s in zip(universe, trend_s.to_numpy(float))},
        "late": late, "frozen": [b for b, f, h in zip(universe, frozen, hold if hold is not None else [False] * len(universe))
                                 if f and not h],
        "held": [b for b, h in zip(universe, hold if hold is not None else []) if h],
        "pln_cap": float(capv[universe.index(BASE)]), "pln_valve": pln_on, "price_day": exp_day})
    st["units"] = {b: float(u) for b, u in zip(universe, nu)}
    st["equal_units"] = {b: float(u) for b, u in zip(universe, enu)}
    known.update({b: float(x) for b, x in zip(universe, last) if np.isfinite(x)})
    st["last_decision"] = int(D)


FX_HIST_DAYS = 800   # D-078: historia kursów złotówkowych dla wykresów „Mojego konta” (strona nie czyta świec z gałęzi data)


def fx_history(ready: dict[str, pd.DataFrame], universe: list[str], now: int) -> dict:
    """Dzienne kursy walut do PLN (zamknięcia dni roboczych, ta sama warstwa czyszczenia co wycena systemu) z ostatnich
    ~800 dni: { days: [close_ts…], px: { WALUTA: [kurs…] } } — PLN pomijamy (zawsze 1). Brak notowania = ostatni znany kurs."""
    daily = daily_panel(ready, universe, from_ts=now - FX_HIST_DAYS * 86400, to_ts=now).ffill()
    if not len(daily):
        return {"days": [], "px": {}}
    cols = [b for b in universe if b != BASE and b in daily.columns]
    return {"days": [int(d) for d in daily.index.to_numpy("int64")],
            "px": {b: [None if not np.isfinite(x) else round(float(x), 7) for x in daily[b].to_numpy(float)] for b in cols}}


def live_step(prev: dict | None, research: dict, ready: dict[str, pd.DataFrame], now: int,
              infos: dict | None = None) -> dict:
    """Portfel do chwili `now`: przeskalowania, potem po kolei dni wyceny i wtorkowe przeliczenia, aż do pierwszego
    zdarzenia, na które jeszcze czekamy (komplet świec albo termin: dzień + 12 h, wtorek do 20:00)."""
    m = method_of(research)
    archive = list((prev or {}).get("archive", []))
    if prev and (prev["method"]["id"], prev["method"]["code_hash"]) != (m["id"], m["code_hash"]):
        archive.append(summary(prev))
        prev = None
    if prev is None:
        st = new_state(research, archive)
        st["scale_known"] = [[c, int(t)] for c, i in sorted((infos or {}).items()) for t, _ in (i.get("rescaled") or [])]
    else:
        st = copy.deepcopy(prev)
        st["archive"] = archive
        _apply_scale_events(st, infos, now)
    universe = st["universe"]
    start = st["start_ts"]
    frames = {c: ready[c] for c in universe if c != BASE and ready.get(c) is not None and len(ready[c])}
    if frames and now >= start:
        daily = daily_panel(ready, universe, from_ts=start - 40 * 86400).ffill()
        seen = {c: int((infos or {}).get(c, {}).get("last_cts") or f["close_ts"].iloc[-1]) for c, f in frames.items()}
        after = st["last_day"] if st["last_day"] is not None else start
        days = [int(d) for d in daily.index.to_numpy("int64") if after < d <= now]
        last_dec = st["last_decision"]
        tuesdays = [int(D) for D in decision_times(start, now)]
        first = [] if tuesdays[:1] == [start] else [start]          # start poza wtorkiem 08:00 = osobny pierwszy podział
        decs = [D for D in first + tuesdays if last_dec is None or D > last_dec]
        events = sorted([(d, 0) for d in days] + [(D, 1) for D in decs])
        for t, kind in events:
            if kind == 0:
                if not (all(x >= t for x in seen.values()) or now >= t + DAY_GRACE_S):
                    break
                row = daily.loc[t].reindex(universe).to_numpy(float)
                known = st.setdefault("last_px", {})
                row = np.array([x if np.isfinite(x) else known.get(b, np.nan) for b, x in zip(universe, row)], float)
                known.update({b: float(x) for b, x in zip(universe, row) if np.isfinite(x)})
                px = np.where(np.isfinite(row), row, 0.0)
                val = sum(st["units"][b] * p for b, p in zip(universe, px))
                eqv = sum(st["equal_units"][b] * p for b, p in zip(universe, px))
                st["valuation"].append([int(t), float(val), float(eqv)])
                st["last_day"] = int(t)
            else:
                exp_day = expected_price_day(t)
                exp_cts = _close_of_day(exp_day)
                on_time = all(x >= exp_cts for x in seen.values())   # świeca dnia jest (także z tym samym kursem)
                if not (on_time or now >= t + GRACE_S):
                    break
                _decision(st, research, ready, t, exp_day)
        if st["rebalances"] and (not st["valuation"] or st["valuation"][-1][0] < st["rebalances"][-1]["ts"]):
            rb = st["rebalances"][-1]             # po przeliczeniu, przed pierwszą wyceną — udziały z przeliczenia
            st["today"] = {"ts": rb["ts"], "values": {b: w * rb["value"] for b, w in rb["weights"].items()},
                           "weights": rb["weights"], "total": rb["value"], "equal_total": rb["equal_value"],
                           "targets": rb["targets"], "scores": rb["scores"], "value_score": rb["value_score"],
                           "trend_score": rb["trend_score"]}
        elif st["valuation"]:
            t, _, _ = st["valuation"][-1]
            row = daily.loc[:t].iloc[-1].reindex(universe).to_numpy(float)
            row = np.array([x if np.isfinite(x) else st["last_px"].get(b, np.nan) for b, x in zip(universe, row)], float)
            px = np.where(np.isfinite(row), row, 0.0)
            vals = {b: float(st["units"][b] * p) for b, p in zip(universe, px)}
            tot = sum(vals.values())
            last_rb = st["rebalances"][-1] if st["rebalances"] else {}
            st["today"] = {"ts": int(t), "values": vals, "weights": {b: (v / tot if tot > 0 else 0.0) for b, v in vals.items()},
                           "total": float(tot), "equal_total": float(st["valuation"][-1][2]),
                           "targets": last_rb.get("targets", {}), "scores": last_rb.get("scores", {}),
                           "value_score": last_rb.get("value_score", {}), "trend_score": last_rb.get("trend_score", {})}
    if frames:
        st["fx_hist"] = fx_history(ready, universe, now)   # D-078
    nd = st["last_decision"]
    st["next_rebalance"] = int(next_decision(nd + 3600) if nd is not None else start)
    st["computedAt"] = int(now)
    return clean_json(st)


def _close_of_day(day: str) -> int:
    """Czas zamknięcia świecy D1 danego dnia (północ następnego dnia w Londynie)."""
    from .daily import D1_TZ, close_ts

    open_ts = int(pd.Timestamp(day).tz_localize(D1_TZ).tz_convert("UTC").timestamp())
    return int(close_ts(np.array([open_ts], dtype="int64"), D1_TZ)[0])
