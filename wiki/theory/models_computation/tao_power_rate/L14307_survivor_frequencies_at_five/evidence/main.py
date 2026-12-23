"""Check the two offsets in the survivor profile at multiplier five.

From the root run
nice -n 19 uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14307_survivor_frequencies_at_five/evidence/main.py

The checker replays paper/checks/survivors.py and the adjacent survivors.cpp.
Allow a few seconds and 100 MB. A C++20 compiler named c++ supporting
128-bit integers is required. The analytic error reduction is in the proof.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser


def main() -> int:
    """Run the integer calculation and rational bounds with assertions enabled."""
    evidence_parser(__doc__ or 'Check the survivor factors.', quick=False).parse_args()
    chk = Checker()
    program = Path(__file__).resolve().parents[6] / 'paper' / 'checks' / 'survivors.py'
    result = subprocess.run(  # noqa: S603 -- run the paper's certificate
        [sys.executable, '-I', '-B', program], check=False
    )
    chk.check('Forward and reverse scores and product bounds', result.returncode == 0)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
