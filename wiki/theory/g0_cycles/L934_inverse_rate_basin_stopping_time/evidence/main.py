"""Exact finite identities and parameter intervals for L934.

From the repository root run uv run --no-sync python followed by this path.
Default and --quick agree. For every odd n at most 100001, check that the
exponent a=v_2(3n+1) is admissible at y=U(n) with (2^a y-1)/3=n, the child
relation behind part (a). For every odd start at most 100001, follow its
path to one, failing on a repeated value or the step cap, and check in exact
rational arithmetic that its depth-m weight for m=tau,...,tau+5 equals its
first-arrival weight times (3/4)^(m-tau), the factorization (2) used in
parts (b) and (c). Check the parameter intervals of parts (c) and (d) for
sample constants with exact rationals and a 50-digit logarithm. No output
files, external data, cached success or floating point. Expected runtime: a
few seconds. The unbounded conclusions use the proof.
"""

from __future__ import annotations

from decimal import Decimal, getcontext
from fractions import Fraction

from tools import Checker, evidence_parser


def odd_step(n: int) -> tuple[int, int]:
    """Return the literal positive odd step and its full exponent."""
    if n < 1 or n % 2 != 1:
        raise ValueError('The input is not a positive odd integer')
    value = 3*n + 1
    exponent = (value & -value).bit_length() - 1
    return value >> exponent, exponent


def first_arrival(start: int, cap: int) -> tuple[int, int]:
    """Return tau(start) and the first-arrival exponent sum, with distinctness."""
    seen, n, steps, total = set(), start, 0, 0
    while n != 1:
        if steps >= cap or n in seen:
            raise ValueError('The start did not reach one within the cap')
        seen.add(n)
        n, exponent = odd_step(n)
        steps += 1
        total += exponent
    return steps, total


def depth_weight(start: int, depth: int) -> Fraction:
    """Return the literal depth-m word weight 3^m/2^A of a start."""
    n, total = start, 0
    for _ in range(depth):
        n, exponent = odd_step(n)
        total += exponent
    if n != 1:
        raise ValueError('The start is not at one at this depth')
    return Fraction(3**depth, 2**total)


def main() -> int:
    """Run the finite checks of L934."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    limit, cap = 100001, 10000

    # part (a): each root is an admissible child of its forward image
    child_failures = 0
    for n in range(1, limit + 1, 2):
        y, a = odd_step(n)
        if (2**a * y - 1) % 3 != 0 or (2**a * y - 1) // 3 != n:
            child_failures += 1
    checks.check('every odd n <= 100001 is the child R_a(U(n)) with a=v_2(3n+1) admissible',
                 child_failures == 0, str(child_failures))

    # factorization (2) of depth-m weights at the root one
    factor_failures = starts = 0
    for start in range(1, limit + 1, 2):
        tau, total = first_arrival(start, cap)
        first = Fraction(3**tau, 2**total)
        starts += 1
        for extra in range(6):
            if depth_weight(start, tau + extra) != first * Fraction(3, 4)**extra:
                factor_failures += 1
    checks.check('depth-m weight = first-arrival weight times (3/4)^(m-tau) for 50001 starts',
                 starts == 50001 and factor_failures == 0, str(factor_failures))

    # parts (c) and (d): the parameter intervals are nonempty
    getcontext().prec = 50
    ln43 = (Decimal(4) / 3).ln()
    checks.check('ln(4/3)>1/600000', ln43 > Decimal(1) / 600000)
    interval_failures = 0
    for K in (Fraction(1, 2), Fraction(3), Fraction(41), Fraction(1000), Fraction(599999)):
        u = Fraction(600000) / (600000 - K) + Fraction(1, 10**7)
        lower, upper = u / 600000, (u - 1) / K
        if not (u > 1 and upper > lower):
            interval_failures += 1
    checks.check('for sample K<600000, u just above 600000/(600000-K) gives (u-1)/K>u/600000',
                 interval_failures == 0, str(interval_failures))
    u, d = Fraction(5), Fraction(1, 100000)
    checks.check('a sample d>u/600000 has u/d<600000, so some K lies strictly between them',
                 d > u / 600000 and u / d < 600000)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
