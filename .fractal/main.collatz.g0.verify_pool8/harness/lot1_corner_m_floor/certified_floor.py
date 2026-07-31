#!/usr/bin/env python3
"""Certified rational enclosure of the corner-cell floor chain."""

from __future__ import annotations

import argparse
import math
from fractions import Fraction

import mpmath as mp

K = 205632218873398596256
A = 325919355854421968365
T0 = 11235001691093021257301


def atanh_log_bounds(q: Fraction, terms: int = 700) -> tuple[Fraction, Fraction]:
    """Bounds ln(q) by range reduction and an exact atanh series."""
    if q <= 0:
        raise ValueError("log argument must be positive")
    num, den = q.numerator, q.denominator
    e = num.bit_length() - den.bit_length()
    pow2e = Fraction(2**e, 1) if e >= 0 else Fraction(1, 2 ** (-e))
    while q < pow2e:
        e -= 1
        pow2e /= 2
    while q >= 2 * pow2e:
        e += 1
        pow2e *= 2
    r = q / pow2e
    z = (r - 1) / (r + 1)

    def unit_bounds(zz: Fraction) -> tuple[Fraction, Fraction]:
        if zz == 0:
            return Fraction(0), Fraction(0)
        z2 = zz * zz
        power = zz
        total = Fraction(0)
        for n in range(terms):
            total += power / (2 * n + 1)
            power *= z2
        tail = power / ((2 * terms + 1) * (1 - z2))
        return 2 * total, 2 * (total + tail)

    l2_lo, l2_hi = unit_bounds(Fraction(1, 3))
    lr_lo, lr_hi = unit_bounds(z)
    if e >= 0:
        return e * l2_lo + lr_lo, e * l2_hi + lr_hi
    return e * l2_hi + lr_lo, e * l2_lo + lr_hi


def expm1_bounds(lo: Fraction, hi: Fraction, terms: int = 12) -> tuple[Fraction, Fraction]:
    """Positive-argument exp(x)-1 bounds by a power series and ratio tail."""
    if not (0 < lo <= hi < 1):
        raise ValueError("expected 0 < lo <= hi < 1")

    def partial(x: Fraction) -> tuple[Fraction, Fraction]:
        term = x
        total = term
        for k in range(2, terms + 1):
            term = term * x / k
            total += term
        next_term = term * x / (terms + 1)
        tail = next_term / (1 - x / (terms + 2))
        return total, total + tail

    low_partial, _ = partial(lo)
    _, high_upper = partial(hi)
    return low_partial, high_upper


def continued_fraction_from_interval(
    lo: Fraction, hi: Fraction, count: int
) -> list[int]:
    terms: list[int] = []
    for _ in range(count):
        a_lo, a_hi = lo.numerator // lo.denominator, hi.numerator // hi.denominator
        if a_lo != a_hi:
            raise AssertionError("continued-fraction enclosure crossed an integer")
        terms.append(a_lo)
        flo, fhi = lo - a_lo, hi - a_lo
        if flo <= 0:
            raise AssertionError("continued-fraction enclosure hit a boundary")
        lo, hi = 1 / fhi, 1 / flo
    return terms


def convergent(terms: list[int]) -> tuple[int, int]:
    p_nm2, p_nm1 = 0, 1
    q_nm2, q_nm1 = 1, 0
    for a in terms:
        p_nm2, p_nm1 = p_nm1, a * p_nm1 + p_nm2
        q_nm2, q_nm1 = q_nm1, a * q_nm1 + q_nm2
    return p_nm1, q_nm1


def mpmath_snapshot(dps: int) -> tuple[int, mp.mpf, mp.mpf]:
    mp.mp.dps = dps
    delta = mp.log(3, 2)
    d = A * mp.log(2) - K * mp.log(3)
    theta = 1 / mp.expm1(d)
    return int(mp.floor(theta)), theta - mp.floor(theta), delta


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, help="extracted math root (read-route marker)")
    parser.add_argument("--control", action="store_true")
    args = parser.parse_args()
    if not args.root:
        raise AssertionError("explicit extraction root required")

    l2_lo, l2_hi = atanh_log_bounds(Fraction(2))
    l3_lo, l3_hi = atanh_log_bounds(Fraction(3))
    delta_lo, delta_hi = l3_lo / l2_hi, l3_hi / l2_lo
    d_lo = A * l2_lo - K * l3_hi
    d_hi = A * l2_hi - K * l3_lo
    if not (0 < d_lo <= d_hi):
        raise AssertionError("positive linear-form enclosure failed")

    em1_lo, em1_hi = expm1_bounds(d_lo, d_hi)
    theta_lo, theta_hi = 1 / em1_hi, 1 / em1_lo
    floors = (theta_lo.numerator // theta_lo.denominator,
              theta_hi.numerator // theta_hi.denominator)
    expected_t0 = T0 + (1 if args.control else 0)
    if floors != (expected_t0, expected_t0):
        print(f"FAIL floor enclosure floors={floors} expected={expected_t0}")
        return 1

    frac_lo, frac_hi = theta_lo - T0, theta_hi - T0
    if not (Fraction(2, 5) < frac_lo <= frac_hi < Fraction(1, 2)):
        print("FAIL Theta fractional-part enclosure")
        return 1

    terms = continued_fraction_from_interval(delta_lo, delta_hi, 44)
    p43, q43 = convergent(terms)
    if (p43, q43) != (A, K):
        print(f"FAIL convergent got {(p43, q43)}")
        return 1

    # gap = (2/3)^K / (exp(d)-1).  Since K is even,
    # (2/3)^K = (4/9)^(K/2) < 2^(-K/2), while exp(d)-1 > d > 2^-74.
    if not (d_lo > Fraction(1, 2**74) and K // 2 - 74 > 2 and T0 > 2**73):
        print("FAIL exact gap comparison premises")
        return 1
    gap_upper_exponent = -(K // 2) + 74
    # Thus gap < 2^gap_upper_exponent < 1/4 < frac(Theta), so F > t0.

    snapshots = []
    for dps in (80, 250):
        t0, frac, delta = mpmath_snapshot(dps)
        if t0 != T0:
            print(f"FAIL mpmath {dps}-digit floor")
            return 1
        snapshots.append((dps, mp.nstr(frac, 30), mp.nstr(delta, 35)))

    width = theta_hi - theta_lo
    print("PASS certified_floor")
    print(f"  q43={q43} p43={p43}")
    print(f"  theta_floor={T0} frac in ({float(frac_lo):.12f}, {float(frac_hi):.12f})")
    print(f"  rational enclosure width < 10^{math.floor(math.log10(float(width))) if width else '-inf'}")
    print(f"  gap < 2^({gap_upper_exponent}) < 1/4 < frac(Theta); hence ceil(F)=t0+1>Theta")
    for dps, frac, delta in snapshots:
        print(f"  mpmath dps={dps}: frac(Theta)={frac}, delta={delta}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
