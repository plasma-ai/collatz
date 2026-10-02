#!/usr/bin/env python3
# evidence: full
"""Evidence for the defect_word_supply_classification obstruction (dead lead).

Runs the four certification legs (util/), each deterministic and
Python-stdlib-only, with side outputs confined to a temporary directory;
every number is printed, exit 0 iff every leg's internal consistency
checks pass.  Coverage and occupancy are printed, never gated: the
OBSTRUCTION is what this evidence supports.

  leg 1  util/vacuity_control.py      -- independent rebuild of the A,K <= 12
         census (144/136/1126/317/27, first witness m=35 at D=18659, I=18)
         plus the vacuity measurement and null control at the 27
         witness-bearing conductors: pooled depth-<=3 supply occupies ALL
         <2,3>-cosets at 27/27; small targets covered 888/888; NON-target
         minima covered 1097/1097 at the identical rate.
  leg 2  util/rung_domain_probe.py    -- L568's recursive domain, exact O(D)
         <2>-coset partition at the rungs with D < 1e7: pooled supply
         surjective at depth 0, 0, 1, 1 -- the predicate discriminates
         nothing at the testable rungs either.
  leg 3  util/certified_surjectivity.py -- discrete-log certification at
         (19,12), (27,17), (46,29), (65,41), (84,53): surjective at depth
         1, 1, 2, 2, 1; I reconfirmed = 4, 4, 48, 112, 32.
  leg 4  util/certified_surjectivity_149_94.py -- the deepest rung:
         D = 2^149 - 3^94 = 7^3 * 30809 * 1765553 * 1009273943 *
         353617911534038093791 (not squarefree), I = 1920, occupancy
         curve 4 -> 536 -> 1920/1920: surjective at depth 2.

Runtime: several minutes (the O(D) partition at D = 5,077,565 and the
discrete-log legs dominate).
"""

import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run(name, extra):
    cmd = [sys.executable, str(HERE / "util" / name)] + extra
    print(f"== {name} ==", flush=True)
    proc = subprocess.run(cmd, text=True, capture_output=True)
    sys.stdout.write(proc.stdout)
    if proc.returncode != 0:
        sys.stderr.write(proc.stderr)
        print(f"LEG FAILED: {name} exit {proc.returncode}")
    return proc.returncode


def main():
    fails = 0
    with tempfile.TemporaryDirectory() as td:
        fails += run("vacuity_control.py", ["--out", f"{td}/vacuity.json"])
        fails += run("rung_domain_probe.py", ["--out", f"{td}/rungs.json"])
    fails += run("certified_surjectivity.py", [])
    fails += run("certified_surjectivity_149_94.py", [])
    print(f"legs failed: {fails}/4")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
