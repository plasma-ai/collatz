"""Finite exact checks for L11232's all-order semigroup construction.

Run from the repository root with uv run --no-sync python and this path.
Domain: d=2,3,4, every constructed digit and sparse repair residual, selected
exact dual columns and boundary differences. Native replay is only at d=2,3.
Arithmetic: integers and rationals; dependencies: tools and python-flint.
Expected runtime: about a minute. The general proof covers all fixed orders.
"""
from pathlib import Path
import sys

from tools import evidence_parser

OWNER = Path(__file__).resolve().parents[4] / 'research/models_computation/source_arithmetic_tools/logarithms'
sys.path.insert(0, str(OWNER / 'evidence/util'))
from checks import CHECK
import filter_barriers


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    print(filter_barriers.difference_families())
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
