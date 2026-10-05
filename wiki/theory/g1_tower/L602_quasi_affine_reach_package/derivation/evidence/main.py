#!/usr/bin/env python3
"""Aggregating entry point for the q-ladder reach-boundary evidence.

Runs the seven drivers beside this file (eight runs) and fails unless
every process exits 0 AND its output file's closing status line is the
driver's own all-green line:

  qreach_check.py       -- the collapse identity, the two exhibited
                           families' DIV*/H1/threshold legs, and the
                           mutation controls, at 768- and then
                           1024-bit 2-adic precision (two runs);
  threshold_chart.py    -- the exact VW threshold chart: rational
                           enclosures for Gamma(ell,0) and theta_ell,
                           the integer certificates, the ell=6 wall
                           instance;
  reach_cell.py         -- Lemmas A-C and Theorem R checked at every
                           anchor of 407 schedules (400 blocks each),
                           R.2 against the raw H1 definition, L577(A)
                           re-verified, six mutation controls;
  div_negative.py       -- R.1's negative direction: the exact carry
                           recursion on denominator- vs
                           numerator-dominant schedules;
  no_cancellation_proof.py -- the no-cancellation theorem's two
                           structural steps swept over K <= 3, slopes
                           0..3, intercepts 1..3 (2,958,876 schedules;
                           0 violations, 0 vanishing orbits);
  resolve_reach_verify.py  -- the independent census implementation:
                           (3246, 219, 3027, 1464) with the per-K
                           split, the exact rho-window enclosures, the
                           lex-tie closure (380 schedules), and the
                           presentation-doubling probe;
  audit_k4_reach.py     -- the fourth independent audit: Lemmas A-C, Theorem
                           R, and the no-cancellation aggregation
                           re-implemented independently on fresh K=4
                           ground (260 schedules, 145,600 anchors).

Each run writes its full text output under output/ (git-excluded);
this entry point re-reads each file and asserts its closing line.
Exit 0 = green.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

PASS = "CHECKS=all stated checks passed"
LEGS = [
    ("qreach_check.py", ["--prec", "768"], "qreach_768.txt",
     PASS + "; infinite claims remain candidate proofs"),
    ("qreach_check.py", ["--prec", "1024"], "qreach_1024.txt",
     PASS + "; infinite claims remain candidate proofs"),
    ("threshold_chart.py", [], "threshold_chart.txt",
     "CHECKS=exact interval and certificate checks passed"),
    ("reach_cell.py", ["--trials", "400", "--blocks", "400"],
     "reach_cell.txt", PASS),
    ("div_negative.py", [], "div_negative.txt", PASS),
    ("no_cancellation_proof.py",
     ["--kmax", "3", "--slope", "3", "--intercept", "3"],
     "no_cancellation_proof.txt", PASS),
    ("resolve_reach_verify.py", [], "resolve_reach_verify.txt", PASS),
    ("audit_k4_reach.py", [], "audit_k4_reach.txt",
     "K4 AUDIT RESULT: GREEN"),
]


def main() -> int:
    out = HERE / "output"
    out.mkdir(exist_ok=True)
    for script, extra, name, closing in LEGS:
        dest = out / name
        cmd = [sys.executable, str(HERE / script), *extra,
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
    print("all seven drivers green (eight runs, closing lines verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
