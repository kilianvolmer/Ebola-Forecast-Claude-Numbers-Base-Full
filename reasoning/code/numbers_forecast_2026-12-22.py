#!/usr/bin/env python3
"""THE GENERATOR.  Writes forecasts/numbers/2026-12-22_full.csv and the params JSON.

Every value in the CSV is a quantile of the simulated joint predictive distribution
produced by numbers_model_2026-12-22.py.  Nothing is hand-entered.

    python3.13 reasoning/code/numbers_forecast_2026-12-22.py

Post-processing applied to the simulated quantiles, in this order:
  1. round to non-negative integers;
  2. enforce ascending order within each row (a quantile vector can only tie, never
     invert, after rounding -- this is belt and braces);
  3. re-assert cumulative = anchor + new at `+1` AT EVERY QUANTILE (it holds exactly
     on every path before rounding; rounding the two independently could break it by 1);
  4. enforce cumulative non-decreasing across horizons at each quantile, and >= anchor.
Each step is also re-checked, independently, by numbers_validate_2026-12-22.py.
"""
from __future__ import annotations
import csv, datetime, importlib.util, json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
_s = importlib.util.spec_from_file_location("nm", os.path.join(HERE, "numbers_model_2026-12-22.py"))
nm = importlib.util.module_from_spec(_s); _s.loader.exec_module(nm)

FORECAST_DATE = datetime.date(2026, 12, 22)
OUT_CSV = os.path.join(ROOT, "forecasts/numbers/2026-12-22_full.csv")
HEADER = ("forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,"
          "horizon_date,lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,"
          "hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90").split(",")

P = dict(nm.PARAMS)
rows = nm.load_rows(FORECAST_DATE)
anchor_date, A_C, A_D, horizons = nm.frame(rows, FORECAST_DATE)
est = nm.estimate(rows, anchor_date, P)
sim = nm.simulate(est, anchor_date, horizons, P)

print(f"anchor {anchor_date} ({anchor_date.strftime('%A')})  cases {A_C}  deaths {A_D}")
print(f"horizons {[str(h) for h in horizons]}  "
      f"days_from_anchor {[(h - anchor_date).days for h in horizons]}")
print(f"L0 {est['L0']:.5f}  r0 {est['r0']:+.7f}  rho {est['rho']:.6f}  "
      f"(rho_short {est['rho_short']:.6f}, rho_long {est['rho_long']:.6f})")


def qrow(col):
    v = np.percentile(col, nm.QPCT)
    v = np.maximum(np.round(v), 0).astype(int)
    return list(np.maximum.accumulate(v))      # ascending, belt and braces


table = {}
for metric, nk, ck in (("cases", "new_c", "cum_c"), ("deaths", "new_d", "cum_d")):
    new_q = [qrow(sim[nk][:, h]) for h in range(4)]
    cum_q = [qrow(sim[ck][:, h]) for h in range(4)]
    anchor = A_C if metric == "cases" else A_D
    # (3) +1 cumulative = anchor + +1 new, at every quantile
    cum_q[0] = [anchor + x for x in new_q[0]]
    # (4) >= anchor, and non-decreasing across horizons at each quantile
    for h in range(4):
        cum_q[h] = [max(x, anchor) for x in cum_q[h]]
        if h:
            cum_q[h] = [max(a, b) for a, b in zip(cum_q[h], cum_q[h - 1])]
    table[metric] = dict(new=new_q, cumulative=cum_q)

out = []
for metric in ("cases", "deaths"):
    for typ in ("new", "cumulative"):
        for h in range(4):
            out.append([str(FORECAST_DATE), str(anchor_date),
                        (horizons[h] - anchor_date).days, "DRC", metric, typ,
                        f"+{h+1}", str(horizons[h])] + table[metric][typ][h])

os.makedirs(os.path.dirname(OUT_CSV), exist_ok=True)
with open(OUT_CSV, "w", newline="\n") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(HEADER)
    w.writerows(out)
print(f"\nwrote {OUT_CSV}  ({len(out)} rows)")

for r in out:
    print("  " + ",".join(str(x) for x in r))

params = dict(
    round="2026-12-22", forecast_date=str(FORECAST_DATE),
    anchor_date=str(anchor_date), anchor_weekday=anchor_date.strftime("%A"),
    anchor_cases=A_C, anchor_deaths=A_D,
    horizons=[dict(h=f"+{i+1}", date=str(d), days_from_anchor=(d - anchor_date).days,
                   window_days=((d - anchor_date).days if i == 0 else 7))
              for i, d in enumerate(horizons)],
    estimates={k: (v if not isinstance(v, dict) else
                   {str(kk): vv for kk, vv in v.items()}) for k, v in est.items()},
    params={k: (v if not isinstance(v, dict) else {str(kk): vv for kk, vv in v.items()})
            for k, v in P.items()},
    central_path=dict(
        new_cases=[float(np.median(sim["new_c"][:, h])) for h in range(4)],
        new_deaths=[float(np.median(sim["new_d"][:, h])) for h in range(4)]),
    baselines=nm.baselines(rows, anchor_date, horizons),
)
pj = os.path.join(HERE, "numbers_params_2026-12-22.json")
with open(pj, "w") as f:
    json.dump(params, f, indent=1, default=str)
print("wrote", pj)
