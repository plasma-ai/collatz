"""Exact finite evidence for L2287.

Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L2287_proper_support_exchange_trap/evidence/main.py
A rational Collatz circuit with norm above one is strictly minimal against every other triangle sharing any of its vertices.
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
    raw = __import__('json').loads((circuits.ROOT/'wiki/research/g0_cycles/dyadic_hole_lifting/evidence/assets/context_words.json').read_text())
    other = __import__('json').loads((circuits.ROOT/'wiki/theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/assets/word.json').read_text())
    circuits.verify_full_exchange_trap(raw['comparison']['L2171'])
    circuits.verify_failed_anchors(raw['comparison']['L2171'], other)
    circuits.verify_certificates()
    print('L2287: the stated finite obligations passed.')
    return circuits.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
