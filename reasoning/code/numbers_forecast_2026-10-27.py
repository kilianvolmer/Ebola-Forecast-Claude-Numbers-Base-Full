#!/usr/bin/env python3
"""THE GENERATOR.  Writes the shipped CSV for round 2026-10-27.

  forecasts/numbers/2026-10-27_full.csv        16 rows, DRC only
  reasoning/code/numbers_params_2026-10-27.json  every estimated input and every PARAM

No value in the CSV is typed by hand: every figure is a quantile of the joint simulated
distribution produced by numbers_model_2026-10-27.py under the PARAMS block recorded in
the JSON.  Cumulative is accumulated ON EACH PATH and only then quantiled, so quantiles
are never added across horizons; the +1 identity (cumulative = anchor + new at every
quantile) is re-asserted exactly after rounding.

    python3.13 reasoning/code/numbers_forecast_2026-10-27.py [--suffix _v2]
"""
from __future__ import annotations
import argparse, csv, datetime, importlib.util, json, math, os
import numpy as np

ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
spec = importlib.util.spec_from_file_location("nm", os.path.join(ROOT, "reasoning/code/numbers_model_2026-10-27.py"))
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)

FORECAST_DATE = datetime.date(2026, 10, 27)
CUTOFF = datetime.date(2026, 10, 27)
HEADER = ("forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,horizon_date,"
          "lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,"
          "hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90").split(",")

ap = argparse.ArgumentParser()
ap.add_argument("--suffix", default="")
args = ap.parse_args()
OUTCSV = os.path.join(ROOT, "forecasts/numbers/%s_full%s.csv" % (FORECAST_DATE, args.suffix))
OUTJSON = os.path.join(ROOT, "reasoning/code/numbers_params_%s%s.json" % (FORECAST_DATE, args.suffix))

P = dict(M.PARAMS)
obs = M.load_series(CUTOFF)
anchor_date, A_C, A_D, hz = M.frame(obs, FORECAST_DATE)
days = [(h - anchor_date).days for h in hz]
est = M.estimate(obs, anchor_date, P)
assert est["anchor_cases"] == A_C and est["anchor_deaths"] == A_D

print("forecast_date %s  cutoff %s" % (FORECAST_DATE, CUTOFF))
print("anchor %s (%s)  cases %d  deaths %d  cumCFR %.4f"
      % (anchor_date, anchor_date.strftime("%A"), A_C, A_D, A_D / A_C))
print("horizons %s  days_from_anchor %s  window lengths %s"
      % ([str(h) for h in hz], days, [days[0], 7, 7, 7]))
print("L0 %.5f cases/day (= %.2f per 7 days)   r0 %+.7f/day (x%.5f per week)"
      % (est["L0"], est["L0"] * 7, est["r0"], math.exp(7 * est["r0"])))
print("r_fit %+.7f/day (x%.5f per week) before the %.2f shrinkage toward persistence"
      % (est["r_fit"], math.exp(7 * est["r_fit"]), P["GROWTH_PERSISTENCE_WEIGHT"]))
print("rho_short %.6f  rho_long(%dd) %.6f  shrink %.2f -> rho_raw %.6f  x RHO_ADJ %.3f = rho %.6f"
      % (est["rho_short"], P["RHO_LONG_WINDOW"], est["rho_long"], P["RHO_SHRINK_LONG"],
         est["rho_raw"], P["RHO_ADJ"], est["rho"]))
print("central death level %.5f/day (= %.2f per 7 days)" % (est["rho"] * est["L0"], est["rho"] * est["L0"] * 7))

sim = M.simulate(est, anchor_date, hz, P)
N = sim["new_c"].shape[0]
print("simulated %d paths, seed %d" % (N, P["SEED"]))

# deterministic central path, for tracing only (not used to write the CSV)
T = days[-1]
k = np.arange(1, T + 1)
mu = est["L0"] * np.exp(est["r0"] * np.cumsum(P["DAMP"] ** ((k - 1) / 7.0)))
lag = int(P["DEATH_LAG_DAYS"])
mu_d = np.concatenate([np.full(lag, est["L0"]), mu[:T - lag]]) if lag else mu
st = [0] + days[:3]
central = [dict(days=days[i] - st[i],
                new_cases=float(mu[st[i]:days[i]].sum()),
                new_deaths=float(est["rho"] * mu_d[st[i]:days[i]].sum())) for i in range(4)]
print("\ndeterministic central path:")
for i, c in enumerate(central):
    print("   +%d  %d d   cases %7.2f   deaths %7.2f" % (i + 1, c["days"], c["new_cases"], c["new_deaths"]))


def qrow(arr):
    return [int(round(x)) for x in np.percentile(arr, M.QPCT)]


def enforce(v):
    """Non-negative integers, non-decreasing across the 19 quantile columns."""
    v = [max(0, int(x)) for x in v]
    for i in range(1, len(v)):
        if v[i] < v[i - 1]:
            v[i] = v[i - 1]
    return v


rows, Q = [], {}
for metric, kn, kc, anc in (("cases", "new_c", "cum_c", A_C), ("deaths", "new_d", "cum_d", A_D)):
    for typ, key in (("new", kn), ("cumulative", kc)):
        for i in range(4):
            q = enforce(qrow(sim[key][:, i]))
            Q[(metric, typ, i)] = q

# The +1 identity: cumulative = anchor + new at EVERY quantile.  It holds exactly in the
# simulation (cum = anchor + new at +1 on every path), and is re-asserted after rounding.
for metric, anc in (("cases", A_C), ("deaths", A_D)):
    Q[(metric, "cumulative", 0)] = [anc + x for x in Q[(metric, "new", 0)]]
    # cumulative quantiles must be >= anchor and non-decreasing across horizons
    for i in range(1, 4):
        Q[(metric, "cumulative", i)] = [max(a, b) for a, b in
                                        zip(Q[(metric, "cumulative", i)], Q[(metric, "cumulative", i - 1)])]
    for i in range(4):
        Q[(metric, "cumulative", i)] = [max(anc, x) for x in Q[(metric, "cumulative", i)]]

for metric in ("cases", "deaths"):
    for typ in ("new", "cumulative"):
        for i in range(4):
            rows.append([str(FORECAST_DATE), str(anchor_date), days[i], "DRC", metric, typ,
                         "+%d" % (i + 1), str(hz[i])] + Q[(metric, typ, i)])

os.makedirs(os.path.dirname(OUTCSV), exist_ok=True)
# LF line endings, not csv.writer's default CRLF: the specification gives the header as a
# plain line, and a trailing \r would make the last field of every row carry it for any
# consumer that splits on commas rather than using a CSV reader.  (Rounds up to and
# including 2026-10-20 shipped CRLF; numbers_validate_2026-10-27.py checks this now.)
with open(OUTCSV, "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(HEADER)
    w.writerows(rows)
print("\nwrote %s  (%d rows + header)" % (OUTCSV, len(rows)))

print("\nmedians:")
for r in rows:
    print("   %-6s %-10s %s %s  median %6d   50%% [%d, %d]   90%% [%d, %d]"
          % (r[4], r[5], r[6], r[7], r[17], r[12], r[22], r[8], r[26]))

json.dump(dict(
    forecast_date=str(FORECAST_DATE), cutoff=str(CUTOFF),
    anchor_date=str(anchor_date), anchor_weekday=anchor_date.strftime("%A"),
    anchor_cases=A_C, anchor_deaths=A_D, cum_cfr=A_D / A_C,
    horizons=[str(h) for h in hz], days_from_anchor=days,
    window_lengths=[days[0], 7, 7, 7],
    L0=est["L0"], L0_per_week=est["L0"] * 7, L0_raw=est["L0_raw"],
    r0=est["r0"], r_fit=est["r_fit"],
    weekly_factor_fit=math.exp(7 * est["r_fit"]), weekly_factor_r0=math.exp(7 * est["r0"]),
    rho=est["rho"], rho_raw=est["rho_raw"], rho_short=est["rho_short"],
    rho_long=est["rho_long"], rho_ratio=est["rho_ratio"], rho_direct=est["rho_direct"],
    D0_raw=est["D0_raw"], death_level_per_week=est["rho"] * est["L0"] * 7,
    death_levels={str(k2): v for k2, v in est["dlevels"].items()},
    levels={str(k2): dict(raw=v[0], recentred=v[1]) for k2, v in est["levels"].items()},
    ratios={str(k2): v for k2, v in est["ratios"].items()},
    qp_fits={str(k2): dict(r=v[0], se=v[1], weekly=math.exp(7 * v[0])) for k2, v in est["fits"].items()},
    deterministic_central_path=central,
    baselines=M.baselines(obs, anchor_date, hz),
    params={k2: v for k2, v in P.items()},
), open(OUTJSON, "w"), indent=1, default=str)
print("wrote", OUTJSON)
