#!/usr/bin/env python3
"""Aggregating entry point for the non-increasing-bank trio (L598).

Runs the trio's two controls, beside this file, at their documented
domains:

  nonincreasing_bank_exclusion_control.py --m-max 2000 --g-max 64
      --d-max 400 --seed-max 100000
      expect EXCLUSION CONTROL RESULT GREEN, failure_count 0
  nbtq_control.py --m-max 2000 --g-max 64 --d-max 400 --seed-max 100000
      --json output/nbtq_control.json
      expect NBTQ CONTROL RESULT GREEN, failure_count 0

Exit 0 iff both runs exit 0 and end GREEN. Exact integers throughout
(the controls' own contract, no floats in any verdict); a few minutes.
"""

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
os.makedirs(OUT, exist_ok=True)

DOMAIN = ["--m-max", "2000", "--g-max", "64", "--d-max", "400",
          "--seed-max", "100000"]
RUNS = [
    ("nonincreasing_bank_exclusion_control", "EXCLUSION CONTROL RESULT GREEN",
     [sys.executable,
      os.path.join(HERE, "nonincreasing_bank_exclusion_control.py")]
     + DOMAIN),
    ("nbtq_control", "NBTQ CONTROL RESULT GREEN",
     [sys.executable, os.path.join(HERE, "nbtq_control.py")] + DOMAIN
     + ["--json", os.path.join(OUT, "nbtq_control.json")]),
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
