"""Obstruction certificates for the dead forced_window_reduction route.

Runs the three certificate legs, in dependency order:

  util/verify_indep.py    -- the dictionary legs (D1/D2/D3), the natural-scale
                             vacuity certificate (D4: 3^tau < 2^j for every
                             short run, and the maximal-beta form), the
                             run-count sharpening (D8), and the whole-prefix
                             lift's clauses (D7/D7b).
  util/c1_c4_checks.py    -- anchor coincidence (C1: window minima sit at the
                             anchor and equal the orbit datum; the refuting
                             family is populated by convergent orbits), the
                             L260(T3) identification (C2), bracket closure
                             (C3), and uniform smallness / no multiplicity
                             lever (C4).
  util/probe_reanchor.py  -- the realizability obstruction (C5: 19/19 windows
                             at orbit-realized positions falsify the needed
                             bound; unrealized windows fail at k = 0).

Exact integer arithmetic, stdlib only, deterministic (seeded where sampled).
Exit 0 = green = every obstruction certificate holds. Expected runtime: a few
minutes.
"""

import subprocess
import sys
from pathlib import Path

UTIL = Path(__file__).resolve().parent / "util"
LEGS = ["verify_indep.py", "c1_c4_checks.py", "probe_reanchor.py"]


def main() -> int:
    failures = []
    for leg in LEGS:
        print(f"==== running {leg} ====", flush=True)
        result = subprocess.run([sys.executable, str(UTIL / leg)])
        if result.returncode != 0:
            failures.append(leg)
    if failures:
        print(f"FAILED legs: {', '.join(failures)}")
        return 1
    print("all obstruction certificates hold")
    return 0


if __name__ == "__main__":
    sys.exit(main())
