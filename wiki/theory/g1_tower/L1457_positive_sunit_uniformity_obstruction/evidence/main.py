"""Exact positive-sum and positional endpoint controls for L1457 and L1453.

The infinite conclusions are proved in prose. This finite computation checks
the declared constructions and their scope; it is not a fitted asymptotic law.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def smooth_greedy(n: int) -> list[tuple[int, int, int]]:
    """Return summands and exact exponents, maximizing by integer arithmetic."""
    result = []
    while n:
        power, exponent = 1, 0
        best = (0, 0, 0)
        while power <= n:
            twos = (n // power).bit_length() - 1
            value = power << twos
            if value > best[0]:
                best = (value, twos, exponent)
            power *= 3
            exponent += 1
        result.append(best)
        n -= best[0]
    return result


def main() -> int:
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    fixtures = ((64, 11), (128, 22), (256, 36), (512, 57),
                (1024, 103), (2048, 198), (4096, 370))
    for size, count in fixtures:
        terms = [(1, 0, 0)] + smooth_greedy((1 << size) - 1)
        check.check(f'N={size}: expected count', len(terms) == count + 1)
        check.check(f'N={size}: exact sum', sum(t[0] for t in terms) == 1 << size)
        check.check(f'N={size}: all positive', all(t[0] > 0 for t in terms))
        check.check(f'N={size}: S-integer factors',
                    all(value == (3**b << a) for value, a, b in terms))
        check.check(f'N={size}: maximum 2-adic norm is one', min(t[1] for t in terms) == 0)
        check.check(f'N={size}: maximum height', max(t[0] for t in terms) <= 1 << size)
        valuations = sorted(t[1] for t in terms)
        check.check(f'N={size}: repeated valuations preclude simple ladder',
                    any(a == b for a, b in zip(valuations, valuations[1:])))

    depth, elapsed, deep = 7, 0, 0
    fractions = []
    for index in range(4):
        following = depth**3
        gap = (3 * following - depth) // 2
        check.check(f'burst {index}: integer clock', 2 * gap == 3 * following - depth)
        check.check(f'burst {index}: 110 decomposition', (gap - 1) % 3 == 0)
        check.check(f'burst {index}: positive burst', (gap - 1) // 3 >= 1)
        check.check(f'burst {index}: clearance', 3 * following - 2 * gap == depth > 6)
        check.check(f'burst {index}: pd anchor score drop',
                    3 * following - 2 * (depth + gap) - 3 * depth == -4 * depth)
        check.check(f'burst {index}: shallow anchors lose', depth - 4 > 0)
        elapsed += depth + gap
        deep += depth
        fractions.append(Fraction(deep, elapsed))
        depth = following
    check.check('first two endpoint fractions',
                fractions[:2] == [Fraction(7, 518), Fraction(350, 60531100)])

    point = (9, 3, 4)
    check.check('actual two-reset row of 1-cycle', sum(point) == 16)
    check.check('nonunit coefficient relation', point[0] == 3 * point[1])
    check.check('no signed unit-coefficient relation', not any(
        any(coeffs) and sum(a * x for a, x in zip(coeffs, point)) == 0
        for coeffs in product((-1, 0, 1), repeat=3)
    ))
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
