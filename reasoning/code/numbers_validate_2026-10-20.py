#!/usr/bin/env python3
"""INDEPENDENT self-check of forecasts/numbers/2026-10-20_full.csv.

Re-derives the anchor and the four horizons straight from the series (it does NOT import
the model) and tests every condition in the task specification against the shipped CSV.

Run:  python3 reasoning/code/numbers_validate_2026-10-20.py       (no numpy needed)
"""
from __future__ import annotations
import csv, datetime, os, sys

ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
SERIES = os.path.join(ROOT, "data/processed/DRC_numerical_data_daily.csv")
CSVP = os.path.join(ROOT, "forecasts/numbers/2026-10-20_full.csv")
FORECAST_DATE = datetime.date(2026, 10, 20)
CUTOFF = datetime.date(2026, 10, 20)

HEADER = ("forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,horizon_date,"
          "lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,"
          "hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90")
QCOLS = HEADER.split(",")[8:]
LO = ["lo90","lo80","lo70","lo60","lo50","lo40","lo30","lo20","lo10"]
HI = ["hi10","hi20","hi30","hi40","hi50","hi60","hi70","hi80","hi90"]

N = {"ok": 0, "fail": 0}
FAILS = []


def chk(cond, msg):
    if cond:
        N["ok"] += 1
    else:
        N["fail"] += 1
        FAILS.append(msg)


# ---------------------------------------------------------------- re-derive the frame
rows_s = []
with open(SERIES) as f:
    for r in csv.DictReader(f):
        if r["nom"] != "DRC":
            continue
        d = datetime.date.fromisoformat(r["date"])
        if d > CUTOFF:
            continue
        c, k = r["national_cumulative_confirmed_cases"].strip(), r["national_cumulative_confirmed_deaths"].strip()
        if c or k:
            rows_s.append((d, c, k))
rows_s.sort()
anchor_date = max(d for d, c, k in rows_s if c or k)
ac = [int(c) for d, c, k in rows_s if d <= anchor_date and c][-1]
ad = [int(k) for d, c, k in rows_s if d <= anchor_date and k][-1]
hz, d = [], FORECAST_DATE + datetime.timedelta(days=1)
while len(hz) < 4:
    if d.weekday() == 6:
        hz.append(d)
    d += datetime.timedelta(days=1)
ANCH = {"cases": ac, "deaths": ad}

print(f"re-derived anchor_date {anchor_date} ({anchor_date.strftime('%A')})  cases {ac}  deaths {ad}")
print(f"re-derived horizons    {[str(x) for x in hz]}")
print(f"re-derived days_from_anchor {[(x - anchor_date).days for x in hz]}")
print(f"+1 bridging interval   {(hz[0]-anchor_date).days} days")

# ---------------------------------------------------------------- read and test the CSV
with open(CSVP) as f:
    head = f.readline().rstrip("\n")
    rdr = csv.DictReader(f, fieldnames=HEADER.split(","))
    rows = list(rdr)

chk(head == HEADER, f"header mismatch:\n  got {head}\n  want {HEADER}")
chk(len(rows) == 16, f"expected 16 data rows, got {len(rows)}")

seen = set()
by = {}
for r in rows:
    key = (r["metric"], r["type"], r["horizon"])
    chk(key not in seen, f"duplicate row {key}")
    seen.add(key); by[key] = r
    chk(r["forecast_date"] == FORECAST_DATE.isoformat(), f"{key}: forecast_date")
    chk(r["anchor_date"] == anchor_date.isoformat(), f"{key}: anchor_date {r['anchor_date']}")
    chk(r["country"] == "DRC", f"{key}: country")
    chk(r["metric"] in ("cases", "deaths"), f"{key}: metric")
    chk(r["type"] in ("new", "cumulative"), f"{key}: type")
    i = int(r["horizon"][1:]) - 1
    chk(r["horizon"] in ("+1", "+2", "+3", "+4"), f"{key}: horizon label")
    chk(r["horizon_date"] == hz[i].isoformat(), f"{key}: horizon_date {r['horizon_date']}")
    chk(int(r["days_from_anchor"]) == (hz[i] - anchor_date).days,
        f"{key}: days_from_anchor {r['days_from_anchor']}")
    vals = []
    for c in QCOLS:
        v = r[c]
        chk(v == str(int(v)), f"{key}/{c}: not an integer literal ({v})")
        iv = int(v)
        chk(iv >= 0, f"{key}/{c}: negative ({iv})")
        vals.append(iv)
    for a, b, ca, cb in zip(vals, vals[1:], QCOLS, QCOLS[1:]):
        chk(a <= b, f"{key}: {ca}={a} > {cb}={b} (ordering)")
    for lo, hi in zip(LO, HI[::-1]):
        pass

chk(set(seen) == {(m, t, f"+{i}") for m in ("cases", "deaths")
                  for t in ("new", "cumulative") for i in range(1, 5)},
    "row set is not metric x type x horizon")

# central-interval structure: lo90<=lo80<=...<=median<=...<=hi90 already covered above;
# additionally each loX must be <= median <= hiX
for key, r in by.items():
    med = int(r["median"])
    for c in LO:
        chk(int(r[c]) <= med, f"{key}: {c} > median")
    for c in HI:
        chk(int(r[c]) >= med, f"{key}: {c} < median")

# cumulative identities
for m in ("cases", "deaths"):
    A = ANCH[m]
    for i in range(1, 5):
        rc = by[(m, "cumulative", f"+{i}")]
        for c in QCOLS:
            chk(int(rc[c]) >= A, f"{m} cumulative +{i}/{c} < anchor {A}")
    # +1 cumulative == anchor + +1 new at EVERY quantile
    rn = by[(m, "new", "+1")]
    r1 = by[(m, "cumulative", "+1")]
    for c in QCOLS:
        chk(int(r1[c]) == A + int(rn[c]),
            f"{m}: +1 cumulative {c} ({r1[c]}) != anchor {A} + new {c} ({rn[c]})")
    # non-decreasing across horizons at every quantile
    for i in range(1, 4):
        a, b = by[(m, "cumulative", f"+{i}")], by[(m, "cumulative", f"+{i+1}")]
        for c in QCOLS:
            chk(int(a[c]) <= int(b[c]), f"{m} cumulative {c}: +{i} > +{i+1}")

# median cumulative must be >= anchor + median new at +1 only (identity), and the
# cumulative median path must be consistent with a positive median increment
for m in ("cases", "deaths"):
    prev = ANCH[m]
    for i in range(1, 5):
        v = int(by[(m, "cumulative", f"+{i}")]["median"])
        chk(v >= prev, f"{m}: median cumulative not non-decreasing at +{i}")
        prev = v

# the 'new' window lengths implied by the frame
chk((hz[0] - anchor_date).days == int(by[("cases", "new", "+1")]["days_from_anchor"]),
    "+1 days_from_anchor does not equal the bridging interval length")
for i in range(2, 5):
    chk(int(by[("cases", "new", f"+{i}")]["days_from_anchor"]) -
        int(by[("cases", "new", f"+{i-1}")]["days_from_anchor"]) == 7,
        f"+{i} is not 7 days after +{i-1}")

print()
print(f"checks run: {N['ok'] + N['fail']}   passed: {N['ok']}   FAILED: {N['fail']}")
for m in FAILS[:40]:
    print("  FAIL:", m)
sys.exit(1 if N["fail"] else 0)
