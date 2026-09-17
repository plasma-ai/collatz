#!/usr/bin/env python3
"""Evidence driver: reproduces every recorded probe/audit verdict for the
carry-flatness instrument route in a temporary copy of this directory.

Legs, in order (each verdict read back immediately after its run):
  1. lte_probe.py        -- item (ii): LTE-only two-defect reconstruction
                            (expected outcome: falsified-as-probed).
  2. twist_probe.py      -- item (iii): +/-1-twisted band automaton
                            (expected outcome: falsified-as-probed).
  3. audit_q1.py         -- independent four-leg audit of the prefix-code/
                            Hamming-tail obstruction (exhaustive g<=14;
                            expected: all audit booleans true, no refutation).
  4. audit_fixed_weight_lemma.py -- fixed-weight lemma DP audit through
                            g=200 against all_cells.tsv (expected: survived).
  5. weight_factorization.py -- the weight-divergence factorization check
                            against the Q1 DP rows (expected: ok).

Exits 0 iff every recorded verdict reproduces. Scripts write their outputs
beside themselves, so everything runs in a temp copy and this directory is
never modified.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run(tmp, args, timeout=600):
    r = subprocess.run([sys.executable] + args, cwd=tmp, capture_output=True,
                       text=True, timeout=timeout)
    return r.returncode


def verdict(tmp, name):
    return json.loads((Path(tmp) / name).read_text())


def main():
    fails = []
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        for f in HERE.iterdir():
            if f.is_file():
                shutil.copy(f, tmp / f.name)

        # 1. Item (ii): the probe exits 1 by design on falsification --
        # assert the verdict fields, never the exit code.
        run(tmp, ["lte_probe.py", "--max-g", "14", "--max-b", "12",
                  "--max-seconds", "300"])
        v = verdict(tmp, "verdict.json")
        if v.get("outcome") != "falsified-as-probed":
            fails.append("lte:outcome")
        if not v.get("stated_lte_failures"):
            fails.append("lte:stated_lte_failures")

        # 2. Item (iii): exact gauge coboundary, ratio exactly 1.
        run(tmp, ["twist_probe.py", "--max-W", "24", "--horizon", "128",
                  "--max-seconds", "180"])
        v = verdict(tmp, "verdict.json")
        if v.get("outcome") != "falsified-as-probed":
            fails.append("twist:outcome")
        if str(v.get("gap_ratio_exact")) != "1":
            fails.append("twist:gap_ratio_exact")

        # 3. Q1 independent audit (reads prefix_dp_verdict.json from the
        # archive dir, which is the temp copy itself).
        run(tmp, ["audit_q1.py", "--max-g", "14", "--max-seconds", "400",
                  "--archive", str(tmp)])
        v = verdict(tmp, "verdict.json")
        for k in ("converse_ok", "rotation_ok", "entropy_ok", "slope_match",
                  "mutation_ok"):
            if v.get(k) is not True:
                fails.append(f"q1:{k}")
        if v.get("refutation_found") is not False:
            fails.append("q1:refutation_found")
        if v.get("dp_mismatches"):
            fails.append("q1:dp_mismatches")

        # 4. Fixed-weight lemma audit (hard-guarded to its registered
        # domain g=200; cross-checks the enumerated cells).
        run(tmp, ["audit_fixed_weight_lemma.py", "--max-g", "200",
                  "--crosscheck", str(tmp / "all_cells.tsv"),
                  "--max-seconds", "300"])
        v = verdict(tmp, "lemma_verdict.json")
        for k in ("candidate_lemma_survived", "uniform_occupancy_identity",
                  "rotation_support_bound", "collision_bound",
                  "crosscheck_ok"):
            if v.get(k) is not True:
                fails.append(f"lemma:{k}")

        # 5. Weight-divergence factorization against the Q1 DP rows.
        run(tmp, ["weight_factorization.py", "--q1-verdict",
                  str(tmp / "q1_verdict.json"), "--max-seconds", "120"])
        v = verdict(tmp, "weight_factorization_verdict.json")
        if v.get("factorisation_ok") is not True:
            fails.append("factorisation:ok")

    if fails:
        print("FAIL:", fails)
        return 1
    print("OK: all five recorded verdicts reproduce")
    return 0


if __name__ == "__main__":
    sys.exit(main())
