"""Evidence entry point for L575 (the corner deviation-gap fence).

Runs two independently written cap legs and the maintained first-deviation
cap check. It requires an unoptimized interpreter and exits 0 iff all three
legs pass:

  util/gap_bound.py        -- the fence: letter/run laws brute-forced, the
                              repaired conditional cell identity and its
                              predecessor regression witness,
                              exact closed-form caps (s_2 <= 114 for t <= 26,
                              s_2 <= 190 always, band [150,190] needs
                              s_1 >= 49, comb spacing h <= 138), and the
                              vacuity verdicts on Theorem G and M92+-SC's
                              tail (15 checks).
  util/independent_caps.py -- a second verifier sharing no code with the
                              first: pure integer arithmetic (no Fraction,
                              no float), the same caps re-derived from the
                              exact first-carry identity, plus the witness
                              that the superseded iterated formula is NOT an
                              element upper bound (13 checks).

  first_deviation_cap/main.py -- the maintained corner-window check for the
                                 sharpened first-deviation cap.

The aggregate refuses optimized Python and removes PYTHONOPTIMIZE from
child environments to keep the first-deviation leg's bare assertions active.

Expected runtime: a few seconds. Standard library only.
"""

import os
import subprocess
import sys
from pathlib import Path

if sys.flags.optimize:
    raise SystemExit("L575 evidence requires an unoptimized Python interpreter")

child_env = os.environ.copy()
child_env.pop("PYTHONOPTIMIZE", None)

HERE = Path(__file__).resolve().parent

for leg in (
    "util/gap_bound.py",
    "util/independent_caps.py",
    "first_deviation_cap/main.py",
):
    print(f"==== running {leg}", flush=True)
    result = subprocess.run([sys.executable, str(HERE / leg)], env=child_env)
    if result.returncode != 0:
        print(f"FAIL  {leg} exited {result.returncode}")
        sys.exit(1)

print("L575 EVIDENCE: ALL LEGS PASS")
