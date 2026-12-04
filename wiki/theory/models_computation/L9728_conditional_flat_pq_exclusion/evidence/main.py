"""Exact finite legs of L9728; the L2921 hypothesis is not checked.

From the repository root: uv run --no-sync python
wiki/theory/models_computation/L9728_conditional_flat_pq_exclusion/evidence/main.py
Normally under ten seconds and 1 GiB; integer/Fraction arithmetic and gmpy2.
No cache or private input is read. The proof supplies the infinite bridge.
"""

from pathlib import Path
import sys
from tools import evidence_parser

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
EVIDENCE = (
    ROOT
    / 'wiki/research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/evidence'
)
sys.path.insert(0, str(EVIDENCE))
from util import pq_flat_conditional
from util.checks import CHECK


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    pq_flat_conditional.run()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
