#!/usr/bin/env python3
"""Independent self-check of the shipped CSV.  Round 2026-12-22.

Imports NOTHING from the model and uses no third-party package, so it runs on the
plain python3 in this environment (3.11, no numpy).  It re-derives the anchor, the
horizons and the window lengths from the series and from the task specification text,
then tests every condition the specification states on the shipped file.

    python3 reasoning/code/numbers_validate_2026-12-22.py
"""
from __future__ import annotations
import csv, datetime, os, sys

ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
SERIES = os.path.join(ROOT, "data/processed/DRC_numerical_data_daily.csv")
CSVP = os.path.join(ROOT, "forecasts/numbers/2026-12-22_full.csv")

FORECAST_DATE = datetime.date(2026, 12, 22)
HEADER = ("forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,"
          "horizon_date,lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,"
          "hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90")
QCOLS = HEADER.split(",")[8:]

ok = fail = 0
msgs = []


def chk(cond, what):
    global ok, fail
    if cond:
        ok += 1
    else:
        fail += 1
        msgs.append(what)


# ---------------------------------------------------------- re-derive the frame
rows = []
with open(SERIES) as f:
    for r in csv.DictReader(f):
        if r["nom"] != "DRC":
            continue
        d = datetime.date.fromisoformat(r["date"])
        if d > FORECAST_DATE:
            continue
        c = r["national_cumulative_confirmed_cases"].strip()
        k = r["national_cumulative_confirmed_deaths"].strip()
        if not c and not k:
            continue
        rows.append((d, int(c) if c else None, int(k) if k else None))
rows.sort()

# anchor_date = latest date reporting EITHER metric; each metric's anchor is its own
# latest reported cumulative value on or before that date.
anchor_date = rows[-1][0]
A_C = next(r[1] for r in reversed(rows) if r[1] is not None)
A_D = next(r[2] for r in reversed(rows) if r[2] is not None)

# horizons = the first four Sundays strictly after forecast_date
hz, d = [], FORECAST_DATE + datetime.timedelta(days=1)
while len(hz) < 4:
    if d.weekday() == 6:
        hz.append(d)
    d += datetime.timedelta(days=1)

print(f"re-derived frame: anchor_date {anchor_date} ({anchor_date.strftime('%A')}), "
      f"cases {A_C}, deaths {A_D}")
print(f"re-derived horizons {[str(x) for x in hz]} "
      f"days_from_anchor {[(x - anchor_date).days for x in hz]}")
chk(anchor_date == datetime.date(2026, 12, 18), "anchor_date is 2026-12-18 (Friday)")
chk(A_C == 13566, "anchor cases 13566")
chk(A_D == 6800, "anchor deaths 6800")
chk(all(x.weekday() == 6 for x in hz), "all horizon dates are Sundays")
chk(hz[0] > FORECAST_DATE, "+1 is strictly after the forecast date")
chk((hz[0] - anchor_date).days == 9, "+1 bridging interval is 9 days "
    "(Friday anchor, Sunday horizon -- the 2026-12-19 row carries recovered and "
    "isolation but NEITHER confirmed metric, so the anchor is 12-18)")
chk(hz[0] == datetime.date(2026, 12, 27), "+1 horizon is 2026-12-27 (Christmas week)")
chk(hz[1] == datetime.date(2027, 1, 3), "+2 horizon is 2027-01-03 (New Year week)")
chk(hz[2] == datetime.date(2027, 1, 10), "+3 horizon is 2027-01-10 (catch-up week)")
chk(hz[3] == datetime.date(2027, 1, 17), "+4 horizon is 2027-01-17")

# This round the record carries NO metric-level blank: the 2026-10-30 deaths cell that
# round 2026-11-03 had to handle structurally has since been back-filled to 5058.  The
# only gap inside the anchor week is the WHOLE-ROW gap at 2026-11-02, which the
# cumulative ledger spans (2026-11-01 -> 2026-11-03 is one 2-day interval, +136 cases
# and +72 deaths), so the anchor-week totals are complete.
by_date = {r[0]: r for r in rows}
chk(datetime.date(2026, 11, 2) not in by_date,
    "2026-11-02 is a whole-row gap (the only gap inside the anchor week)")
chk(by_date[datetime.date(2026, 10, 30)][2] == 5058,
    "2026-10-30 deaths has been back-filled to 5058")
chk(by_date[datetime.date(2026, 10, 30)][1] == 10414, "2026-10-30 cases is 10414")
chk(all(r[1] is not None and r[2] is not None for r in rows
        if r[0] >= datetime.date(2026, 10, 9)),
    "no metric-level blank anywhere since 2026-10-09")
# the anchor week total that the whole forecast is centred on
chk(by_date[datetime.date(2026, 11, 7)][1] - by_date[datetime.date(2026, 10, 31)][1] == 453,
    "anchor-week case total is 453")
chk(by_date[datetime.date(2026, 11, 7)][2] - by_date[datetime.date(2026, 10, 31)][2] == 220,
    "anchor-week death total is 220")

# ---------------------------------------------------------- read the shipped file
raw = open(CSVP, "rb").read()
chk(b"\r\n" not in raw, "file uses LF line endings, not CRLF")
chk(raw.endswith(b"\n"), "file ends with a newline")
text = raw.decode()
lines = text.rstrip("\n").split("\n")
chk(lines[0] == HEADER, "header matches the specification character-for-character")
chk(len(lines) == 17, f"17 lines = header + 16 rows (got {len(lines)})")

recs = list(csv.DictReader(text.splitlines()))
chk(len(recs) == 16, f"16 data rows (got {len(recs)})")

seen = set()
for r in recs:
    key = (r["metric"], r["type"], r["horizon"])
    chk(key not in seen, f"no duplicate row {key}")
    seen.add(key)
    chk(r["forecast_date"] == "2026-12-22", "forecast_date is 2026-12-22")
    chk(r["anchor_date"] == str(anchor_date), "anchor_date column matches the series")
    chk(r["country"] == "DRC", "country is DRC")
    chk(r["metric"] in ("cases", "deaths"), "metric in {cases,deaths}")
    chk(r["type"] in ("new", "cumulative"), "type in {new,cumulative}")
    i = int(r["horizon"][1:]) - 1
    chk(r["horizon"] in ("+1", "+2", "+3", "+4"), "horizon in +1..+4")
    chk(r["horizon_date"] == str(hz[i]), f"horizon_date for {r['horizon']}")
    chk(int(r["days_from_anchor"]) == (hz[i] - anchor_date).days,
        f"days_from_anchor for {r['horizon']}")
    vals = [r[c] for c in QCOLS]
    for c, v in zip(QCOLS, vals):
        chk(v.lstrip("-").isdigit(), f"{c} is an integer literal")
        chk(int(v) >= 0, f"{c} >= 0")
    iv = [int(v) for v in vals]
    chk(all(a <= b for a, b in zip(iv, iv[1:])),
        f"ascending lo90<=...<=median<=...<=hi90 for {key}")
    chk(iv[9] == int(r["median"]), "median is the 10th quantile column")

chk(len(seen) == 16, "all 16 metric x type x horizon combinations present")
for m in ("cases", "deaths"):
    for t in ("new", "cumulative"):
        for h in range(1, 5):
            chk((m, t, f"+{h}") in seen, f"row present: {m} {t} +{h}")

# ---------------------------------------------------------- cross-row identities
G = {(r["metric"], r["type"], r["horizon"]): [int(r[c]) for c in QCOLS] for r in recs}
for m, anchor in (("cases", A_C), ("deaths", A_D)):
    n1 = G[(m, "new", "+1")]
    c1 = G[(m, "cumulative", "+1")]
    for j, c in enumerate(QCOLS):
        chk(c1[j] == anchor + n1[j],
            f"{m} +1 cumulative = anchor + new at {c} ({c1[j]} vs {anchor}+{n1[j]})")
    prev = None
    for h in range(1, 5):
        cur = G[(m, "cumulative", f"+{h}")]
        for j, c in enumerate(QCOLS):
            chk(cur[j] >= anchor, f"{m} cumulative +{h} {c} >= anchor")
            if prev is not None:
                chk(cur[j] >= prev[j],
                    f"{m} cumulative non-decreasing +{h-1}->+{h} at {c}")
        prev = cur

# the increments implied by consecutive cumulative medians must be positive and the
# `new` medians must be of the same order (quantiles do not add, so this is a sanity
# band, not an identity)
for m in ("cases", "deaths"):
    for h in range(2, 5):
        d_med = (G[(m, "cumulative", f"+{h}")][9] - G[(m, "cumulative", f"+{h-1}")][9])
        n_med = G[(m, "new", f"+{h}")][9]
        chk(d_med > 0, f"{m} cumulative median strictly increases at +{h}")
        chk(abs(d_med - n_med) <= max(0.35 * n_med, 20),
            f"{m} +{h} cumulative-median increment {d_med} near new median {n_med}")

# ---------------------------------------------------------- report
print(f"\n{ok + fail} checks, {fail} failures")
if fail:
    for mm in msgs[:40]:
        print("  FAIL:", mm)
    sys.exit(1)
print("ALL CHECKS PASS")
