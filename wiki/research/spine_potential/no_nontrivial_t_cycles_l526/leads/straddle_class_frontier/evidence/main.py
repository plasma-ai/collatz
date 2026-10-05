"""Aggregating entry point (multi-probe shape, per docs/anatomy.md Evidence).

Runs both probes and fails if either fails:
  census/main.py      -- the r = 2 one-shift-cover census: class populations
                         (in_window / all_small / all_large / straddle) and
                         closure rates at j = 5, 6, 7; every fired certificate
                         asserted sound; bounded direct cross-check.
  seam_count/main.py  -- the r + 1 monomial law (r moved seams give exactly
                         r + 1 collapse monomials) and the letter-validity
                         census at uniform per-seam magnitudes.

Deterministic, standard library only. Expected runtime: a few minutes
(the census's j = 7 pass dominates). Exit 0 = both probes green.
"""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

rc = 0
for probe in ("census", "seam_count"):
    print(f"== probe: {probe} ==", flush=True)
    r = subprocess.run([sys.executable, str(HERE / probe / "main.py")])
    if r.returncode != 0:
        print(f"PROBE FAILED: {probe} (exit {r.returncode})")
        rc = 1
print("ALL PROBES GREEN" if rc == 0 else "PROBE FAILURES PRESENT")
sys.exit(rc)
