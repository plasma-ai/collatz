"""Finite exact checks for L11231's centered quotient and complete price.

Run from the repository root with uv run --no-sync python and this path.
Domain: all 8190 binary words through length twelve, every reduced integer
kernel basis row, 300 additional inverse lifts and the retained zero fixtures.
Arithmetic: integers and rationals; dependencies: tools and python-flint.
Expected runtime: under a minute. The universal theorem is the written proof.
"""
from pathlib import Path
import sys

from tools import evidence_parser

OWNER = Path(__file__).resolve().parents[4] / 'research/models_computation/source_arithmetic_tools/logarithms'
sys.path.insert(0, str(OWNER / 'evidence/util'))
from checks import CHECK
import centered


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    print(centered.exhaustive())
    print(centered.zero_rows())
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
