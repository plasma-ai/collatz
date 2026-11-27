"""Exact evidence for L1077; run from the repository root.

uv run --no-sync python wiki/theory/g0_cycles/L1077_padded_excursion_integer_descent/evidence/main.py
"""

from pathlib import Path
from runpy import run_path

from tools import evidence_parser


def main() -> int:
    evidence_parser(__doc__, quick=False).parse_args()
    helper = Path(__file__).resolve().parents[4] / 'research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/util/checks.py'
    namespace = run_path(str(helper))
    return namespace['run_checks'](['L1077'])


if __name__ == '__main__':
    raise SystemExit(main())
