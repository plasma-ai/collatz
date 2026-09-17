#!/usr/bin/env python3
"""Entry point for the collapse no-cancellation evidence (L603).

Runs no_cancellation_proof.py from its one home, the source lead's
evidence
(collatz/theory/g1_tower/L602_quasi_affine_reach_package/derivation/evidence/),
by relative path, and fails unless the process exits 0 AND its output
file's closing
status line is the driver's own all-green line (the driver computes
that line from its own sweep counters and prints the violation form
otherwise): the theorem's two structural steps and the
aggregated-orbit nonvanishing swept exhaustively over K <= 3, slopes
0..3, intercepts 1..3 — 2,958,876 schedules.

The run writes its full text output under output/ (git-excluded);
this entry point re-reads it and asserts the closing line. Expected
runtime: a few minutes. Exit 0 = green.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DRIVERS = (
    HERE.parents[1]
    / "L602_quasi_affine_reach_package"
    / "derivation"
    / "evidence"
)

LEGS = [
    ("no_cancellation_proof.py",
     ["--kmax", "3", "--slope", "3", "--intercept", "3"],
     "no_cancellation_proof.txt", "CHECKS=all stated checks passed"),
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
    print("no-cancellation sweep green (closing line verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
