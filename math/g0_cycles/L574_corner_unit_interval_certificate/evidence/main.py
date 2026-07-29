"""Evidence entry point for L574 (the corner unit-interval certificate).

Runs the two legs in sequence and exits 0 iff both do:

  util/theorem_g.py  -- Theorem G: certified T sandwich, the 25 base floors,
                        the threshold staircase, saturation by exact identity,
                        the exhaustive small-cell falsehood control (2,014,585
                        words, 0 false kills), subsumption of the SC tail, and
                        the coverage lower bound (25 checks).
  util/depth2.py     -- Corollary G2: the complete depth-2 census (10,395 live
                        pairs, all decided off Z, worst distance 1.047e-4).

Standard library only; exact arithmetic in every load-bearing comparison.
"""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

for leg in ("theorem_g.py", "depth2.py"):
    print(f"==== running util/{leg}", flush=True)
    result = subprocess.run([sys.executable, str(HERE / "util" / leg)])
    if result.returncode != 0:
        print(f"FAIL  util/{leg} exited {result.returncode}")
        sys.exit(1)

print("L574 EVIDENCE: ALL LEGS PASS")
