"""Exact author evidence for L2051; full declared domain, no reduced mode.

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
        runpy.run_path(str(HERE / 'util/affine_returns.py'), run_name='__main__')
        runpy.run_path(str(HERE / 'util/return_guards.py'), run_name='__main__')
    except Exception as exc:
        checker.check('complete affine returns and reconstruction guards', False, str(exc))
        return checker.finish()
    checker.check('complete affine returns and reconstruction guards', True)
    try:
        runpy.run_path(str(HERE / 'util/conductor.py'), run_name='__main__')
    except Exception as exc:
        checker.check('joint conductor and height-31 factors', False, str(exc))
        return checker.finish()
    checker.check('joint conductor and height-31 factors', True)
    try:
        runpy.run_path(str(HERE / 'util/integrality.py'), run_name='__main__')
    except Exception as exc:
        checker.check('denominator equivalence and conditional height lift', False, str(exc))
        return checker.finish()
    checker.check('denominator equivalence and conditional height lift', True)
    return checker.finish()

if __name__ == '__main__':
    raise SystemExit(main())
