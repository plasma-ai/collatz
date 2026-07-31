#!/usr/bin/env python3
"""Exact primitives for the lot-3 disjoint frame-rule reproduction."""

from __future__ import annotations

from fractions import Fraction


def log_bounds(x: Fraction, terms: int) -> tuple[Fraction, Fraction]:
    """Enclose ln(x) by a positive atanh series, for 1 <= x <= 2."""
    if not (Fraction(1) <= x <= Fraction(2)):
        raise ValueError("log input outside [1,2]")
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


def alpha_interval(terms: int) -> tuple[Fraction, Fraction]:
    """Enclose log_2(3) as 1 + ln(3/2)/ln(2)."""
    l32, u32 = log_bounds(Fraction(3, 2), terms)
    l2, u2 = log_bounds(Fraction(2), terms)
    if l2 <= 0:
        raise ArithmeticError("nonpositive lower enclosure for ln(2)")
    return 1 + l32 / u2, 1 + u32 / l2


def common_digits(
    lower: Fraction, upper: Fraction, count: int
) -> list[int]:
    """Extract a CF prefix common to every number in [lower,upper]."""
    if not (0 < lower < upper):
        raise ValueError("bad continued-fraction interval")
    lo, hi = lower, upper
    out: list[int] = []
    while len(out) < count:
        a = lo.numerator // lo.denominator
        b = hi.numerator // hi.denominator
        if a != b:
            raise ArithmeticError(
                f"undecided CF digit {len(out)}: endpoint floors {a},{b}"
            )
        out.append(a)
        lo -= a
        hi -= a
        if lo <= 0 or hi <= 0:
            raise ArithmeticError("continued-fraction endpoint became integral")
        lo, hi = 1 / hi, 1 / lo
    return out


def certified_ladder(
    max_index: int,
) -> tuple[
    list[int],
    dict[int, int],
    dict[int, int],
    tuple[Fraction, Fraction],
    int,
]:
    """Certify digits/convergents, raising at the fixed series cap."""
    for terms in (32, 48, 64, 96, 128, 192):
        bounds = alpha_interval(terms)
        try:
            digits = common_digits(*bounds, max_index + 1)
            break
        except ArithmeticError:
            continue
    else:
        raise ArithmeticError("CF prefix undecided by 192 atanh terms")
    p = {-1: 1, 0: digits[0]}
    q = {-1: 0, 0: 1}
    for n in range(1, max_index + 1):
        p[n] = digits[n] * p[n - 1] + p[n - 2]
        q[n] = digits[n] * q[n - 1] + q[n - 2]
    return digits, p, q, bounds, terms


def mechanical_height(
    s: int, alpha: tuple[Fraction, Fraction]
) -> int:
    """Certify E_s=floor(alpha*(s+1))-1 from both endpoints."""
    lo, hi = alpha
    scale = s + 1
    a = (lo.numerator * scale) // lo.denominator
    b = (hi.numerator * scale) // hi.denominator
    if a != b:
        raise ArithmeticError(
            f"height {s} undecided: endpoint floors {a},{b}"
        )
    return a - 1


def height_table(
    last: int, alpha: tuple[Fraction, Fraction]
) -> list[int]:
    return [mechanical_height(s, alpha) for s in range(last + 1)]


def coefficients(
    digits: list[int],
    p: dict[int, int],
    q: dict[int, int],
    max_index: int,
) -> tuple[dict[int, int], dict[int, int]]:
    """Build the stated A_n,B_n integers directly."""
    A: dict[int, int] = {}
    B: dict[int, int] = {}
    for n in range(2, max_index + 1):
        a = digits[n]
        h = sum(
            3 ** ((a - 1 - t) * q[n - 1])
            * (1 << (t * p[n - 1]))
            for t in range(a)
        )
        A[n] = 3 ** q[n - 2] * h
        B[n] = 1 << (a * p[n - 1])
    return A, B


def matching_continuant(
    r: int, j: int, A: dict[int, int], B: dict[int, int]
) -> int:
    """Enumerate path matchings rather than use the target recurrence."""
    vertices = tuple(range(r + 2, j + 1))
    edges = tuple(range(r + 3, j + 1))
    total = 0
    for mask in range(1 << len(edges)):
        chosen = [edges[k] for k in range(len(edges)) if mask & (1 << k)]
        if any(
            chosen[k + 1] == chosen[k] + 1
            for k in range(len(chosen) - 1)
        ):
            continue
        incident: set[int] = set()
        weight = 1
        for n in chosen:
            incident.add(n - 1)
            incident.add(n)
            weight *= B[n]
        for n in vertices:
            if n not in incident:
                weight *= A[n]
        total += weight
    return total


def monomial_gt(
    left: tuple[int, int],
    right: tuple[int, int],
    alpha: tuple[Fraction, Fraction],
) -> bool:
    """Certify 2^a 3^b > 2^c 3^d by the alpha enclosure."""
    d2 = left[0] - right[0]
    d3 = left[1] - right[1]
    if d2 == 0 and d3 == 0:
        return False
    lo, hi = alpha
    lower = Fraction(d2) + d3 * (lo if d3 >= 0 else hi)
    upper = Fraction(d2) + d3 * (hi if d3 >= 0 else lo)
    if lower > 0:
        return True
    if upper < 0:
        return False
    raise ArithmeticError(
        f"monomial comparison undecided for exponent delta ({d2},{d3})"
    )


def v2(n: int) -> int:
    n = abs(n)
    if n == 0:
        raise ValueError("v2(0)")
    return (n & -n).bit_length() - 1


def valuation(n: int, prime: int) -> int:
    n = abs(n)
    if n == 0:
        raise ValueError("valuation of zero")
    out = 0
    while n % prime == 0:
        n //= prime
        out += 1
    return out
