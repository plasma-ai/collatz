#!/usr/bin/env python3
"""Green gate for the band_to_digit_transfer lead: runs the core legs of
all four independent implementations with pinned arguments and requires
each one's printed verdict line; exit 0 = green.

Standalone heavier legs (run from this folder, stdlib only):
  independent_verify.py, converge_attack.py (second implementation + CV1/CV2),
  r2_dictionary.py, r3_criterion_stress.py (~3 min, adaptive stress),
  r4_diagonal.py, independent_audit.py (audits the primary result JSONs),
  stretch_obstructions.py, explore_twin_cycles.py.
cv3_branch_escape.py exits 1 BY DESIGN (the recorded failed construction —
its firing mutation is the evidence); it is never part of the green gate.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)

LEGS = [
    (["digit_extraction.py", "--output", "output/digit_extraction.json"],
     ["PASS digit extraction", "PASS exact tail valuation"]),
    (["zero_run_coset.py", "--max-modulus", "255",
      "--output", "output/zero_run_coset.json"],
     ["PASS"]),
    (["quantitative_criterion.py", "--max-modulus", "95", "--max-h", "11",
      "--output", "output/quantitative_criterion.json"],
     ["PASS"]),
    (["spec_controls.py", "--spec", "TRANSFER_SPEC.md",
      "--output", "output/spec_controls.json"],
     ["PASS"]),
    (["diagonal_escape.py", "--stages", "120",
      "--output", "output/diagonal_escape.json"],
     ["PASS"]),
    (["cv4_parity_criterion.py"],
     ["CV4 PASS closed form", "CV4 PASS necessity", "CV4 PASS mutation"]),
    (["r1_digit_extraction.py"],
     ["RESULT ALL PASS"]),
    (["review_audit.py"],
     ["REVIEW-AUDIT PASS"]),
]

fails = 0
for cmd, needles in LEGS:
    r = subprocess.run([sys.executable] + cmd, cwd=HERE,
                       capture_output=True, text=True)
    text = r.stdout + r.stderr
    missing = [n for n in needles if n not in text]
    if r.returncode != 0 or missing:
        fails += 1
        print(f"FAIL {cmd[0]}: exit {r.returncode}, missing {missing}")
        print(text[-2000:])
    else:
        print(f"ok   {cmd[0]}")

print("EVIDENCE", "PASS" if fails == 0 else f"FAIL ({fails})")
sys.exit(0 if fails == 0 else 1)
