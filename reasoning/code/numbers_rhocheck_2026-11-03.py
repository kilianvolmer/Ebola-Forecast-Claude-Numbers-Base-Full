#!/usr/bin/env python3
"""RHO_SHRINK_LONG: a direct, model-free measurement.  Round 2026-11-03.

The shipped death level is

    rho = (1 - s) * rho_short + s * rho_long

with rho_short the DEATH_LEVEL_WINDOW_WEIGHTS-blended trailing death:case ratio and
rho_long the trailing RHO_LONG_WINDOW-day ratio.  s is the one named judgment parameter
for "how much of the currently elevated death:case regime do we carry forward".

Rather than argue it, PART A measures it: at every historical week-end in the record,
form rho_short and rho_long from data available AT THAT POINT, and score the resulting
blend against the death:case ratio the NEXT week (and the next 1-4 weeks) actually
printed.  The minimising s is read off a grid.  This is the exact quantity in question
and it uses the whole record, not the four fortnight-excursion episodes block O finds.

PART B repeats it conditionally: only at origins whose current reading is ELEVATED
relative to its own 8-week baseline, which is the situation at the live anchor.
PART C reports the shipped-anchor arithmetic for a grid of s.
PART D is the full-record AR(1) on log weekly d/c, for comparability with prior rounds.

Writes reasoning/code/numbers_rhocheck_2026-11-03.json.
"""
from __future__ import annotations
import datetime, importlib.util, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("nm", os.path.join(HERE, "numbers_model_2026-11-03.py"))
nm = importlib.util.module_from_spec(_s); _s.loader.exec_module(nm)

FD = datetime.date(2026, 11, 3)
P = dict(nm.PARAMS)
rows = nm.load_rows(FD)
cumc = nm.cum_of(nm.metric_points(rows, nm.CASES))
cumd = nm.cum_of(nm.metric_points(rows, nm.DEATHS))
END = rows[-1][0]
OUT = {}

DWW = P["DEATH_LEVEL_WINDOW_WEIGHTS"]
LONG = P["RHO_LONG_WINDOW"]


def tot(e, W0, W1):
    """(cases, deaths) over (e-W1, e-W0]."""
    a, b = e - datetime.timedelta(days=W1), e - datetime.timedelta(days=W0)
    if a not in cumc or b not in cumc or a not in cumd or b not in cumd:
        return None
    return (cumc[b] - cumc[a], cumd[b] - cumd[a])


def rho_short_at(e, dww=None):
    dww = dww or DWW
    dacc = cacc = w = 0.0
    for W, ww in sorted(dww.items()):
        v = tot(e, 0, W)
        if v is None or v[0] <= 0:
            return None
        dacc += ww * v[1] / W
        cacc += ww * v[0] / W
        w += ww
    return (dacc / w) / (cacc / w) if cacc > 0 else None


def rho_long_at(e, W=None):
    v = tot(e, 0, W or LONG)
    return (v[1] / v[0]) if (v and v[0] > 0) else None


def realised(e, nweeks=1):
    """d/c over the nweeks weeks AFTER e."""
    a, b = e, e + datetime.timedelta(days=7 * nweeks)
    if a not in cumc or b not in cumc or a not in cumd or b not in cumd:
        return None
    c = cumc[b] - cumc[a]
    return ((cumd[b] - cumd[a]) / c) if c > 0 else None


# ------------------------------------------------------------------ build origins
# Every day that has a full LONG-day lookback, a 10-week baseline for the z-score, and
# at least one realised week ahead.  Exclude any origin whose windows straddle the
# 2026-07-22 bulk reclassification, which is excluded from every estimate elsewhere.
origins = []
d = rows[0][0] + datetime.timedelta(days=max(LONG, 70) + 1)
while d <= END - datetime.timedelta(days=7):
    if (nm.DUMP_END - datetime.timedelta(days=max(LONG, 70))) <= d <= (nm.DUMP_END + datetime.timedelta(days=7)):
        d += datetime.timedelta(days=1); continue
    rs, rl, rr = rho_short_at(d), rho_long_at(d), realised(d, 1)
    if rs and rl and rr:
        base = [tot(d, 7 * i, 7 * (i + 1)) for i in range(1, 9)]
        z = None
        if all(b and b[0] > 0 for b in base):
            lb = np.log(np.array([b[1] / b[0] for b in base]))
            if lb.std(ddof=1) > 0:
                z = (math.log(rs) - lb.mean()) / lb.std(ddof=1)
        origins.append(dict(date=d, rs=rs, rl=rl, r1=rr, z=z,
                            r4=realised(d, 4)))
    d += datetime.timedelta(days=1)

OUT["n_origins"] = len(origins)
OUT["origin_span"] = [str(origins[0]["date"]), str(origins[-1]["date"])] if origins else None
print(f"PART A  {len(origins)} origins, {origins[0]['date']} .. {origins[-1]['date']}")

# ------------------------------------------------------------------ PART A: grid
GRID = [0.0, 0.10, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50, 0.60, 0.70, 0.85, 1.00]


def score(sel, key):
    res = {}
    for s in GRID:
        errs = [math.log(((1 - s) * o["rs"] + s * o["rl"]) / o[key])
                for o in sel if o.get(key)]
        if not errs:
            continue
        e = np.array(errs)
        res[s] = dict(n=len(e), bias=float(e.mean()), mae=float(np.abs(e).mean()),
                      rmse=float(np.sqrt((e ** 2).mean())))
    return res


OUT["A_next1week"] = score(origins, "r1")
OUT["A_next4weeks"] = score(origins, "r4")
best1 = min(OUT["A_next1week"], key=lambda s: OUT["A_next1week"][s]["mae"])
best4 = min(OUT["A_next4weeks"], key=lambda s: OUT["A_next4weeks"][s]["mae"])
OUT["A_best_s_next1"] = best1
OUT["A_best_s_next4"] = best4
print("  next-1-week MAE by s:",
      {s: round(v["mae"], 4) for s, v in OUT["A_next1week"].items()})
print("  next-4-week MAE by s:",
      {s: round(v["mae"], 4) for s, v in OUT["A_next4weeks"].items()})
print(f"  best s: next-1 {best1}, next-4 {best4}")

# ------------------------------------------------------------------ PART B: conditional
hi = [o for o in origins if o["z"] is not None and o["z"] >= 1.0]
hi15 = [o for o in origins if o["z"] is not None and o["z"] >= 1.5]
OUT["B_elevated_z_ge_1.0"] = dict(n=len(hi), grid=score(hi, "r1"),
                                  grid4=score(hi, "r4"))
OUT["B_elevated_z_ge_1.5"] = dict(n=len(hi15), grid=score(hi15, "r1"),
                                  grid4=score(hi15, "r4"))
for k in ("B_elevated_z_ge_1.0", "B_elevated_z_ge_1.5"):
    g = OUT[k]["grid"]
    if g:
        OUT[k]["best_s"] = min(g, key=lambda s: g[s]["mae"])
        g4 = OUT[k]["grid4"]
        OUT[k]["best_s4"] = min(g4, key=lambda s: g4[s]["mae"]) if g4 else None
        print(f"PART B  {k}: n={OUT[k]['n']}  best s next-1 {OUT[k]['best_s']}"
              f"  next-4 {OUT[k]['best_s4']}")
        print("   MAE:", {s: round(v["mae"], 4) for s, v in g.items()})

# live z for reference
live_rs, live_rl = rho_short_at(END), rho_long_at(END)
base = [tot(END, 7 * i, 7 * (i + 1)) for i in range(1, 9)]
lb = np.log(np.array([b[1] / b[0] for b in base]))
OUT["live"] = dict(rho_short=live_rs, rho_long=live_rl,
                   z_of_rho_short_vs_prev8=(math.log(live_rs) - lb.mean()) / lb.std(ddof=1),
                   prev8_mean_dc=float(np.exp(lb.mean())))
print("PART B  live rho_short", round(live_rs, 5), "z", round(OUT["live"]["z_of_rho_short_vs_prev8"], 2))

# --------------------------------------------- PART C: what each s gives at the anchor
OUT["C_anchor"] = {}
for s in GRID:
    OUT["C_anchor"][s] = dict(rho=(1 - s) * live_rs + s * live_rl)
print("PART C  rho at the anchor by s:",
      {s: round(v["rho"], 4) for s, v in OUT["C_anchor"].items()})

# ------------------------------------------------- PART D: AR(1), full record & recent
def ar1(nweeks_back, span_label):
    phis = []
    for ph in range(7):
        s = []
        for j in range(nweeks_back):
            e = END - datetime.timedelta(days=ph + 7 * j)
            v = tot(e, 0, 7)
            if v and v[0] > 0 and not (nm.DUMP_END - datetime.timedelta(days=7) < e <= nm.DUMP_END + datetime.timedelta(days=0)):
                s.append(math.log(v[1] / v[0]))
        if len(s) < 8:
            continue
        s = s[::-1]
        x, y = np.array(s[:-1]), np.array(s[1:])
        den = ((x - x.mean()) ** 2).sum()
        if den > 0:
            phis.append(float(((x - x.mean()) * (y - y.mean())).sum() / den))
    return dict(span=span_label, n_phases=len(phis), phis=phis,
                mean=float(np.mean(phis)) if phis else None,
                sd=float(np.std(phis, ddof=1)) if len(phis) > 1 else None)


OUT["D_ar1_full_record"] = ar1(24, "full record (~24 weeks back)")
OUT["D_ar1_recent"] = ar1(13, "last 13 weeks")
print("PART D  AR(1) full record phi mean",
      round(OUT["D_ar1_full_record"]["mean"], 3),
      "| recent", round(OUT["D_ar1_recent"]["mean"], 3))

# ------------------------------- PART E: does a 7/14 death level beat a 7-only one?
OUT["E_death_level_windows"] = {}
for label, dww in (("{7:1.0}", {7: 1.0}),
                   ("{7:.55,14:.45}", {7: 0.55, 14: 0.45}),
                   ("{7:.5,14:.5}", {7: 0.5, 14: 0.5}),
                   ("{14:1.0}", {14: 1.0}),
                   ("{7:.4,14:.35,21:.25}", {7: 0.4, 14: 0.35, 21: 0.25}),
                   ("case set {7:.35,14:.30,21:.20,28:.15}",
                    {7: 0.35, 14: 0.30, 21: 0.20, 28: 0.15})):
    sel = []
    for o in origins:
        rs = rho_short_at(o["date"], dww)
        if rs:
            sel.append(dict(rs=rs, rl=o["rl"], r1=o["r1"], r4=o["r4"], z=o["z"]))
    g = score(sel, "r1")
    bs = min(g, key=lambda s: g[s]["mae"]) if g else None
    OUT["E_death_level_windows"][label] = dict(
        n=len(sel), best_s=bs, mae_at_best=g[bs]["mae"] if bs is not None else None,
        mae_at_0=g.get(0.0, {}).get("mae"), mae_at_0p35=g.get(0.35, {}).get("mae"),
        mae_at_0p5=g.get(0.5, {}).get("mae"),
        rho_short_live=rho_short_at(END, dww))
    print(f"PART E  death level {label:34s} best s={bs}  "
          f"MAE@best={g[bs]['mae']:.4f}  MAE@0.35={g.get(0.35,{}).get('mae',float('nan')):.4f}  "
          f"live rho_short={rho_short_at(END, dww):.4f}")

p = os.path.join(HERE, "numbers_rhocheck_2026-11-03.json")
with open(p, "w") as f:
    json.dump(OUT, f, indent=1, default=str)
print("\nwrote", p)
