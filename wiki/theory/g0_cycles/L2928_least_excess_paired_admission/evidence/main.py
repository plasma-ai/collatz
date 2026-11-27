"""Exact normalizer orders and the coprime k=4 scope guard.

Run from the repository root with uv run --no-sync python -O <this path>.
Checks the complete seven-row factor/order table, the literal rational guard
and the native multiplier-five rank control. Runtime is seconds. These finite
checks do not prove half-cell occupancy; the universal rank argument is prose.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd, isqrt, prod

from tools import Checker, evidence_parser


def data(word: tuple[int, ...], multiplier: int = 3) -> tuple[int, int]:
    """Compose the literal multiplier branch word."""
    rho = total = 0
    for e in word:
        rho = multiplier * rho + 2**total
        total += e
    return rho, 2**total - multiplier ** len(word)


def main() -> int:
    """Check the exact table and scope guards without an occupancy claim."""
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    rows = {
        2: ((7, 1, 3),),
        3: ((11, 1, 10),),
        5: ((5, 1, 4), (7, 1, 3)),
        7: ((131, 1, 130),),
        9: ((5, 1, 4), (103, 1, 51)),
        13: ((5, 1, 4), (11, 1, 10), (149, 1, 148)),
        17: ((5, 2, 4), (7, 2, 3), (107, 1, 106)),
    }
    for k, row in rows.items():
        check.check(
            'complete normalizer factorization',
            prod(p**e for p, e, _ in row) == 2**k + 3,
        )
        for p, _, order in row:
            check.check('prime factor', all(p % d for d in range(2, isqrt(p) + 1)))
            z = 2 % p
            actual = 1
            while z != 1:
                z = z * 2 % p
                actual += 1
            check.check('exact multiplicative order', actual == order)
            check.check(
                'two-primary order condition', (order & -order) <= ((k - 1) & -(k - 1))
            )
    runs = (8, 8, 8, 9)
    word = sum(((1,) * s + (4, 4) for s in runs), ())
    target = sum(((1,) * (s + 1) + (7,) for s in runs), ())
    rho, delta = data(word)
    rt, dt = data(target)
    check.check(
        'coprime guard totals',
        (len(word), sum(word), gcd(len(word), sum(word))) == (41, 65, 1),
    )
    check.check(
        'source cancellation', (delta, gcd(rho, delta)) == (420491770248316829, 19)
    )
    check.check(
        'literal numerator identity', 19 * rt == 18 * rho - delta and dt == delta
    )
    x = Fraction(rho, delta)
    values = []
    for e in word:
        values.append(x)
        y = 3 * x + 1
        check.check(
            'guard exact valuation', (abs(y.numerator) & -abs(y.numerator)) == 2**e
        )
        x = y / 2**e
    check.check('guard closure', x == values[0])
    check.check(
        'guard primitive', all(values[i] != values[0] for i in range(1, len(values)))
    )
    check.check(
        'minimum witness',
        min(values) == Fraction(6927169842301357169, 22131145802542991),
    )
    check.check('height guard', 313 < min(values) < 314)
    check.check('source denominator', values[0].denominator == 22131145802542991)
    check.check(
        'source residue nineteen', (rho // 19) * pow(delta // 19, -1, 19) % 19 == 12
    )
    check.check(
        'uncancelled target normalizer', Fraction(rt, delta).denominator == delta
    )
    source5, target5 = (1, 3, 3), (1, 1, 5)
    r5, d5 = data(source5, 5)
    t5, td5 = data(target5, 5)
    check.check(
        'native ordinary control', (Fraction(r5, d5), Fraction(t5, td5)) == (17, 13)
    )
    check.check(
        'native same excess block descent',
        (sum(source5) - len(source5), sum(e > 1 for e in source5))
        > (sum(target5) - len(target5), sum(e > 1 for e in target5)),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
