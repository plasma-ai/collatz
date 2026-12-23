"""Check the two collision costs and six occupation bounds in L14196.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/evidence/main.py

Both modes check both moment orders and all six rows in under a second
using integer coefficients, rational logarithm bounds, the Python standard
library and the repository checker. No instance of a large cycle, external
theorem or asymptotic argument is tested.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import comb

from tools import Checker, evidence_parser

# Ratio in thousandths, high fraction in millionths, local rate in
# hundred-millionths, then upper bounds for B_1, B_6 and B_10 in millionths.
ROWS = (
    (2821, 1, 102, 313089, 670747, 776364),
    (2800, 50, 5100, 306858, 663091, 771537),
    (2780, 100, 10500, 300883, 655772, 766951),
    (2760, 200, 20500, 295266, 653091, 770135),
    (2720, 400, 40500, 283761, 645946, 773703),
    (2680, 500, 50100, 271091, 627085, 758013),
)


def ln_bounds(x: F) -> tuple[F, F]:
    """Enclose ln(x) by twenty terms and a geometric remainder."""
    if not 1 <= x <= 2:
        raise ValueError('Expected an argument between one and two')
    t = (x - 1) / (x + 1)
    lower = 2 * sum(t**i / i for i in range(1, 40, 2))
    return lower, lower + 2 * t**41 / (41 * (1 - t**2))


LN2_LOW, LN2_HIGH = ln_bounds(F(2))


def binary_bounds(x: F) -> tuple[F, F]:
    """Separate the integer part before enclosing the fractional part."""
    exponent = 0
    while x >= 2:
        x /= 2
        exponent += 1
    low, high = ln_bounds(x)
    return exponent + low / LN2_HIGH, exponent + high / LN2_LOW


def costs(
    chk: Checker, h: int, v: int, expected: int, single: F, pair: F
) -> tuple[int, F, F]:
    """Multiply the integer polynomial and bound both collision costs."""
    middle = 10**12 // 2 - v
    letters = ((0, v), (3, middle), (4, middle), (7, v))
    chk.check(f'Positive symmetric law for {h}', min(v, middle) > 0)
    coeff = [1]
    for _ in range(2 * h - 1):
        product = [0] * (len(coeff) + 7)
        for degree, value in enumerate(coeff):
            for shift, weight in letters:
                product[degree + shift] += value * weight
        coeff = product
    g = [coeff[7 * h - x] for x, _ in letters]
    energy = sum(weight * coeff[7 * h - x] for x, weight in letters)
    chk.check(f'Symmetric coefficients for {h}', g == g[::-1] and min(g) > 0)
    scaled = 10**16 * min(g) ** (2 * h) // energy ** (2 * h - 1)
    chk.check(f'Pair floor for {h}', scaled == expected)
    chk.check(f'Pair cost for {h}', binary_bounds(F(10**16, expected))[1] < pair)
    chk.check(
        f'Single cost for {h}', binary_bounds(F(4**h, comb(2 * h, h)))[1] < single
    )
    return h, single, pair


def main() -> int:
    """Bound each exponent from above and check all strict comparisons."""
    evidence_parser(__doc__).parse_args()
    chk = Checker()
    orders = (
        costs(chk, 6, 273878913122, 522877515808180, F('2.148251'), F('4.257384')),
        costs(chk, 10, 316544728232, 346526932046784, F('2.504739'), F('4.850889')),
    )
    lam_lo, lam_hi = binary_bounds(F(3))
    c_lo, c_hi = 2 - lam_hi, 2 - lam_lo
    zeta = F(1, 10**6)
    chk.check('Linear form exponent', F('4.1163051') + F('.01') < F('4.13'))
    chk.check('No third eligible date', lam_hi - 1 < 2 * c_lo)
    chk.check(
        'Six distinct thresholds', len(ROWS) == len({row[0] for row in ROWS}) == 6
    )
    for ratio, fraction, rate, first, sixth, tenth in ROWS:
        w, u = F(fraction, 10**6), F(rate, 10**8)
        d_lo, d_hi = binary_bounds(F(ratio, 2000))
        chk.check(f'Width at {ratio}', c_hi < d_lo and d_hi < lam_lo - 1)
        chk.check(f'Fraction at {ratio}', 0 < u < F(1, 2) and u / (1 + u) > w)
        if ratio == 2821:
            chk.check('First high visits', u * (lam_hi - 1) / lam_lo < zeta)

        a = (1 + u) / lam_lo
        entropy = u * (binary_bounds(1 / u)[1] + 1 / LN2_LOW)
        b = zeta + a * (entropy + 2 * u)
        chk.check(f'First count at {ratio}', a * d_hi + b < first * zeta)
        for (h, single, pair), upper in zip(orders, (sixth, tenth), strict=True):
            cost = (2 * c_hi - d_lo) * single + (d_hi - c_lo) * pair
            chk.check(f'Order {h} at {ratio}', a * cost + 2 * h * b < upper * zeta)

        chk.check(f'First comparison at {ratio}', first + sixth < 10**6)
        chk.check(f'Second comparison at {ratio}', sixth + 3 * tenth < 3 * 10**6)
        chk.check(f'Period contradiction at {ratio}', 513 * tenth < 400 * 10**6)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
