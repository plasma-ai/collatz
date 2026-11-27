"""Exact certificate for L2178; uses the shared moment-closure evidence.

Run from the repository root with uv run --no-sync python at this path.
Full certificate coverage, exact integers and fractions, a few seconds.
No word-length or population-mass cutoff is used for the claimed consequence.
"""

import runpy
import sys
from pathlib import Path

ENTRY = (
    Path(__file__).resolve().parents[4]
    / 'research/g0_cycles/shared_integer_values/moment_closure/evidence/main.py'
)
sys.path.insert(0, str(ENTRY.parent))
sys.argv = [str(ENTRY), '--section', 'collision']
runpy.run_path(str(ENTRY), run_name='__main__')
