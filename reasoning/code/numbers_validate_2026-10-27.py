#!/usr/bin/env python3
"""INDEPENDENT VALIDATOR for forecasts/numbers/2026-10-27_full.csv.

Deliberately imports NOTHING from the model or the generator and uses no third-party
package: it re-reads data/processed/DRC_numerical_data_daily.csv with the standard library
and re-derives the anchor, the horizons and the window lengths from the specification
text, then tests every self-check condition on the shipped file.

    python3 reasoning/code/numbers_validate_2026-10-27.py [path-to-csv]

Exit status 0 = all checks pass.
"""
from __future__ import annotations
import csv, datetime, os, sys

ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
SERIES = os.path.join(ROOT, "data/processed/DRC_numerical_data_daily.csv")
CSVPATH = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "forecasts/numbers/2026-10-27_full.csv")

FORECAST_DATE = datetime.date(2026, 10, 27)
CUTOFF = datetime.date(2026, 10, 27)

HEADER = ("forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,horizon_date,"
          "lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,"
          "hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90")
QC = HEADER.split(",")[8:]          # the 19 quantile columns, in ascending order

fails, checks = [], 0


def chk(cond, msg):
    global checks
    checks += 1
    if not cond:
        fails.append(msg)


# ---------------------------------------------------------------- re-derive the frame
rows_series = []
with open(SERIES) as f:
    for r in csv.DictReader(f):
        if r["nom"] != "DRC":
            continue
        d = datetime.date.fromisoformat(r["date"])
        if d > CUTOFF:
            continue
        c, k = r["national_cumulative_confirmed_cases"].strip(), r["national_cumulative_confirmed_deaths"].strip()
        if c or k:
            rows_series.append((d, c, k))
rows_series.sort()

# anchor_date = the latest date <= cutoff reporting EITHER cumulative metric
anchor_date = rows_series[-1][0]
# anchor = each metric's latest reported cumulative value on or before anchor_date
A_C = A_D = None
for d, c, k in reversed(rows_series):
    if A_C is None and c:
        A_C = int(c)
    if A_D is None and k:
        A_D = int(k)
    if A_C is not None and A_D is not None:
        break

hz, d = [], FORECAST_DATE + datetime.timedelta(days=1)
while len(hz) < 4:
    if d.weekday() == 6:
        hz.append(d)
    d += datetime.timedelta(days=1)
days = [(h - anchor_date).days for h in hz]
wl = [days[0], 7, 7, 7]

print("re-derived from the series, independently of the model:")
print("   anchor_date  = %s (%s)" % (anchor_date, anchor_date.strftime("%A")))
print("   anchor cases = %d   anchor deaths = %d" % (A_C, A_D))
print("   horizons     = %s" % [str(h) for h in hz])
print("   days_from_anchor = %s   window lengths = %s" % (days, wl))

# ---------------------------------------------------------------- the file
with open(CSVPATH, newline="") as f:
    raw = f.read()
lines = raw.rstrip("\n").split("\n")
chk(lines[0] == HEADER, "header mismatch:\n  got %r\n  want %r" % (lines[0], HEADER))
chk(len(lines) == 17, "expected 17 lines (header + 16 rows), got %d" % len(lines))
with open(CSVPATH, newline="") as f:
    rows = list(csv.DictReader(f))
chk(len(rows) == 16, "expected 16 data rows, got %d" % len(rows))

want = {(m, t, "+%d" % (i + 1)) for m in ("cases", "deaths")
        for t in ("new", "cumulative") for i in range(4)}
got = {(r["metric"], r["type"], r["horizon"]) for r in rows}
chk(got == want, "row key set mismatch: missing %s extra %s" % (want - got, got - want))

by = {}
for r in rows:
    chk(r["forecast_date"] == str(FORECAST_DATE), "bad forecast_date %s" % r["forecast_date"])
    chk(r["anchor_date"] == str(anchor_date), "bad anchor_date %s" % r["anchor_date"])
    chk(r["country"] == "DRC", "bad country %s" % r["country"])
    i = int(r["horizon"][1:]) - 1
    chk(r["horizon_date"] == str(hz[i]), "bad horizon_date for %s" % r["horizon"])
    chk(int(r["days_from_anchor"]) == days[i],
        "bad days_from_anchor for %s: %s != %d" % (r["horizon"], r["days_from_anchor"], days[i]))
    vals = []
    for c in QC:
        s = r[c]
        chk(s.strip() == s and s != "", "blank/padded value in %s %s" % (r["metric"], c))
        chk(s.lstrip("-").isdigit(), "non-integer value %r in %s %s %s" % (s, r["metric"], r["type"], c))
        v = int(s)
        chk(v >= 0, "negative value %d in %s %s %s %s" % (v, r["metric"], r["type"], r["horizon"], c))
        vals.append(v)
    for j in range(1, len(vals)):
        chk(vals[j - 1] <= vals[j],
            "quantiles not ascending in %s %s %s: %s(%d) > %s(%d)"
            % (r["metric"], r["type"], r["horizon"], QC[j - 1], vals[j - 1], QC[j], vals[j]))
    chk(vals[0] <= vals[9] <= vals[18],
        "lo90 <= median <= hi90 violated in %s %s %s" % (r["metric"], r["type"], r["horizon"]))
    by[(r["metric"], r["type"], i)] = vals

# `new` window lengths: +1 covers the bridging interval, +2..+4 cover 7 days
chk(days[0] == (hz[0] - anchor_date).days, "+1 bridging interval length wrong")
for i in (1, 2, 3):
    chk(days[i] - days[i - 1] == 7, "+%d does not cover 7 days (gap %d)" % (i + 1, days[i] - days[i - 1]))

# cumulative >= anchor, non-decreasing across horizons, and the +1 identity
for m, anc in (("cases", A_C), ("deaths", A_D)):
    for i in range(4):
        for j, c in enumerate(QC):
            chk(by[(m, "cumulative", i)][j] >= anc,
                "%s cumulative +%d %s = %d < anchor %d" % (m, i + 1, c, by[(m, "cumulative", i)][j], anc))
        if i:
            for j, c in enumerate(QC):
                chk(by[(m, "cumulative", i)][j] >= by[(m, "cumulative", i - 1)][j],
                    "%s cumulative %s decreases from +%d to +%d" % (m, c, i, i + 1))
    for j, c in enumerate(QC):
        chk(by[(m, "cumulative", 0)][j] == anc + by[(m, "new", 0)][j],
            "+1 identity broken for %s at %s: %d != %d + %d"
            % (m, c, by[(m, "cumulative", 0)][j], anc, by[(m, "new", 0)][j]))

# sanity: medians are finite, positive and not absurd relative to the recent series level
cumd = {}
prev = None
for d_, c, k in rows_series:
    if c and k:
        cumd[d_] = (int(c), int(k))
last7c = cumd[anchor_date][0] - cumd[anchor_date - datetime.timedelta(days=7)][0]
last7d = cumd[anchor_date][1] - cumd[anchor_date - datetime.timedelta(days=7)][1]
for m, l7 in (("cases", last7c), ("deaths", last7d)):
    for i in range(4):
        med = by[(m, "new", i)][9]
        lo, hi = 0.25 * l7 * wl[i] / 7.0, 3.0 * l7 * wl[i] / 7.0
        chk(lo <= med <= hi,
            "%s new +%d median %d outside [0.25x, 3x] of the scaled anchor week (%.0f-%.0f)"
            % (m, i + 1, med, lo, hi))
    # the 90% band must contain the scaled anchor-week value at +1 (a weak smell test)
    chk(by[(m, "new", 0)][0] <= l7 * wl[0] / 7.0 <= by[(m, "new", 0)][18],
        "%s +1 90%% band excludes the scaled anchor-week total" % m)

print("\nanchor-week totals used for the smell test: cases %d, deaths %d" % (last7c, last7d))
print("%d checks, %d failures" % (checks, len(fails)))
for f_ in fails:
    print("   FAIL:", f_)
sys.exit(1 if fails else 0)
