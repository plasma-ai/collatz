#!/usr/bin/env python3
"""Evidence entry point for the structured_strata_closure route.

Runs the route's four exact stdlib probes and fails if any departs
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
  util/rung_local_epsilon_sweep.py
                                  the rung-local epsilon lemma's finite
                                  record: enumerates the full mediant
                                  chain for log2(3) with K <= 20000 by
                                  integer power comparisons (42 cells,
                                  38 eligible consecutive pairs with
                                  D_{k-1} >= 3), and on every eligible
                                  pair checks rho_k >= beta_k + 1, both
                                  Evertse-Ferretti threshold gates, the
                                  anchor-height coverage comparison,
                                  eps_k >= 1/3, the chain minimum
                                  561/1600 rounding to the recorded
                                  0.3506, the pinned transport spine's
                                  minimum exactly 1/3, and the
                                  factorwise C(eps_k) < C(1/5)
                                  comparison.  Expected status: PASS.
  util/rung_local_epsilon_independent_verify.py
                                  mechanism-independent audit: rebuilds
                                  the bounded chain by exact
                                  Stern-Brocot mediants from
                                  1/1 < log2(3) < 2/1 (no code shared
                                  with the sweep), matches all 42
                                  coordinates, and re-checks every
                                  eligible pair and the exact minimum
                                  against the sweep's table.  Expected
                                  status: PASS.

The four-line threshold derivation and its quantifier audit live at
rung_local_epsilon_PROOF_AUDIT.md beside this driver; the derivation is algebraic
for arbitrary odd D, D_prev >= 3, while the epsilon floor and constant
comparison are finite-record facts pinned by the sweep.

Exit 0 = all probes reproduce their recorded verdicts.  Deterministic;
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

    print("== probe: rung_local_epsilon_sweep")
    sys.stdout.flush()
    rc = subprocess.run(
        [sys.executable, HERE / "util" / "rung_local_epsilon_sweep.py",
         "--max-k", "20000", "--expect-chain-cells", "42",
         "--output", out / "rung_local_epsilon.json"],
        cwd=HERE,
    ).returncode
    if rc != 0:
        print(f"== probe rung_local_epsilon_sweep: FAIL (exit {rc})")
        ok = False
    else:
        ok &= check_status("rung_local_epsilon_sweep",
                           out / "rung_local_epsilon.json", "PASS")

    print("== probe: rung_local_epsilon_independent_verify")
    sys.stdout.flush()
    rc = subprocess.run(
        [sys.executable,
         HERE / "util" / "rung_local_epsilon_independent_verify.py",
         "--max-k", "20000",
         "--results", out / "rung_local_epsilon.json",
         "--output", out / "rung_local_epsilon_independent.json"],
        cwd=HERE,
    ).returncode
    if rc != 0:
        print("== probe rung_local_epsilon_independent_verify: "
              f"FAIL (exit {rc})")
        ok = False
    else:
        ok &= check_status("rung_local_epsilon_independent_verify",
                           out / "rung_local_epsilon_independent.json",
                           "PASS")

    print("structured_strata_closure evidence: "
          f"{'ALL PROBES AS RECORDED' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
