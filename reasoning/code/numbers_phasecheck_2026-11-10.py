#!/usr/bin/env python3
"""Phase-split of the rolling-origin backtest, round 2026-11-10.

The headline backtest pools 19 origins that span three very different regimes, and
this round's main judgment call -- how much weight the trailing 7-day window carries
in the case LEVEL -- is exactly the kind of choice whose pooled score can be driven
by the wrong regime.  This script splits the same origins, the same scoring rule and
the same procedure by phase:

  growth   origins 2026-06-30 .. 2026-08-11   (weekly totals rising to the mid-Aug peak)
  decline  origins 2026-08-18 .. 2026-09-22   (the fall to the 2026-09-26 trough of 395)
  plateau  origins 2026-09-29 .. 2026-11-03   (the regime the live anchor sits in)
             of which: trough rebound  origins 2026-09-29, 2026-10-06
                       late plateau    origins 2026-10-13 .. 2026-11-03

A  the shipped block and baseline B1, by phase, both metrics
B  every candidate LEVEL_WINDOW_WEIGHTS set, by phase, cases

Writes reasoning/code/numbers_phasecheck_2026-11-10.json.
"""
from __future__ import annotations
import datetime, importlib.util, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location(
    "nm", os.path.join(HERE, "numbers_model_2026-11-10.py"))
nm = importlib.util.module_from_spec(_s); _s.loader.exec_module(nm)

FD = datetime.date(2026, 11, 10)
FULL = nm.load_rows(FD)
LAST = FULL[-1][0]
REP = {"cases": {r[0]: r[1] for r in FULL if r[1] is not None},
       "deaths": {r[0]: r[2] for r in FULL if r[2] is not None}}
ORIGINS = []
d = datetime.date(2026, 6, 30)
while d <= datetime.date(2026, 11, 3):
    ORIGINS.append(d); d += datetime.timedelta(days=7)

PHASES = {
    "growth 06-30..08-11": ("2026-06-30", "2026-08-11"),
    "decline 08-18..09-22": ("2026-08-18", "2026-09-22"),
    "plateau 09-29..11-03": ("2026-09-29", "2026-11-03"),
    "  of which trough rebound 09-29,10-06": ("2026-09-29", "2026-10-06"),
    "  of which late plateau 10-13..11-03": ("2026-10-13", "2026-11-03"),
}
OUT = {"phases": {k: list(v) for k, v in PHASES.items()}}


def score(P):
    """Per-origin log errors of the `new` medians, both metrics."""
    rec = {"cases": [], "deaths": []}
    for o in ORIGINS:
        rows = nm.load_rows(o - datetime.timedelta(days=3))
        if len(rows) < 40:
            continue
        a, ac, ad, hz = nm.frame(rows, o)
        est = nm.estimate(rows, a, P)
        sim = nm.simulate(est, a, hz, P, n_paths=30_000,
                          seed=int(o.strftime("%Y%m%d")))
        ends = [a] + list(hz)
        for m, key in (("cases", "new_c"), ("deaths", "new_d")):
            rep = REP[m]
            for h in range(4):
                s, e = ends[h], ends[h + 1]
                if s in rep and e in rep and e <= LAST:
                    ob = rep[e] - rep[s]
                    if ob > 0:
                        med = float(np.median(sim[key][:, h]))
                        rec[m].append((str(o), h + 1, ob, med, math.log(ob / med)))
    return rec


def score_b1():
    rec = {"cases": [], "deaths": []}
    for o in ORIGINS:
        rows = nm.load_rows(o - datetime.timedelta(days=3))
        if len(rows) < 40:
            continue
        a, ac, ad, hz = nm.frame(rows, o)
        bl = nm.baselines(rows, a, hz)
        ends = [a] + list(hz)
        for m in ("cases", "deaths"):
            rep = REP[m]
            for h in range(4):
                s, e = ends[h], ends[h + 1]
                if s in rep and e in rep and e <= LAST:
                    ob = rep[e] - rep[s]
                    if ob > 0:
                        rec[m].append((str(o), h + 1, ob, bl["B1"][m][h],
                                       math.log(ob / max(bl["B1"][m][h], 1e-9))))
    return rec


def by_phase(rec, m):
    out = {}
    for g, (lo, hi) in PHASES.items():
        sel = [x[4] for x in rec[m] if lo <= x[0] <= hi]
        if sel:
            out[g] = dict(n=len(sel), bias=round(float(np.mean(sel)), 4),
                          mae=round(float(np.mean(np.abs(sel))), 4))
    return out


# ------------------------------------------------------------------------- A
print("A  shipped block and B1, by phase")
sh = score(nm.PARAMS)
b1 = score_b1()
OUT["A_shipped"] = {m: by_phase(sh, m) for m in ("cases", "deaths")}
OUT["A_B1"] = {m: by_phase(b1, m) for m in ("cases", "deaths")}
for tag, rec in (("SHIPPED", sh), ("B1", b1)):
    for m in ("cases", "deaths"):
        print(f"  {tag:8s} {m:7s} " + "  ".join(
            f"{g.strip()[:18]}: n{v['n']} b{v['bias']:+.3f} M{v['mae']:.3f}"
            for g, v in by_phase(rec, m).items()))

# ------------------------------------------------------------------------- B
print("\nB  LEVEL_WINDOW_WEIGHTS by phase, cases")
SETS = {"7only": {7: 1.0},
        "7:.65,14:.25,21:.10": {7: .65, 14: .25, 21: .10},
        "SHIPPED 7:.50,14:.30,21:.20": {7: .5, 14: .3, 21: .2},
        "prev 7:.35,14:.30,21:.20,28:.15": {7: .35, 14: .30, 21: .20, 28: .15},
        "14only": {14: 1.0}}
OUT["B_level_sets_by_phase"] = {}
for lab, wts in SETS.items():
    P = dict(nm.PARAMS); P["LEVEL_WINDOW_WEIGHTS"] = wts
    rec = sh if lab.startswith("SHIPPED") else score(P)
    bp = by_phase(rec, "cases")
    OUT["B_level_sets_by_phase"][lab] = bp
    allsel = [x[4] for x in rec["cases"]]
    OUT["B_level_sets_by_phase"][lab]["ALL"] = dict(
        n=len(allsel), bias=round(float(np.mean(allsel)), 4),
        mae=round(float(np.mean(np.abs(allsel))), 4))
    print(f"  {lab:32s} " + "  ".join(
        f"{g.strip()[:16]}: b{v['bias']:+.3f} M{v['mae']:.3f}" for g, v in bp.items())
        + f"  ALL: b{np.mean(allsel):+.4f} M{np.mean(np.abs(allsel)):.4f}")

p = os.path.join(HERE, "numbers_phasecheck_2026-11-10.json")
with open(p, "w") as f:
    json.dump(OUT, f, indent=1)
print("\nwrote", p)
