"""Exact full-language, finite-CF, small-minimum and comparison-cycle checks.

All default checks are complete. Uses Fraction and gmpy2 exact integers from
the repository environment; no floating-point logarithms or cached output.
"""

from __future__ import annotations

import importlib.util
import json
from fractions import Fraction as F
from pathlib import Path

from continued_fractions import check_cf
from grammar import check_grammar, log_interval

from tools import Checker, evidence_parser


def small_period(check):
    lo2, hi2 = log_interval(2)
    lo3, hi3 = log_interval(3)
    maximum = 0
    witness = None
    count = 0
    for n in range(1, 30):
        for c in range(1, n):
            if not (9 * n < 22 * c and 2 * c < n):
                continue
            k, a = 2 * n + c, 3 * n + 2 * c
            low = a * lo2 - k * hi3
            high = a * hi2 - k * lo3
            check.check('small source sign fixed', low > 0 or high < 0)
            if not (low > 0 or high < 0):
                raise RuntimeError('small source sign not certified')
            if high < 0:
                continue
            count += 1
            bound = F(k, 3) / low
            cap = bound.numerator // bound.denominator
            if cap > maximum:
                maximum = cap
                witness = (n, c, k, a)
    longest = 0
    for start in range(3, maximum + 1, 2):
        x = start
        steps = 0
        while x >= start:
            x = 3 * x + 1
            while x % 2 == 0:
                x //= 2
            steps += 1
            check.check('bounded exact descent test completed', steps < 10000)
            if steps >= 10000:
                raise RuntimeError('ordinary descent failed to terminate')
        longest = max(longest, steps)
    return {
        'n_below': 30,
        'positive_pairs': count,
        'minimum_upper_cap': maximum,
        'maximizer': witness,
        'longest_odd_descent': longest,
    }


def check_controls(check):
    source = (
        Path(__file__).resolve().parents[2]
        / 'L2914_unguarded_integral_return_fold/evidence/main.py'
    )
    spec = importlib.util.spec_from_file_location('held_integral_fold', source)
    held = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(held)
    wide = ['R' if (i + 1) * 25 // 61 - i * 25 // 61 else 'P' for i in range(61)]
    wide[2], wide[3] = wide[3], wide[2]
    for labels, height in (('VRPRPPRPRPR', 8), ('V' + ''.join(wide[2:]), 12)):
        values, rows = held.literal_path(check, labels, height)
        folded, _, _, _ = held.fold(check, values, rows)
        check.check(
            'retained rational control lacks ordinary spacing',
            all(x.denominator != 1 for x in folded),
        )
    for multiplier, offset, orbit in (
        (3, -1, (5, 7)),
        (3, -1, (17, 25, 37, 55, 41, 61, 91)),
        (5, 1, (13, 33, 83)),
        (5, 1, (17, 43, 27)),
    ):
        for x, y in zip(orbit, orbit[1:] + orbit[:1]):
            value = multiplier * x + offset
            check.check(
                'ordinary comparison cycle preserved', value // (value & -value) == y
            )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    check_grammar(check)
    result = {
        'small_period': small_period(check),
        'continued_fractions': check_cf(check),
    }
    check_controls(check)
    print(json.dumps(result, indent=2))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
