"""Finite exact checks for L9030; full and --quick have identical scope.

Run from the repository root with uv run --no-sync python -O and this path.
Expected runtime: a few seconds. The adjacent proof carries infinite claims.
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
    return run('stopping')


if __name__ == '__main__':
    raise SystemExit(main())
