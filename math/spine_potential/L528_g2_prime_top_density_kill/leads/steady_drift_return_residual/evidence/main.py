#!/usr/bin/env python3
"""Green gate for the steady_drift_return_residual lead: runs the five
drivers with pinned arguments and requires each one's printed verdict
line; exit 0 = green.

Every driver writes its JSON report into a fresh temporary directory
outside evidence/ (committed outputs carry zero evidentiary weight, and
nothing may write into evidence/ at run time); the drivers are also run
with that directory as their working directory. nw_zero_run_law.py and
nw_run_calculus.py exit 0 unconditionally, so their verdicts are
content-determined: the wrapper requires their printed zero-mismatch
lines.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(tempfile.mkdtemp(prefix="steady_drift_return_residual_"))

LEGS = [
    (["p5_steady_drift_return.py", "--max-blocks", "18",
      "--seed-limit", "1048576",
      "--output", str(OUT / "p5_steady_drift_return.json")],
     ["P5 DRIVER PASS"]),
    (["p5_zero_run_counterfamily.py", "--max-r", "64", "--full-r", "6",
      "--output", str(OUT / "p5_zero_run_counterfamily.json")],
     ["P5 ZERO-RUN FAMILY PASS", "mutations detected: 64/64"]),
    (["nw_zero_run_law.py", "--kmax", "18",
      "--output", str(OUT / "nw_zero_run_law.json")],
     ["49999 terminals tested, 0 mismatches",
      "all: True",
      "least J for run r: {1: 3, 2: 31, 3: 255}"]),
    (["nw_run_calculus.py", "--samples", "200000",
      "--output", str(OUT / "nw_run_calculus.json")],
     ["depth-2 49999 z tested, 0 mismatches",
      "depth-3 24999 tested, 0 mismatches",
      "random large 8000 tested, 0 mismatches"]),
    (["r10_triadic_memory.py", "--words", "400", "--length", "24",
      "--mmax", "8", "--output", str(OUT / "r10_triadic_memory.json")],
     ["0 mismatches; mutation detected 400/400", "R10 PASS"]),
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
