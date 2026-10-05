"""Aggregating entry point for L587 (multi-probe shape, per docs/anatomy.md).

Runs both probes and fails if either fails:
  cover/main.py        -- the all-magnitudes cover: L372 imports, the two-step
                          identity from L372 alone, the Lemma-2 collapse
                          against directly rebuilt words, the two-shift
                          certificate at every configuration for a magnitude
                          ladder at j = 5, 7, 8, and the vacuity fact.
  mag2_census/main.py  -- the magnitude-2 exhaustive census at j = 3..8
                          (canonical and redundant presentations, direct raw
                          controls at j = 3..6, the j = 3 formal
                          counterexample, and the twin/loophole fixtures) --
                          the exact-scan leg the claim's j in {3, 4, 6}
                          mu = 2 clause rests on.

Deterministic, standard library only. Expected runtime: some minutes
(each probe documents its own). Exit 0 = both probes green.
"""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

rc = 0
for probe in ("cover", "mag2_census"):
    print(f"== probe: {probe} ==", flush=True)
    r = subprocess.run([sys.executable, str(HERE / probe / "main.py")])
    if r.returncode != 0:
        print(f"PROBE FAILED: {probe} (exit {r.returncode})")
        rc = 1
print("ALL PROBES GREEN" if rc == 0 else "PROBE FAILURES PRESENT")
sys.exit(rc)
