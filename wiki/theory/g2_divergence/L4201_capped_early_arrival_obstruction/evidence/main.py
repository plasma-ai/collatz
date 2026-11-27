"""Check the complete finite certificate of L4201, with no asymptotic claim."""

import sys
from pathlib import Path

from tools import Checker, evidence_parser

ROOT = Path(__file__).resolve().parents[5]
SHARED = (
    ROOT
    / 'wiki/research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent/evidence'
)
sys.path.insert(0, str(SHARED))
from util.inverse import check_capped_example  # noqa: E402


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    check_capped_example(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
