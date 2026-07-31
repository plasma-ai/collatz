#!/usr/bin/env python3
"""Anchor-barrier probe: the ESS window mechanism reaches initial anchors only.

Three exit-determining legs, run in sequence (see each for its statement):

1. ``util/subgroup_enumeration.py`` — exact enumeration of <2,3> mod D at
   every enumerable rung (K <= 17): the unbounded-anchor minimum
   representative is 1,1,1,1,13 while bits(D) grows 3 -> 23.
2. ``util/bsgs_hit.py`` — an explicit exhibit at K = 29 (41-bit conductor):
   13*D' == 2^1741951129 (mod D), self-verified by direct exponentiation.
3. ``util/index_table.py`` — the structural reason, exactly: <2> has index
   at most 112 in (Z/D)* at every spine rung with K <= 53, while phi(D)
   grows from 4 to 3.67e22.

Together: the unbounded-anchor minimum does not grow with the conductor, so
the route's finiteness conclusion is a statement about initial-anchor
windows and about nothing else.  Expected runtime: under three minutes,
dominated by the BSGS leg.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEGS = (
    "subgroup_enumeration.py",
    "bsgs_hit.py",
    "index_table.py",
)


def main() -> int:
    for leg in LEGS:
        proc = subprocess.run([sys.executable, str(HERE / "util" / leg)], check=False)
        if proc.returncode:
            print(f"ANCHOR BARRIER PROBE FAIL: {leg} exited {proc.returncode}",
                  file=sys.stderr)
            return proc.returncode
    print(
        "ANCHOR BARRIER PROBE PASS: enumeration (K<=17), BSGS exhibit (K=29), "
        "and exact index table (K<=53) all confirm the unbounded-anchor "
        "minimum does not grow with the conductor; the initial anchor is "
        "load-bearing."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
