"""Check closure for the walks avoiding 4 modulo 13.

From the root run
nice -n 19 uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14508_backward_sufficiency_and_avoidance/evidence/main.py

The integer calculation in paper/checks/avoidance.py tests the two
counts, membership of 5 and the available moves for all retained
classes modulo 13 * 3**12. Allow a few seconds and 50 MB for that
calculation with standard Python. The proof supplies the passage
from the finite set to aperiodic walks and the density bound.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser


def main() -> int:
    """Run the residue check with assertions enabled."""
    evidence_parser(__doc__ or 'Check inverse moves.', quick=False).parse_args()
    chk = Checker()
    program = Path(__file__).resolve().parents[6] / 'paper' / 'checks' / 'avoidance.py'
    result = subprocess.run(  # noqa: S603 -- run the paper's certificate
        [sys.executable, '-I', '-B', program], check=False
    )
    chk.check('Allowed inverse moves for every lift', result.returncode == 0)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
