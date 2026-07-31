#!/usr/bin/env python3
"""Independent exact primitives for the lot-4 verifier.

The continued-fraction route is disjoint from the author's two atanh series.
It uses

    ln(2)   = sum_{n>=1} 1/(n 2^n),
    ln(3/2) = sum_{n>=1} (-1)^(n+1)/(n 2^n),

with a geometric tail bound for the first series and the alternating-series
remainder for the second.  All arithmetic is integer or Fraction arithmetic.
"""

from __future__ import annotations

import math
from fractions import Fraction
from functools import lru_cache
from pathlib import Path


PIN = "95fc8d11302a29f2171f09b9a0c0d9e8fedb5c4d"
DOOR_REL = Path(
    "math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse"
)
DEMAND_REL = DOOR_REL / "demand_set.md"
EVIDENCE_REL = DOOR_REL / "evidence/depth_free"


@lru_cache(maxsize=None)
def log2_3_interval(terms: int = 800) -> tuple[Fraction, Fraction]:
    """Return a rigorous rational enclosure of log_2(3)."""

    if terms <= 0 or terms % 2:
        raise ValueError("terms must be a positive even integer")
    ln2_partial = Fraction(0)
    ln_three_halves_partial = Fraction(0)
    power_two = 2
    for n in range(1, terms + 1):
        term = Fraction(1, n * power_two)
        ln2_partial += term
        ln_three_halves_partial += term if n % 2 else -term
        power_two <<= 1

    # For -log(1-x) at x=1/2, replace all omitted 1/n by 1/(N+1).
    ln2_lo = ln2_partial
    ln2_hi = ln2_partial + Fraction(1, (terms + 1) * (1 << terms))

    # With even N, the alternating partial sum is below ln(1+1/2).
    ln_three_halves_lo = ln_three_halves_partial
    ln_three_halves_hi = ln_three_halves_partial + Fraction(
        1, (terms + 1) * (1 << (terms + 1))
    )

    lo = (ln2_lo + ln_three_halves_lo) / ln2_hi
    hi = (ln2_hi + ln_three_halves_hi) / ln2_lo
    if not 1 < lo < hi < 2:
        raise AssertionError("logarithm enclosure is malformed")
    return lo, hi


def cf_prefix(value: Fraction, count: int) -> list[int]:
    num, den = value.numerator, value.denominator
    result: list[int] = []
    for _ in range(count):
        digit, remainder = divmod(num, den)
        result.append(digit)
        if remainder == 0:
            break
        num, den = den, remainder
    return result


@lru_cache(maxsize=None)
def independently_certified_digits(count: int = 120) -> tuple[list[int], dict[str, int]]:
    lo, hi = log2_3_interval()
    left = cf_prefix(lo, count + 20)
    right = cf_prefix(hi, count + 20)
    common: list[int] = []
    for a, b in zip(left, right):
        if a != b:
            break
        common.append(a)
    if len(common) < count:
        raise AssertionError(f"only {len(common)} CF digits independently certified")
    return common[:count], {
        "series_terms": 800,
        "common_digits": len(common),
        "width_numerator_bits": (hi - lo).numerator.bit_length(),
        "width_denominator_bits": (hi - lo).denominator.bit_length(),
    }


def convergents(digits: list[int]) -> tuple[list[int], list[int]]:
    p_minus_two, p_minus_one = 0, 1
    q_minus_two, q_minus_one = 1, 0
    p: list[int] = []
    q: list[int] = []
    for digit in digits:
        p_now = digit * p_minus_one + p_minus_two
        q_now = digit * q_minus_one + q_minus_two
        p.append(p_now)
        q.append(q_now)
        p_minus_two, p_minus_one = p_minus_one, p_now
        q_minus_two, q_minus_one = q_minus_one, q_now
    return p, q


def activation(p: list[int], r: int) -> int:
    return p[r + 1] - 3 * p[r] - 21


def shifted_gt(power: int, x: int, y: int) -> bool:
    """Decide 2^power*x > y without constructing an enormous shift."""

    if power < 0 or x <= 0 or y <= 0:
        raise ValueError("shifted_gt requires power >= 0 and x,y > 0")
    left_bits = power + x.bit_length()
    right_bits = y.bit_length()
    if left_bits != right_bits:
        return left_bits > right_bits
    # Equal bit lengths force power to be no larger than right_bits; in the
    # audited range this is a small, exact comparison.
    if power > 2_000_000:
        raise RuntimeError("unresolved enormous equal-bit comparison")
    return (x << power) > y


def g_holds(q: list[int], r: int, j: int) -> bool:
    return q[j] > (1 << (j - r + 1))


def w_holds(p: list[int], q: list[int], r: int, j: int) -> bool:
    n = activation(p, r)
    if n < 0:
        return False
    base = q[j] * (q[j] + q[j + 1]) * 9 ** (j - r - 2)
    return shifted_gt(n, q[r + 1] ** 4, base**4)


def cond3_fails(q: list[int], j: int) -> bool:
    exponent = q[j] - 3 * q[j - 1]
    if exponent < 0:
        return True
    rhs = 49**4 * q[j + 1] ** 4
    lo, hi = log2_3_interval()
    low_power = exponent * lo
    high_power = exponent * hi
    rhs_bits = rhs.bit_length()
    if low_power >= rhs_bits:
        return False
    if high_power < rhs_bits - 1:
        return True
    if exponent.bit_length() <= 21:
        return 3**exponent < rhs
    raise RuntimeError(f"independent Cond_3 enclosure is undecided at j={j}")


def determinant_data(
    p: list[int], q: list[int], r: int, j: int
) -> tuple[int, int, int]:
    d = abs(p[r] * q[j] - p[j] * q[r])
    if d <= 0:
        raise AssertionError("determinant must be positive")
    h = math.gcd((1 << d) - 1, 3**d - 1)
    d_r = (pow(2, p[r], h) - pow(3, q[r], h)) % h if h > 1 else 0
    d_j = (pow(2, p[j], h) - pow(3, q[j], h)) % h if h > 1 else 0
    return d, h, math.gcd(h, math.gcd(d_r, d_j))
