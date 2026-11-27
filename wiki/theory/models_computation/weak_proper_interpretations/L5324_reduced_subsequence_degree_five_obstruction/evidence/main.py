"""Recompute all 45 reduced subsequence dual identities using exact fractions.

No solver, strengthened properness normalization, or cached success is used.
"""

import json
from fractions import Fraction
from functools import cache
from itertools import product
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
BOUNDS = {
    1: (4, 4, 4),
    2: (16, 16, 16),
    3: (16, 64, 64),
    4: (64, 64, 64),
    5: (64, 256, 256),
}
MAPS = ((3, 2), (3, 1), (5, 3))


def patterns(degree):
    return [
        p for length in range(1, degree + 1) for p in product((0, 1), repeat=length)
    ]


@cache
def counts(n, degree):
    pats = patterns(degree)
    out = {(): 1, **dict.fromkeys(pats, 0)}
    for bit in map(int, bin(n)[3:]):
        for pattern in reversed(pats):
            if pattern[-1] == bit:
                out[pattern] += out[pattern[:-1]]
    return out


def verify(record):
    degree, leading = record['D'], record['leading_zero_degree']
    a, b = record['map']
    if degree not in BOUNDS or not 1 <= leading <= degree or (a, b) not in MAPS:
        raise ValueError('unexpected degree, leading monomial or control map')
    bound = BOUNDS[degree][MAPS.index((a, b))]
    if record['X'] > bound:
        raise ValueError('source bound exceeds the displayed table')
    total = dict.fromkeys(patterns(degree), Fraction(0))
    for term in record['terms']:
        m, weight = term['m'], Fraction(term['weight'])
        if not isinstance(m, int) or not 1 <= m <= record['X'] or weight < 0:
            raise ValueError('invalid source or negative dual weight')
        if term['kind'] == 'E':
            source, target = 2 * m, m
        elif term['kind'] == 'O':
            source, target = 2 * m + 1, a * m + b
        else:
            raise ValueError('unknown comparison kind')
        left, right = counts(source, degree), counts(target, degree)
        for pattern in total:
            total[pattern] += weight * (left[pattern] - right[pattern])
    for pattern, value in total.items():
        expected = Fraction(0)
        if pattern == (0,) * leading:
            expected = Fraction(-1)
        elif pattern == (0,) * len(pattern) and len(pattern) > leading:
            expected = Fraction(record['higher_coefficients'][str(len(pattern))])
        if value != expected:
            return False
    return True


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        records = json.loads((HERE / 'assets/duals.json').read_text())
        keys = [(r['D'], r['leading_zero_degree'], tuple(r['map'])) for r in records]
        expected = {
            (d, j, m) for d in range(1, 6) for j in range(1, d + 1) for m in MAPS
        }
        checker.check(
            'all 45 cases, each exactly once', len(keys) == 45 and set(keys) == expected
        )
        for record in records:
            checker.check(
                f'identity D={record["D"]}, j={record["leading_zero_degree"]}, map={record["map"]}',
                verify(record),
            )
    except (ValueError, TypeError, KeyError, IndexError, ArithmeticError) as error:
        checker.check('well-formed exact witness', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
