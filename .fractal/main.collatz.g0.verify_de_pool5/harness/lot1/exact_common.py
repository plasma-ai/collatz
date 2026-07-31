#!/usr/bin/env python3
"""Exact-rational primitives for the lot-1 independent reproduction."""

from __future__ import annotations

from fractions import Fraction
from functools import lru_cache


def ln_atanh_bounds(x: Fraction, terms: int) -> tuple[Fraction, Fraction]:
    """Return rigorous bounds for ln(x), for 1 <= x <= 2.

    With z=(x-1)/(x+1),
      ln(x)=2*sum_{k>=0} z^(2k+1)/(2k+1).
    The omitted positive tail is at most
      2*z^(2N+1)/((2N+1)*(1-z^2)).
    """
    if not (Fraction(1) <= x <= Fraction(2)):
        raise ValueError(f"atanh log input outside [1,2]: {x}")
    z = (x - 1) / (x + 1)
    z2 = z * z
    power = z
    partial = Fraction(0)
    for k in range(terms):
        partial += power / (2 * k + 1)
        power *= z2
    lower = 2 * partial
    if z == 0:
        return lower, lower
    tail = 2 * z ** (2 * terms + 1) / (
        (2 * terms + 1) * (1 - z2)
    )
    return lower, lower + tail


def alpha_bounds(terms: int = 64) -> tuple[Fraction, Fraction]:
    """Enclose log_2(3) as 1 + ln(3/2)/ln 2."""
    l32, u32 = ln_atanh_bounds(Fraction(3, 2), terms)
    l2, u2 = ln_atanh_bounds(Fraction(2), terms)
    if l2 <= 0:
        raise ArithmeticError("nonpositive lower bound for ln 2")
    return 1 + l32 / u2, 1 + u32 / l2


def common_cf_prefix(
    lower: Fraction, upper: Fraction, count: int
) -> list[int]:
    """Return `count` CF digits common to every x in [lower, upper].

    Failure to decide a digit raises rather than treating a precision artifact
    as a certificate.
    """
    if not (0 < lower < upper):
        raise ValueError("invalid continued-fraction interval")
    out: list[int] = []
    lo, hi = lower, upper
    while len(out) < count:
        a = lo.numerator // lo.denominator
        b = hi.numerator // hi.denominator
        if a != b:
            raise ArithmeticError(
                f"CF interval undecided at digit {len(out)}: floors {a}, {b}"
            )
        out.append(a)
        lo_rem = lo - a
        hi_rem = hi - a
        if lo_rem <= 0 or hi_rem <= 0:
            raise ArithmeticError("CF endpoint reached an integer")
        lo, hi = 1 / hi_rem, 1 / lo_rem
    return out


def certified_cf_digits(count: int) -> tuple[list[int], tuple[Fraction, Fraction], int]:
    """Derive a certified CF prefix, increasing a bounded series budget."""
    for terms in (24, 32, 48, 64, 96, 128):
        bounds = alpha_bounds(terms)
        try:
            return common_cf_prefix(*bounds, count), bounds, terms
        except ArithmeticError:
            continue
    raise ArithmeticError(
        f"atanh enclosure failed to certify {count} CF digits by 128 terms"
    )


def ladder(max_index: int):
    """Return certified digits and convergent dictionaries through max_index."""
    digits, abounds, terms = certified_cf_digits(max_index + 1)
    p = {-1: 1, 0: digits[0]}
    q = {-1: 0, 0: 1}
    for n in range(1, max_index + 1):
        p[n] = digits[n] * p[n - 1] + p[n - 2]
        q[n] = digits[n] * q[n - 1] + q[n - 2]
    return digits, p, q, abounds, terms


def coefficients(digits, p, q, max_index: int):
    """Build A_n,B_n,H_n from the statement, using only integers."""
    A, B, H = {}, {}, {}
    for n in range(2, max_index + 1):
        a = digits[n]
        H[n] = sum(
            pow(3, (a - 1 - t) * q[n - 1]) * (1 << (t * p[n - 1]))
            for t in range(a)
        )
        A[n] = pow(3, q[n - 2]) * H[n]
        B[n] = 1 << (a * p[n - 1])
    return A, B, H


def continuants(A, B, max_index: int):
    K = {}
    for r in range(0, max_index - 1):
        row = {r: 0, r + 1: 1}
        for n in range(r + 2, max_index + 1):
            row[n] = A[n] * row[n - 1] + B[n] * row[n - 2]
        K[r] = row
    return K


class Log2Oracle:
    """Directed exact-rational log2 enclosures for positive integers."""

    def __init__(self, *, terms: int = 56, top_bits: int = 160):
        if terms <= 0 or top_bits < 16:
            raise ValueError("invalid fixed enclosure budget")
        self.terms = terms
        self.top_bits = top_bits
        self.ln2 = ln_atanh_bounds(Fraction(2), terms)
        if self.ln2[0] <= 0:
            raise ArithmeticError("ln 2 enclosure is not positive")

    @lru_cache(maxsize=None)
    def integer(self, value: int) -> tuple[Fraction, Fraction]:
        if value <= 0:
            raise ValueError("log2 input must be positive")
        exponent = value.bit_length() - 1
        bit_count = exponent + 1
        if bit_count <= self.top_bits:
            xlo = xhi = Fraction(value, 1 << exponent)
        else:
            shift = bit_count - self.top_bits
            head = value >> shift
            denom = 1 << (self.top_bits - 1)
            xlo = Fraction(head, denom)
            xhi = Fraction(head + 1, denom)
        nlo, _ = ln_atanh_bounds(xlo, self.terms)
        _, nhi = ln_atanh_bounds(xhi, self.terms)
        l2, u2 = self.ln2
        return Fraction(exponent) + nlo / u2, Fraction(exponent) + nhi / l2

    def ratio(self, numerator: int, denominator: int) -> tuple[Fraction, Fraction]:
        an, bn = self.integer(numerator)
        ad, bd = self.integer(denominator)
        return an - bd, bn - ad


def interval_sub(
    x: tuple[Fraction, Fraction], y: tuple[Fraction, Fraction]
) -> tuple[Fraction, Fraction]:
    return x[0] - y[1], x[1] - y[0]


def abs_interval(
    interval: tuple[Fraction, Fraction]
) -> tuple[Fraction, Fraction]:
    lo, hi = interval
    if lo >= 0:
        return lo, hi
    if hi <= 0:
        return -hi, -lo
    return Fraction(0), max(-lo, hi)


def decimal_enclosure(
    interval: tuple[Fraction, Fraction], digits: int = 6
) -> str:
    """Format an outward decimal enclosure using integer division only."""
    scale = 10**digits

    def floor_scaled(x: Fraction) -> int:
        return (x.numerator * scale) // x.denominator

    def ceil_scaled(x: Fraction) -> int:
        return -((-x.numerator * scale) // x.denominator)

    def render(n: int) -> str:
        sign = "-" if n < 0 else ""
        n = abs(n)
        whole, frac = divmod(n, scale)
        return f"{sign}{whole}.{frac:0{digits}d}"

    return f"[{render(floor_scaled(interval[0]))}, {render(ceil_scaled(interval[1]))}]"


def rounds_to(
    interval: tuple[Fraction, Fraction], expected: Fraction, places: int
) -> bool:
    half_unit = Fraction(1, 2 * 10**places)
    return expected - half_unit <= interval[0] and interval[1] < expected + half_unit


def nearest_integer_is(
    interval: tuple[Fraction, Fraction], expected: int
) -> bool:
    return (
        Fraction(2 * expected - 1, 2) <= interval[0]
        and interval[1] < Fraction(2 * expected + 1, 2)
    )
