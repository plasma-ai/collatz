"""Check the finite part of L14483 with integers and exact fractions.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L14483_linear_ramp_prefix_bound/evidence/main.py

Both modes take about a second with the standard library and repository
harness. Each covers 1360 starts and all pairs of orders through 559
and 560. The determinant estimates and infinite tail are on paper.
"""

from __future__ import annotations

from fractions import Fraction
from math import factorial

from tools import Checker, evidence_parser


def passes(x: int) -> bool:
    """Stop at the first different bit or a violation of the bound."""
    limit = (x + 1) ** 7
    power = 1
    run = 1
    while power <= limit:
        for i in range(run + 1):
            if x % 2 != int(i < run):
                return True
            power *= 2
            if power > limit:
                return False
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        run += 1
    return False


def interval(n: int) -> tuple[Fraction, Fraction]:
    """Intersect all the half-lines at a single order with nonnegative heights."""
    lower = Fraction()
    upper = None
    # Use 24 * 306 as a common denominator on the right of (2).
    scale = 24 * 306
    cost = scale * (factorial(n).bit_length() + n)
    cost += 485 * (11 * n**3 - 8 * n + 24 * n)
    for k in range(n + 1):
        m = n - k
        price = cost - (scale // 6) * (7 * m**3 + 9 * m**2 - 4 * m)
        slope = scale * (7 * k - n)
        if slope > 0:
            lower = max(lower, Fraction(price, slope))
        elif slope < 0:
            end = Fraction(price, slope)
            upper = end if upper is None else min(upper, end)
        elif price > 0:
            raise ValueError(f'failed constant inequality at order {n}')
    if upper is None or lower > upper:
        raise ValueError(f'no finite interval at order {n}')
    return lower, upper


def main() -> int:
    """Check the height range and the two exact cutoffs."""
    evidence_parser('Check all finite ranges for the linear ramp.').parse_args()
    checker = Checker()
    checker.check('small starts', all(passes(x) for x in range(1, 1361)))
    checker.check('logarithm comparison', 3**306 < 2**485)
    current = interval(5)
    covered = None
    for n in range(5, 560):
        following = interval(n + 1)
        lower = max(current[0], following[0])
        upper = min(current[1], following[1])
        if lower > upper:
            raise ValueError(f'empty pair at {n}')
        if covered is None:
            checker.check('first endpoint', lower == Fraction(25475, 2448))
            checker.check('first height', 1361**lower.denominator > 2**lower.numerator)
        elif lower > covered:
            raise ValueError(f'gap before {n}')
        covered = upper
        current = following
    checker.check('last endpoint', covered == Fraction(23798368511, 181968))
    reaches_tail = covered is not None and covered >= Fraction(18 * 560**2, 49)
    checker.check('final height', reaches_tail)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
