"""Refute thirteen moving-height blocks using one exact positive integer.

From the repository root:
  uv run --no-sync python \
    wiki/theory/models_computation/L8370_thirteen_block_descent/evidence/main.py

Python integers; under one second. Replays every edge, first-crossing stopping
time, and affine carry twice, using different valuation computations. This
checks one finite witness, not the sixteen-block statement or convergence.
"""

import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
HELPERS = (
    HERE.parents[3]
    / 'research/models_computation/moving_height_blocks/evidence'
)
sys.path.insert(0, str(HELPERS))

from util.blocks import slow_check, trace  # noqa: E402


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    witness = json.loads((HERE / 'assets/fourteenth_boundary.json').read_text())
    x = 4934522710657
    actual = trace(x)
    check.check('fixed positive odd source', int(witness['source']) == x)
    check.check('all sixteen exact boundary records', actual == witness)
    check.check('division and carry replay', slow_check(witness))
    check.check('first thirteen boundaries do not descend', all(
        int(row['end']) >= x and row['complete']
        for row in actual['rows'][:13]
    ))
    check.check('fourteenth complete boundary descends',
                len(actual['rows']) >= 14
                and actual['rows'][13]['complete']
                and int(actual['rows'][13]['end']) == 64516450421 < x)
    check.check('first descent is fourteen', actual['first_descent'] == 14)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
