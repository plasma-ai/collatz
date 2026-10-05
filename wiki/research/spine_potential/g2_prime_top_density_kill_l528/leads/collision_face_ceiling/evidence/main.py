#!/usr/bin/env python3
"""Green gate for the collision_face_ceiling lead: runs the seven
drivers with pinned arguments and requires each one's printed verdict
line; exit 0 = green.

Every driver that writes a report takes its output path as an argument
and is pointed at a fresh temporary directory outside evidence/
(committed outputs carry zero evidentiary weight, and nothing may write
into evidence/ at run time); every driver also runs with that directory
as its working directory. collapse_check.py, tm_optimum_check.py and
tm_complexity.py exit 0 unconditionally, so their verdicts are
content-determined: the wrapper requires their printed zero-mismatch,
factor-equality and complexity-count lines.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(tempfile.mkdtemp(prefix="collision_face_ceiling_"))

LEGS = [
    (["collapse_check.py"],
     ["trials=2000  mismatches=0",
      "exact identity (3/4)/((3/4)log2 3 - 1) == 3/(3log2 3 - 4): True",
      "PASS collapse_check"]),
    (["ceiling_driver.py", str(OUT / "ceiling_report.json")],
     ["PASS ceiling_driver"]),
    (["tm_optimum_check.py"],
     ["2^35 = 34359738368 > 3^15 = 14348907: True",
      "PASS tm_optimum_check"]),
    (["tm_complexity.py"],
     ["kappa_* = 3.9741021",
      "4096     12286",
      "known classical bound"]),
    (["independent_check.py"],
     ["divides=True",
      "PASS independent_check"]),
    (["resolve_check.py", str(OUT / "resolve_check_report.json")],
     ["PASS A:", "PASS B:",
      "PASS C: collapse identity, 500/500 exact pair equalities, "
      "mutation detected 422/422",
      "PASS D: conversion inequality, 96 (word,N) windows",
      "PASS E:", "PASS F:", "PASS resolve_check"]),
    (["q2_repeat_excess.py", str(OUT / "q2_repeat_excess_report.json")],
     ["PASS repeat-excess: 12 contexts, 18 divisibility checks"]),
]

fails = 0
for cmd, needles in LEGS:
    r = subprocess.run([sys.executable, "-B", str(HERE / cmd[0])] + cmd[1:],
                       cwd=OUT, capture_output=True, text=True)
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
