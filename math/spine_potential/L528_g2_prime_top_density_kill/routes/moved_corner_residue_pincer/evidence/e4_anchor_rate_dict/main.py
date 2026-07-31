#!/usr/bin/env python3
"""Exit-determining gate for the e4_anchor_rate_dict leg.

Runs the bounded battery (about half a minute total, stdlib only,
exact integer/Fraction arithmetic throughout):

  1. rv_dict.py                 -- the independent DICT sweep from the
     statements alone (2,372,088 checks: D1-D5, orbit realization,
     brute minimality, edge cases E1-E6, c-range, teeth);
  2. anchor_rate_composition.py -- the producer driver (7,172 separator
     + 179 band prefixes, c-range certificates, the individual-code
     complexity dictionary), JSON verdict to output/;
  3. validate_anchor_rate_composition.py -- the second implementation
     reading that verdict (author-side cross-check, not an independent
     tier);
  4. cv_periodic_cert.py        -- the finite N9 certificate walks;
  5. rv_sep_periodic.py         -- Theorem P on the periodic separator
     words (the three joint-period-unwalkable words decided COVERED);
  6. rv_periodic_t.py 14        -- the Theorem P certificate sweep at
     per-period clock N <= 14 (the gate bound; the full recorded sweep
     is `python3 rv_periodic_t.py 18`, about three minutes: 15,812
     words, 8 INT / 11,106 COVERED / 4,698 DIGIT / 0 NONE / 0 SKIP).

Exit 0 iff every stage exits 0.  Runnable from anywhere: every path
resolves beside this file, and bulk output lands in ./output/.
"""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "output"

STAGES = [
    ("rv_dict", ["rv_dict.py"]),
    ("anchor_rate_composition",
     ["anchor_rate_composition.py",
      "--output", str(OUTPUT / "anchor_rate_composition.json")]),
    ("validate_anchor_rate_composition",
     ["validate_anchor_rate_composition.py",
      "--input", str(OUTPUT / "anchor_rate_composition.json"),
      "--output", str(OUTPUT / "anchor_rate_composition_validation.txt")]),
    ("cv_periodic_cert", ["cv_periodic_cert.py"]),
    ("rv_sep_periodic", ["rv_sep_periodic.py"]),
    ("rv_periodic_t (gate clock 14)", ["rv_periodic_t.py", "14"]),
]


def main() -> int:
    OUTPUT.mkdir(exist_ok=True)
    for name, args in STAGES:
        print(f"== {name} ==", flush=True)
        cmd = [sys.executable, str(HERE / args[0])] + args[1:]
        if subprocess.run(cmd, cwd=HERE).returncode != 0:
            print(f"FAIL e4_anchor_rate_dict: stage {name}")
            return 1
    print("PASS e4_anchor_rate_dict: rv_dict sweep, the attack pair,"
          " cv_periodic_cert, rv_sep_periodic, and the Theorem P sweep"
          " at gate clock 14 -- all green.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
