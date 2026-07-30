#!/usr/bin/env python3
"""Certified recomputation of the threshold delta*(M) in L595.

The author evidence never evaluates delta*(M).  This verifier uses rational
intervals for sqrt(3) and every logarithm, then locates the unique crossing by
integer bisection.  No floating-point operation decides a comparison.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from functools import lru_cache
from math import isqrt


Interval = tuple[Fraction, Fraction]
SLOPE = Fraction(19, 30)


def add(x: Interval, y: Interval) -> Interval:
    return x[0] + y[0], x[1] + y[1]


def mul_positive(x: Interval, y: Interval) -> Interval:
    if x[0] < 0 or y[0] < 0:
        raise ValueError("mul_positive received a negative interval")
    return x[0] * y[0], x[1] * y[1]


def div_positive(x: Interval, y: Interval) -> Interval:
    if x[0] < 0 or y[0] <= 0:
        raise ValueError("div_positive domain")
    return x[0] / y[1], x[1] / y[0]


def scale_positive(x: Interval, q: Fraction) -> Interval:
    if q < 0:
        raise ValueError("scale_positive domain")
    return q * x[0], q * x[1]


def power_of_two(k: int) -> Fraction:
    return Fraction(1 << k, 1) if k >= 0 else Fraction(1, 1 << (-k))


def atanh_log_bounds(x: Fraction, terms: int) -> Interval:
    """Bound log(x) for 1 <= x <= 2 by the positive atanh series."""
    if not (Fraction(1) <= x <= Fraction(2)):
        raise ValueError(x)
    z = (x - 1) / (x + 1)
    if z == 0:
        return Fraction(0), Fraction(0)
    z2 = z * z
    term = z
    partial = Fraction(0)
    for j in range(terms):
        partial += term / (2 * j + 1)
        term *= z2
    lower = 2 * partial
    # The omitted denominators are all at least 2*terms+1.
    tail = 2 * term / ((2 * terms + 1) * (1 - z2))
    return lower, lower + tail


@lru_cache(maxsize=None)
def ln2_bounds(terms: int) -> Interval:
    return atanh_log_bounds(Fraction(2), terms)


def ln_bounds(x: Fraction, terms: int) -> Interval:
    """Certified natural-log interval for a positive rational x >= 1."""
    if x < 1:
        raise ValueError("this harness only needs log(x) for x >= 1")
    if x == 1:
        return Fraction(0), Fraction(0)
    k = x.numerator.bit_length() - x.denominator.bit_length()
    while x < power_of_two(k):
        k -= 1
    while x >= power_of_two(k + 1):
        k += 1
    y = x / power_of_two(k)
    local = atanh_log_bounds(y, terms)
    base = ln2_bounds(terms)
    if k >= 0:
        return local[0] + k * base[0], local[1] + k * base[1]
    return local[0] + k * base[1], local[1] + k * base[0]


def log2_bounds(x: Fraction, terms: int) -> Interval:
    return div_positive(ln_bounds(x, terms), ln2_bounds(terms))


@lru_cache(maxsize=None)
def sqrt3_bounds(digits: int) -> Interval:
    scale = 10**digits
    root = isqrt(3 * scale * scale)
    return Fraction(root, scale), Fraction(root + 1, scale)


def constant_bounds(m: int, terms: int) -> tuple[Interval, Interval]:
    """Return (log2(M), C_M), using L591's explicit C_A = 24*K_3."""
    if m < 1:
        raise ValueError(m)
    ln_m = ln_bounds(Fraction(m), terms)
    log2_m = div_positive(ln_m, ln2_bounds(terms))
    if m == 1:
        height = (Fraction(4, 25), Fraction(4, 25))
    else:
        # log(2) > 0.16, so max(log M, 0.16) = log M for M >= 2.
        height = ln_m
    # 3^(9/2) = 81*sqrt(3).
    rational_part = Fraction(24 * 7 * 30**6 * 81, 5)
    c_a = scale_positive(sqrt3_bounds(90), rational_part)
    c_m = mul_positive(c_a, ln_bounds(Fraction(3), terms))
    c_m = mul_positive(c_m, ln2_bounds(terms))
    c_m = mul_positive(c_m, height)
    return log2_m, c_m


def rhs_bounds(m: int, delta: int, terms: int) -> Interval:
    log2_m, c_m = constant_bounds(m, terms)
    first_arg = add(
        (Fraction(317 * delta, 200) + 1,) * 2,
        log2_m,
    )
    first_arg = scale_positive(first_arg, Fraction(87, 50))
    first = log2_bounds_interval(first_arg, terms)

    second_arg = add(
        (Fraction(240 * delta + 284),) * 2,
        scale_positive(log2_m, Fraction(150)),
    )
    # log_2(e*x) = (1 + log x)/log 2.
    ln_second = (
        1 + ln_bounds(second_arg[0], terms)[0],
        1 + ln_bounds(second_arg[1], terms)[1],
    )
    second = div_positive(ln_second, ln2_bounds(terms))
    return add(first, mul_positive(c_m, second))


def log2_bounds_interval(x: Interval, terms: int) -> Interval:
    if x[0] < 1:
        raise ValueError(x)
    lower = log2_bounds(x[0], terms)[0]
    upper = log2_bounds(x[1], terms)[1]
    return lower, upper


def derivative_bounds(m: int, delta: int, terms: int) -> Interval:
    """Derivative of the right side with respect to real delta."""
    log2_m, c_m = constant_bounds(m, terms)
    den1 = add(
        (Fraction(317 * delta, 200) + 1,) * 2,
        log2_m,
    )
    den2 = add(
        (Fraction(240 * delta + 284),) * 2,
        scale_positive(log2_m, Fraction(150)),
    )
    t1 = div_positive(
        (Fraction(317, 200), Fraction(317, 200)), den1
    )
    t2 = mul_positive(
        c_m,
        div_positive((Fraction(240), Fraction(240)), den2),
    )
    return div_positive(add(t1, t2), ln2_bounds(terms))


def relation(m: int, delta: int, terms: int) -> int:
    """Return -1 for certified failure, +1 for certified success, 0 unknown."""
    lhs = SLOPE * delta
    rhs = rhs_bounds(m, delta, terms)
    if lhs < rhs[0]:
        return -1
    if lhs >= rhs[1]:
        return 1
    return 0


def decided_relation(m: int, delta: int) -> tuple[int, int]:
    for terms in (36, 52, 72, 96, 128):
        rel = relation(m, delta, terms)
        if rel:
            return rel, terms
    raise RuntimeError(f"log interval did not decide M={m}, delta={delta}")


def delta_star(m: int) -> tuple[int, int, int]:
    rel1, terms1 = decided_relation(m, 1)
    if rel1 != -1:
        raise AssertionError(f"unique-crossing precondition failed at M={m}")
    lo, hi = 1, 2
    terms_used = terms1
    doublings = 0
    while True:
        rel, terms = decided_relation(m, hi)
        terms_used = max(terms_used, terms)
        if rel == 1:
            break
        lo, hi = hi, 2 * hi
        doublings += 1
        if doublings > 256:
            raise RuntimeError("doubling cap exhausted")
    while hi - lo > 1:
        mid = (lo + hi) // 2
        rel, terms = decided_relation(m, mid)
        terms_used = max(terms_used, terms)
        if rel == 1:
            hi = mid
        else:
            lo = mid
    before, terms_before = decided_relation(m, hi - 1)
    at, terms_at = decided_relation(m, hi)
    terms_used = max(terms_used, terms_before, terms_at)
    deriv = derivative_bounds(m, hi, max(terms_used, 52))
    if before != -1 or at != 1 or deriv[1] >= SLOPE:
        raise AssertionError(
            (m, hi, before, at, deriv[1] >= SLOPE)
        )
    # Each term in the derivative is positive and strictly decreasing in
    # delta.  Hence derivative < slope at hi proves the inequality forever
    # after hi; failure at hi-1 proves minimality.
    return hi, terms_used, doublings


def parse_m_values(text: str) -> list[int]:
    values = [int(part) for part in text.split(",") if part]
    if not values or any(value < 1 for value in values):
        raise argparse.ArgumentTypeError("need comma-separated M >= 1")
    return values


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--m-values", type=parse_m_values, default=[1, 3, 9])
    parser.add_argument(
        "--target-shift",
        type=int,
        default=0,
        help="negative control: shift each certified minimal target",
    )
    args = parser.parse_args()

    failures = 0
    for m in args.m_values:
        delta, terms, doublings = delta_star(m)
        reported_target = delta + args.target_shift
        target_ok = reported_target == delta
        failures += int(not target_ok)
        print(
            f"{'PASS' if target_ok else 'FAIL'}  M={m}"
            f" delta_star={delta} reported_target={reported_target}"
            f" rational_log_terms={terms} doublings={doublings}"
            " certificate=fail_at_delta_minus_1,pass_at_delta,"
            "derivative_below_19_over_30"
        )
    print("arithmetic=Fraction+integer_sqrt; floating_point_decisions=0")
    print("RESULT", "GREEN" if failures == 0 else "RED")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
