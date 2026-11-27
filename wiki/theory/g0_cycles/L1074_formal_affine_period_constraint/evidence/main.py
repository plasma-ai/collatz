"""Exact evidence for L1074; run from the repository root.

uv run --no-sync python wiki/theory/g0_cycles/L1074_formal_affine_period_constraint/evidence/main.py
"""

from pathlib import Path
from runpy import run_path

from tools import evidence_parser


def main() -> int:
    evidence_parser(__doc__, quick=False).parse_args()
    helper = Path(__file__).resolve().parents[4] / 'research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/util/checks.py'
    namespace = run_path(str(helper))
    return namespace['run_checks'](['L1074'])


if __name__ == '__main__':
    raise SystemExit(main())
