"""Evidence for the post-FLOOR counting fence: the explicit word witness.

Runs the fence driver over three horizons (60/120/240 periods). Each run
sweeps the (1,1)+m*(2,1) schedule family at m in {2, 3, 5}. Required
outcomes, read from the driver's JSON rows: at m = 3 (the minimal
witness) the tame ratio A grows monotonically per period with A > 1 at
the horizon, the shallow (depth-1) pd times have density > 0.3, and at
the largest horizon the tame set is finite at every width 0-8 (last
tame time strictly inside the horizon); the dyadic-block visit maximum
at m = 3 stays flat while the horizon quadruples (bounded V_j); and at
m = 2 the ratio does NOT grow (negative control - the family is not
vacuously passing). Exit 0 = all required outcomes hold.
"""

import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)


def run(periods):
    out = OUT / f"fence_p{periods}.json"
    proc = subprocess.run(
        [sys.executable, str(HERE / "word_fence.py"), "--m", "3",
         "--periods", str(periods), "--depth-cap", "1",
         "--output", str(out)],
        capture_output=True, text=True)
    sys.stdout.write(proc.stdout)
    if proc.returncode != 0:
        print(f"DRIVER FAILED periods={periods}")
        sys.stderr.write(proc.stderr)
        sys.exit(1)
    return json.loads(out.read_text())


def row(data, m):
    return next(r for r in data["rows"] if r["m"] == m)


maxvisits = []
for periods in (60, 120, 240):
    data = run(periods)
    r3 = row(data, 3)
    if not (r3["A_final_gt_1"] and r3["A_monotone_growing_over_periods"]
            and r3["shallow_pd_density"] > 0.3):
        print(f"FENCE CLAUSE FAILED at m=3 periods={periods}")
        sys.exit(1)
    maxvisits.append(r3["max_visits_per_dyadic_block"])
    r2 = row(data, 2)
    if r2["A_final_gt_1"] or r2["A_monotone_growing_over_periods"]:
        print(f"NEGATIVE CONTROL FAILED at periods={periods}: m=2 grew")
        sys.exit(1)
# NT at the largest horizon: every width's tame set closed strictly inside
last = {int(k): v for k, v in r3["last_tame_time_by_width"].items()}
if not all(v < r3["horizon"] for v in last.values()):
    print(f"TAME SET NOT CLOSED INSIDE HORIZON: {last} vs {r3['horizon']}")
    sys.exit(1)
if max(maxvisits) - min(maxvisits) > 5:
    print(f"DYADIC VISIT MAX NOT FLAT: {maxvisits}")
    sys.exit(1)
print(f"m=3 last tame times (periods=240): {last}")
print(f"max dyadic visits across horizons: {maxvisits} (flat)")
print("POST_FLOOR_COUNTING_FENCE_PASS")
