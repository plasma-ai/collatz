#!/usr/bin/env python3
"""Machine leg for the negation-conjugacy discharge and the twin-blindness rows.

The program has one home, the dissipative_skew_product_frame lead's
`evidence/main.py` under research/spine_potential/no_divergent_orbit_l529; this
wrapper runs it with the same arguments and exits with its exit code.  Pass
`--output` to place the results JSON; the default lands under that lead's
`evidence/output/`.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HOME = (
    Path(__file__).resolve().parents[6]
    / "spine_potential/no_divergent_orbit_l529/leads/dissipative_skew_product_frame/evidence/main.py"
)

if __name__ == "__main__":
    raise SystemExit(subprocess.run([sys.executable, str(HOME), *sys.argv[1:]]).returncode)
