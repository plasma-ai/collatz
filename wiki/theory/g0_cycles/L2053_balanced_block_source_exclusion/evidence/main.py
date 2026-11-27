"""Exact author evidence for L2053; full declared domain, no reduced mode.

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
        from balanced import rotation_test; rotation_test()
    except Exception as exc:
        checker.check('mechanical rotation lemma', False, str(exc))
        return checker.finish()
    checker.check('mechanical rotation lemma', True)
    try:
        from balanced import uniform_tail; uniform_tail()
    except Exception as exc:
        checker.check('uniform balanced-family tail', False, str(exc))
        return checker.finish()
    checker.check('uniform balanced-family tail', True)
    return checker.finish()

if __name__ == '__main__':
    raise SystemExit(main())
