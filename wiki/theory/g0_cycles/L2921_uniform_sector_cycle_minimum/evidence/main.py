"""Exact finite certificate for the all-height sector and cycle-minimum bound.

Recomputes the held CF cap and its successor digits, finite ordinary descents,
and the scope controls. The infinite estimate is L2919's written proof.
"""

from __future__ import annotations

import importlib.util
import json
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser


def continued_fraction_certificate(check):
    source = (
        Path(__file__).resolve().parents[2]
        / 'L2920_dyadic_prv_cycle_exclusion/evidence/continued_fractions.py'
    )
    spec = importlib.util.spec_from_file_location('sector_cf_certificate', source)
    if spec is None or spec.loader is None:
        raise RuntimeError('retained continued-fraction checker unavailable')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    result = module.check_cf(check)
    check.check('certificate covers the small-n cap', result['cap_bits'] >= 65536)
    check.check('uniform successor digit bound', result['max_partial_quotient'] < 2**32)
    return result


def small_descents(check):
    result = {}
    for start in range(3, 32, 2):
        value, steps = start, 0
        while value >= start:
            numerator = 3 * value + 1
            value = numerator // (numerator & -numerator)
            steps += 1
            if steps >= 1000:
                raise RuntimeError(f'first descent not certified for {start}')
        check.check(f'ordinary first descent from {start}', 0 < value < start)
        result[str(start)] = steps
    return result


def controls(check):
    for multiplier, offset, orbit in (
        (3, -1, (5, 7)),
        (3, -1, (17, 25, 37, 55, 41, 61, 91)),
        (5, 1, (13, 33, 83)),
        (5, 1, (17, 43, 27)),
    ):
        exponent_sum = 0
        for value, following in zip(orbit, orbit[1:] + orbit[:1]):
            numerator = multiplier * value + offset
            power = numerator & -numerator
            exponent_sum += power.bit_length() - 1
            check.check('literal comparison cycle', numerator // power == following)
        if multiplier == 3:
            check.check(
                'minus control has negative defect', 2**exponent_sum < 3 ** len(orbit)
            )
    rational = (Fraction(5, 7), Fraction(11, 7))
    for value, following, exponent in zip(
        rational, rational[1:] + rational[:1], (1, 3)
    ):
        check.check('literal rational cycle', 3 * value + 1 == 2**exponent * following)
        check.check(
            'rational minimum guard differs', value.denominator == 7 and value < 33
        )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    check.check('large-n coefficient guard', Fraction(37, 42) > Fraction(1, 2))
    check.check('exponential constant conversion', 18432 * 2 == 12288 * 3)
    check.check('finite coefficient guard', 4 * 2**35 > 15 * (2**32 + 2))
    check.check('minimum gives the strict upper sector', 100**5 < 2**8 * 33**5)
    check.check('strict lower sector', 2**3 < 3**2)
    descents = small_descents(check)
    controls(check)
    certificate = continued_fraction_certificate(check)
    print(
        json.dumps(
            {'first_descents': descents, 'continued_fractions': certificate}, indent=2
        )
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
