#!/usr/bin/env python3
"""Aggregating entry point for the saturated flat family (L597).

Runs the family's two drivers, which live with the break_ledger_rate
door's evidence (the family's home of record for its executed witnesses):

  saturated_flat_family.py --d-max 300            expect RESULT GREEN
                                                  (two mutations fire)
  independent_flat_family_control.py --d-max 400  expect CONTROL RESULT
                                                  GREEN, failure_count 0

Exit 0 iff both runs exit 0 and end GREEN. Outputs are written under this
claim's evidence/output/. Deterministic, exact integers throughout (the
drivers' own contract); a few seconds.
"""

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MATH = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
DOOR = os.path.join(os.path.dirname(MATH), "research", "spine_potential",
                    "g1_tower_kill_l527", "doors", "break_ledger_rate",
                    "evidence")
OUT = os.path.join(HERE, "output")
os.makedirs(OUT, exist_ok=True)

RUNS = [
    ("saturated_flat_family", "RESULT GREEN",
     [sys.executable, os.path.join(DOOR, "saturated_flat_family.py"),
      "--d-max", "300",
      "--output", os.path.join(OUT, "saturated_flat_family.json")]),
    ("independent_flat_family_control", "CONTROL RESULT GREEN",
     [sys.executable,
      os.path.join(DOOR, "independent_flat_family_control.py"),
      "--d-max", "400",
      "--json", os.path.join(OUT, "independent_flat_family_control.json")]),
]

failures = []
for name, green, cmd in RUNS:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    ok = proc.returncode == 0 and green in proc.stdout
    print(("PASS  " if ok else "FAIL  ") + name +
          f"  exit={proc.returncode}")
    print("      " + (proc.stdout.strip().splitlines()[-1]
                      if proc.stdout.strip() else "<no output>"))
    if not ok:
        failures.append(name)
        sys.stderr.write(proc.stdout + proc.stderr)

sys.exit(1 if failures else 0)
