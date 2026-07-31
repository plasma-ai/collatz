#!/usr/bin/env python3
"""Exact primitives for the independent lot-5 verifier.

The continued-fraction route is deliberately disjoint from the author's
positive-atanh route:

    ln(2)   = sum_{n>=1} 1/(n 2^n),
    ln(3/2) = sum_{n>=1} (-1)^(n+1)/(n 2^n).

The first series uses a geometric majorant and the second the alternating
remainder theorem.  All decisions use integers or ``Fraction``.
"""

from __future__ import annotations

import math
from fractions import Fraction
from functools import lru_cache
from pathlib import Path


PIN = "95fc8d11302a29f2171f09b9a0c0d9e8fedb5c4d"
DOOR_REL = Path(
    "math/g0_cycles/L372_area1_shell/doors/"
    "area_r_usable_depth_collapse"
)
PAGE_REL = DOOR_REL / "hr_geometric_gap.md"
EVIDENCE_REL = DOOR_REL / "evidence/depth_free"


@lru_cache(maxsize=None)
def log2_3_interval(terms: int = 800) -> tuple[Fraction, Fraction]:
    if terms <= 0 or terms % 2:
        raise ValueError("terms must be a positive even integer")
    ln2 = Fraction(0)
    ln32 = Fraction(0)
    power = 2
    for n in range(1, terms + 1):
        term = Fraction(1, n * power)
        ln2 += term
        ln32 += term if n % 2 else -term
        power <<= 1
    ln2_lo = ln2
    ln2_hi = ln2 + Fraction(1, (terms + 1) * (1 << terms))
    ln32_lo = ln32
    ln32_hi = ln32 + Fraction(1, (terms + 1) * (1 << (terms + 1)))
    lo = (ln2_lo + ln32_lo) / ln2_hi
    hi = (ln2_hi + ln32_hi) / ln2_lo
    if not 1 < lo < hi < 2:
        raise AssertionError("malformed logarithm enclosure")
    return lo, hi


def cf_prefix(value: Fraction, count: int) -> list[int]:
    n, d = value.numerator, value.denominator
    out: list[int] = []
    for _ in range(count):
        a, r = divmod(n, d)
        out.append(a)
        if not r:
            break
        n, d = d, r
    return out


@lru_cache(maxsize=None)
def certified_digits(count: int = 120) -> tuple[list[int], int]:
    lo, hi = log2_3_interval()
    left = cf_prefix(lo, count + 40)
    right = cf_prefix(hi, count + 40)
    common: list[int] = []
    for a, b in zip(left, right):
        if a != b:
            break
        common.append(a)
    if len(common) < count:
        raise AssertionError(f"only {len(common)} digits certified")
    return common[:count], len(common)


def convergents(digits: list[int]) -> tuple[list[int], list[int]]:
    pm2, pm1 = 0, 1
    qm2, qm1 = 1, 0
    p: list[int] = []
    q: list[int] = []
    for a in digits:
        pn = a * pm1 + pm2
        qn = a * qm1 + qm2
        p.append(pn)
        q.append(qn)
        pm2, pm1 = pm1, pn
        qm2, qm1 = qm1, qn
    return p, q


def fibonacci(n: int) -> int:
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def matrix_mul(
    a: tuple[int, int, int, int], b: tuple[int, int, int, int]
) -> tuple[int, int, int, int]:
    return (
        a[0] * b[0] + a[1] * b[2],
        a[0] * b[1] + a[1] * b[3],
        a[2] * b[0] + a[3] * b[2],
        a[2] * b[1] + a[3] * b[3],
    )


def matrix_pow(
    a: tuple[int, int, int, int], n: int
) -> tuple[int, int, int, int]:
    out = (1, 0, 0, 1)
    while n:
        if n & 1:
            out = matrix_mul(out, a)
        a = matrix_mul(a, a)
        n >>= 1
    return out


def word_matrix(word: tuple[int, ...] | list[int]) -> tuple[int, int, int, int]:
    out = (1, 0, 0, 1)
    for digit in word:
        out = matrix_mul(out, (digit, 1, 1, 0))
    return out


def perron_data(word: tuple[int, ...] | list[int]) -> tuple[int, int, int]:
    m = word_matrix(word)
    trace = m[0] + m[3]
    det = m[0] * m[3] - m[1] * m[2]
    x = 1 << len(word)
    return trace, det, x * x - trace * x + det


def phi_power_gt_two(n: int, p: int) -> bool:
    """Decide phi**n > 2**p by one exact integer squaring.

    ``phi**n = (L_n + F_n sqrt(5))/2``.  The comparison is reduced to
    the sign of ``5 F_n^2 - (2^(p+1)-L_n)^2`` when needed.
    """

    fn = fibonacci(n)
    fnm1 = fibonacci(n - 1) if n else 1
    lucas = fn + 2 * fnm1
    rhs = (1 << (p + 1)) - lucas
    if rhs <= 0:
        return True
    return 5 * fn * fn > rhs * rhs


def constant_k_bracket() -> tuple[Fraction, Fraction]:
    """Certify 8.8116 < (2+log2(phi))/(1-log2(phi)) < 8.8119."""

    lower = Fraction(88116, 10000)
    upper = Fraction(88119, 10000)
    # K > k iff log2(phi) > (k-2)/(k+1).
    lr = (lower - 2) / (lower + 1)
    ur = (upper - 2) / (upper + 1)
    if not phi_power_gt_two(lr.denominator, lr.numerator):
        raise AssertionError("lower K bracket failed")
    if phi_power_gt_two(ur.denominator, ur.numerator):
        raise AssertionError("upper K bracket failed")
    return lower, upper


def sqrt_upper(n: int, scale: int) -> int:
    lo = math.isqrt(n * scale * scale)
    if lo * lo == n * scale * scale:
        return lo
    return lo + 1
