"""Replay entry and first-return Hankel determinant identities.

From the repository root: uv run --no-sync python
wiki/theory/g1_tower/L3723_bordered_return_minors/evidence/main.py

Allow ten seconds and one thread. Default and --quick have identical coverage.
Exact integer Bareiss determinants on 69 positive integer prefixes: maps
(3,1),(3,-1),(5,1), depths 2,3,4,8,12,16,24 and cores 1,3,5,7 whenever
the source is integral. Uses L3721's orbit/check helpers. These finite checks
support, but do not replace, the general column-elimination proof.
"""

from pathlib import Path
import sys

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from bordered_minors import require, work
from checks import checker


def main():
    evidence_parser(__doc__).parse_args()
    rows = []
    for a, c in [(3, 1), (3, -1), (5, 1)]:
        for d in [2, 3, 4, 8, 12, 16, 24]:
            for z in [1, 3, 5, 7]:
                row = work(a, c, d, z)
                if row:
                    rows.append(row)
    require(len(rows) == 69, 'complete integral source domain')
    require(
        max(r['entry_valuation'] for r in rows) == 23, 'unbounded-family entry test'
    )
    require(
        all(r['first_return_valuation'] == 0 for r in rows),
        'return pays every tested gain',
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
