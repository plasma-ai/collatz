"""Exact finite checks for L9032 and its native controls.

From the repository root run uv run --no-sync python -O and this path.
Full and --quick have identical coverage; expected runtime is a few seconds.
The proof, not this finite replay, supplies the universal inequality.
"""

from pathlib import Path
import sys

from tools import evidence_parser

SHARED = (Path(__file__).resolve().parents[5]
          / 'research/spine_potential/paid_excursion/paid_ancestry/asymptotic/evidence/util')
sys.path.insert(0, str(SHARED))
from suite import run


def main():
    evidence_parser(__doc__).parse_args()
    return run('chains')


if __name__ == '__main__':
    raise SystemExit(main())
