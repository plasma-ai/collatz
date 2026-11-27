"""Exact finite evidence for L2288.

Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L2288_deep_minimum_window_shadow/evidence/main.py
A primitive far-cell rational cycle has an ordinary minimum-window witness beyond two specified logarithmic depths.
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
from util import circuits, shadows


def main():
    """Replay the retained witness with all checks active under optimization."""
    evidence_parser(__doc__, quick=False).parse_args()
    shadows.run()
    print('L2288: the stated finite obligations passed.')
    return shadows.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
