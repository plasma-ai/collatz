# Door evidence wrapper: the depth-free frame's base table and horizon samples.
#
# Checks (all exact integer arithmetic, deterministic):
#   1. Base table, exhaustive interior letter-valid three-unit configurations,
#      j = 3..6, depth-free (m >= 2, coprime conductors) with one-step lattice
#      trades k in {0,1}: certified/letter-valid must equal exactly
#      0/8, 34/283, 10738/15424, 35820/36144, with zero self-check failures
#      (every accepted certificate re-verified against D_r rho(w') mod D_j).
#   2. Horizon samples at the Cond_3-failing levels above the base:
#      j = 8, 600 uniform draws (deterministic LCG, seed 1008), full rebuild
#      self-check; j = 10, 11, 12, 13, 120 draws each, cross-depth self-check.
#      Every sampled configuration must be certified (0 residual).
#
# Runtime: full run ~15-20 min (the j = 10..13 samples dominate); --quick runs
# the base table and the j = 8 sample only, ~5 min. Exit 0 iff every check
# passes. Output under output/.
#
# The drivers in util/ are the instruments of record for the depth-free
# frame search (stamps scrubbed to timeless form); this wrapper only invokes them
# and asserts their printed counts.
import argparse
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
UTIL = HERE / "util"
OUT = HERE / "output"

BASE_EXPECT = {3: (8, 0), 4: (283, 34), 5: (15424, 10738), 6: (36144, 35820)}
HORIZON_QUICK = [("8", "600")]
HORIZON_FULL = [("8", "600"), ("10,11,12,13", "120")]


def run(cmd, log_name):
    proc = subprocess.run(
        [sys.executable] + cmd, cwd=UTIL, capture_output=True, text=True
    )
    (OUT / log_name).write_text(proc.stdout + proc.stderr)
    if proc.returncode != 0:
        print(f"FAIL: {' '.join(cmd)} exited {proc.returncode}")
        return None
    # the drivers print one or more JSON blocks; take the last one with "rows"
    decoder = json.JSONDecoder()
    text = proc.stdout
    found, i = None, 0
    while True:
        j = text.find("{", i)
        if j < 0:
            break
        try:
            obj, end = decoder.raw_decode(text[j:])
        except ValueError:
            i = j + 1
            continue
        if isinstance(obj, dict) and "rows" in obj:
            found = obj
        i = j + end
    return found


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true",
                    help="base table + j = 8 sample only (~5 min)")
    args = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    failures = []

    base = run(["combined_frame.py", "--max-j", "6", "--shift-lo", "0",
                "--shift-hi", "1", "--letter-valid-only"], "base_table.log")
    if base is None:
        failures.append("base table driver failed")
    else:
        if base.get("identity_3_precheck") != "PASS":
            failures.append("identity precheck")
        for row in base["rows"]:
            j = row["j"]
            lv, cert = BASE_EXPECT[j]
            if (row["letter_valid"], row["letter_valid_certified"]) != (lv, cert):
                failures.append(f"base counts at j={j}: {row['letter_valid']}/{row['letter_valid_certified']}")
            if row["self_check_failures"] != 0:
                failures.append(f"self-check failures at j={j}")

    for levels, n in (HORIZON_QUICK if args.quick else HORIZON_FULL):
        samp = run(["random_sample_scan.py", levels, n, "0,1"],
                   f"horizon_{levels.replace(',', '_')}.log")
        if samp is None:
            failures.append(f"sampler failed at {levels}")
            continue
        for row in samp["rows"]:
            if row["residual"] != 0:
                failures.append(f"residual {row['residual']} at j={row['j']}")
            checks = row["self_checks"]
            if checks["full_fail"] or checks["cross_fail"]:
                failures.append(f"self-check failure at j={row['j']}")
            if row["letter_valid_tested"] != int(n):
                failures.append(f"sample size at j={row['j']}")

    report = {"failures": failures, "quick": args.quick}
    (OUT / "report.json").write_text(json.dumps(report, indent=2, sort_keys=True))
    print(json.dumps(report, indent=2, sort_keys=True))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
