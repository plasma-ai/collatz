"""Evidence entry point for L574 (the corner unit-interval certificate).

Runs the two legs in sequence and exits 0 iff both do:

  util/theorem_g.py  -- Theorem G: certified T sandwich, the 25 base floors,
                        the threshold staircase, saturation by exact identity,
                        the exhaustive small-cell falsehood control (2,014,585
                        words, 0 false kills), subsumption of the SC tail, and
                        the coverage lower bound (24 checks).
  util/depth2.py     -- Corollary G2: the 10,395-pair outer box, every base
                        decided off Z, exact 9,654/741 live/nonlive tested
                        partition, and the (28,400) regression witness.

Standard library only; exact arithmetic in every load-bearing comparison.
"""

import argparse
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

parser = argparse.ArgumentParser()
parser.add_argument(
    "--out-dir",
    type=Path,
    default=HERE / "output",
    help="directory for regenerated depth-2 census artifacts",
)
args = parser.parse_args()

for leg in ("theorem_g.py", "depth2.py"):
    print(f"==== running util/{leg}", flush=True)
    command = [sys.executable, str(HERE / "util" / leg)]
    if leg == "depth2.py":
        command.extend(["--out-dir", str(args.out_dir)])
    result = subprocess.run(command)
    if result.returncode != 0:
        print(f"FAIL  util/{leg} exited {result.returncode}")
        sys.exit(1)

print("L574 EVIDENCE: ALL LEGS PASS")
