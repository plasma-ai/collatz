"""Exact author evidence for L2055; full declared domain, no reduced mode.

Required checks use explicit exceptions and the shared Checker, including under -O.
Read _index.md for the mathematical scope and limitations of each suite.
"""
from pathlib import Path
import runpy
import sys
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
AREA = HERE.parent.parent
for folder in [HERE / 'util',
               AREA / 'L2051_constant_height_integer_difference_return' / 'evidence/util',
               AREA / 'L2053_balanced_block_source_exclusion' / 'evidence/util']:
    sys.path.insert(0, str(folder))

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    try:
        runpy.run_path(str(HERE / 'util/resultants.py'), run_name='__main__')
    except Exception as exc:
        checker.check('four exact sparse-resultant tests', False, str(exc))
        return checker.finish()
    checker.check('four exact sparse-resultant tests', True)
    try:
        runpy.run_path(str(HERE / 'util/geometric.py'), run_name='__main__')
    except Exception as exc:
        checker.check('twelve geometric-boundary words', False, str(exc))
        return checker.finish()
    checker.check('twelve geometric-boundary words', True)
    return checker.finish()

if __name__ == '__main__':
    raise SystemExit(main())
