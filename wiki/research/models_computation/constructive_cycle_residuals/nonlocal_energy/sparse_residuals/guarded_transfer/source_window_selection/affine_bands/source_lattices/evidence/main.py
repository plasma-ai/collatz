"""Replay full-source window decoding, affine fibres and costed residuals.

All predicates use exact integers or rationals (GMP, Fraction and FLINT).
Inputs are the retained complete source arrays and the local witness assets.
The full and --quick commands have identical coverage: 8529 window enclosures,
213 independent small coset counts, three complete long-source fibre counts,
45 native control cases, eight stored flux witnesses, the mass-210 witness,
and the point-Bezout endpoint failure. Expected runtime: under two minutes,
single threaded, below 4 GiB. No finite check proves ordinary-source forcing.
Run: uv run --no-sync python <this file's repository-relative path>.
"""

import os
import sys

for variable in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[variable] = '1'

from util import bezout, counting, replay, window
from util.common import PREFIX, need

from importlib import import_module

from tools import Checker, evidence_parser


def window_checks():
    result = window.wdt_tests()
    need(result['enclosures'] == 8529, 'complete positive-conductor word domain')
    need(result['compiled'] == 42297, 'all fired-window literal witnesses')
    need(len(result['controls']) == 15, 'complete native repetitions')


def small_counts():
    need(counting.brute_check() == 213, 'independent small affine counts')


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    groups = [
        ('adaptive complete-source window decoder', window_checks),
        ('signed floor sums and independent affine counts', small_counts),
        ('retained weighted and block flux witnesses', replay.flux_witnesses),
        ('three complete source affine fibre counts', replay.long_counts),
        ('native exact-zero subtraction and odd cosets', replay.native_controls),
        (
            'literal mass-210 complete-source witness',
            import_module(PREFIX + '.mismatch').verify,
        ),
        ('point-Bezout witness fails its full height interval', bezout.verify),
    ]
    for label, check in groups:
        try:
            check()
        except Exception as error:
            checker.check(label, False, f'{type(error).__name__}: {error}')
            return checker.finish()
        checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
