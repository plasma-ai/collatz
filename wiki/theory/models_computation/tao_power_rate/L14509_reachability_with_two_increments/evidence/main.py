"""Verify the integer inequalities for random increments.

From the root run
nice -n 19 uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14509_reachability_with_two_increments/evidence/main.py

The calculation in paper/checks/increments.py checks the 505
residues, their allowed moves, an offset bound, an interval test
and two inequalities for the changes of corrected logarithms.
Allow a few seconds and 20 MB for that calculation with standard
Python. The probability and density arguments require the proof.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser


def main() -> int:
    """Run the arithmetic checks for random increments."""
    evidence_parser(__doc__ or 'Check random increments.', quick=False).parse_args()
    chk = Checker()
    program = Path(__file__).resolve().parents[6] / 'paper' / 'checks' / 'increments.py'
    result = subprocess.run(  # noqa: S603 -- run the paper's certificate
        [sys.executable, '-I', '-B', program], check=False
    )
    chk.check('Separation and both return estimates', result.returncode == 0)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
