"""Check the finite enclosures for the limiting coefficient at multiplier one.

From the root run
nice -n 19 uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14305_the_first_multiplier/evidence/main.py

The checker replays paper/checks/parity.py and the adjacent parity.cpp.
Allow a few seconds and 100 MB. A C++17 compiler named c++ supporting
128-bit integers is required. The analytic error reduction is in the proof.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser


def main() -> int:
    """Run the integer calculation and rational bounds with assertions enabled."""
    evidence_parser(__doc__ or 'Check the first multiplier.', quick=False).parse_args()
    chk = Checker()
    program = Path(__file__).resolve().parents[6] / 'paper' / 'checks' / 'parity.py'
    result = subprocess.run(  # noqa: S603 -- run the paper's certificate
        [sys.executable, '-I', '-B', program], check=False
    )
    chk.check(
        'Parity coefficient enclosures and rational margins', result.returncode == 0
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
