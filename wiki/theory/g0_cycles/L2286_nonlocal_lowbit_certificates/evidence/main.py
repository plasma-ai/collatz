"""Exact finite evidence for L2286.

Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L2286_nonlocal_lowbit_certificates/evidence/main.py
Three exact lowbit-circuit certificates reject rational words that pass every full two-prime pair test.
Standard library and tools.Checker; exact integers and Fractions; allow
under a minute and 512 MiB. Reads only the held paths documented by the
claim and the shared research helpers; writes no files. Does not prove a
uniform selector or exclude a positive integer cycle.
"""
from pathlib import Path
import sys

from tools import evidence_parser

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT/'wiki/research/g0_cycles/dyadic_hole_lifting/evidence'))
from util import circuits


def main():
    """Replay the retained witness with all checks active under optimization."""
    evidence_parser(__doc__, quick=False).parse_args()
    circuits.verify_certificates()
    circuits.verify_controls()
    print('L2286: the stated finite obligations passed.')
    return circuits.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
