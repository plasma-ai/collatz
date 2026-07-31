#!/usr/bin/env python3
"""Evidence entry point for the structured_strata_closure route.

Runs the route's two exact stdlib probes and fails if either departs
from its recorded verdict:

  util/strata_quotient.py         the finite class/run/head quotient on
                                  the bounded domain: all unit cosets at
                                  (5,3), (8,5), (19,12) -- 6 cosets,
                                  6,836 orbit states.  For every
                                  smooth-cofactor odd head it verifies
                                  the exact lift equation, every no-wrap
                                  scaled pair, consecutive positions
                                  i+t, the unique odd initial head, and
                                  the first wrap's cofactor change
                                  2m -> 2m+1 leaving the class; K1
                                  (within-period orbit injectivity and
                                  unique value-position pins), K2 (the
                                  exact reduced-height identity
                                  H(1-2^{-Delta}) = 2^Delta for
                                  1 <= Delta <= 128), K3 (the exact
                                  Fraction identity b/D - m/2^i =
                                  y/(D 2^i) at all states, primitive
                                  numerator at odd states).  Expected
                                  status: PASS -- six smooth-cofactor
                                  classes, each exactly one maximal
                                  doubling block with exactly one
                                  run-closing odd head.
  util/height_threshold_check.py  exact power comparisons verifying that
                                  the anchor-relative Zone-II radius
                                  clears the dimension-2 quantitative
                                  Subspace inequality's small-form and
                                  Evertse-Ferretti large-height
                                  thresholds (epsilon = 1/5 specializes
                                  the threshold to max(D^{1/9}, 2^10))
                                  on every recorded target spine cell
                                  (19,12) through (149,94).  Expected
                                  status: PASS.

Exit 0 = both probes reproduce their recorded verdicts.  Deterministic;
exact integers and Fractions throughout; no floating-point value decides
any verdict.  Expected runtime: under 2 minutes.  Machine tables are
written under output/.
"""

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check_status(label, path, expected_status):
    status = json.loads(path.read_text())["status"]
    ok = status == expected_status
    print(f"== probe {label}: status {status} "
          f"({'as recorded' if ok else f'EXPECTED {expected_status}'})")
    return ok


def main():
    out = HERE / "output"
    out.mkdir(exist_ok=True)
    ok = True

    print("== probe: strata_quotient")
    sys.stdout.flush()
    rc = subprocess.run(
        [sys.executable, HERE / "util" / "strata_quotient.py",
         "--output", out / "strata_quotient.json"],
        cwd=HERE,
    ).returncode
    if rc != 0:
        print(f"== probe strata_quotient: FAIL (exit {rc})")
        ok = False
    else:
        ok &= check_status("strata_quotient",
                           out / "strata_quotient.json", "PASS")

    print("== probe: height_threshold_check")
    sys.stdout.flush()
    rc = subprocess.run(
        [sys.executable, HERE / "util" / "height_threshold_check.py"],
        cwd=HERE,
    ).returncode
    if rc != 0:
        print(f"== probe height_threshold_check: FAIL (exit {rc})")
        ok = False
    else:
        # The probe writes its table beside itself; output/ owns run
        # products, so relocate before reading the verdict.
        produced = HERE / "util" / "height_threshold_results.json"
        target = out / "height_threshold.json"
        produced.replace(target)
        ok &= check_status("height_threshold_check", target, "PASS")

    print("structured_strata_closure evidence: "
          f"{'ALL PROBES AS RECORDED' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
