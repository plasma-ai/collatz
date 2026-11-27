"""Run the complete exact block-constant and Farey certificate for L11061.

Uses the retained circuit-control owner; gmpy2 and repository tooling,
under one minute and 1 GiB, no writes. Mathematical scope is in _proof.md.
"""

import subprocess
import sys
from pathlib import Path

from tools import evidence_parser

evidence_parser(__doc__, quick=False).parse_args()
root = Path(__file__).resolve().parents[5]
entry = root / "wiki/research/g0_cycles/full_u_weighted_selection/evidence/circuit_controls/main.py"
raise SystemExit(subprocess.run([sys.executable, "-O", str(entry)], check=False).returncode)
