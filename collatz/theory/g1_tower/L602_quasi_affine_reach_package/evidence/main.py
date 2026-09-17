#!/usr/bin/env python3
"""Aggregating entry point for the quasi-affine reach package (L602).

Runs four of the derivation package's drivers, by relative path from
their one home
(collatz/theory/g1_tower/L602_quasi_affine_reach_package/derivation/evidence/),
and fails unless every process exits 0 AND its output file's closing
status line is the driver's own all-green line (each driver computes
that line from its own checks and prints the failure form otherwise):

  reach_cell.py         -- Lemmas A-C and Theorem R checked at every
                           anchor of 407 schedules (400 blocks each),
                           R.2 against the raw H1 definition, L577(A)
                           re-verified, the exact rho-window
                           enclosures, six mutation controls;
  threshold_chart.py    -- the exact VW threshold chart: rational
                           enclosures for Gamma(ell,0) and theta_ell
                           (ell = 1..12), the integer certificates;
  resolve_reach_verify.py  -- the independent census implementation:
                           (3246, 219, 3027, 1464) with the per-K
                           split, the exact rho-window enclosures, the
                           lex-tie closure (380 schedules), and the
                           presentation-doubling probe;
  audit_k4_reach.py     -- Lemmas A-C, Theorem R, and the
                           no-cancellation aggregation re-implemented
                           independently on fresh K=4 ground (260
                           schedules, 145,600 anchors).

Each run writes its full text output under output/ (git-excluded);
this entry point re-reads each file and asserts its closing line.
Expected runtime: a few minutes. Exit 0 = green.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DRIVERS = HERE.parent / "derivation" / "evidence"

PASS = "CHECKS=all stated checks passed"
LEGS = [
    ("reach_cell.py", ["--trials", "400", "--blocks", "400"],
     "reach_cell.txt", PASS),
    ("threshold_chart.py", [], "threshold_chart.txt",
     "CHECKS=exact interval and certificate checks passed"),
    ("resolve_reach_verify.py", [], "resolve_reach_verify.txt", PASS),
    ("audit_k4_reach.py", [], "audit_k4_reach.txt",
     "K4 AUDIT RESULT: GREEN"),
]


def main() -> int:
    out = HERE / "output"
    out.mkdir(exist_ok=True)
    for script, extra, name, closing in LEGS:
        dest = out / name
        cmd = [sys.executable, str(DRIVERS / script), *extra,
               "--output", str(dest)]
        print(f"== {script} {' '.join(extra)}".rstrip(), flush=True)
        rc = subprocess.run(cmd, stdout=subprocess.DEVNULL).returncode
        if rc != 0:
            print(f"FAIL: {script} exited {rc}", file=sys.stderr)
            return 1
        last = dest.read_text().rstrip("\n").splitlines()[-1]
        if last != closing:
            print(f"FAIL: {script} closing line {last!r} != {closing!r}",
                  file=sys.stderr)
            return 1
        print(f"ok: {script} -> {name} ({last})")
    print("all four drivers green (closing lines verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
