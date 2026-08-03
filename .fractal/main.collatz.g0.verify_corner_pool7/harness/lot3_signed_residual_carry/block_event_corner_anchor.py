#!/usr/bin/env python3
"""Independent block-map algebra and high-precision corner-anchor attack."""

from __future__ import annotations

import argparse
from decimal import Decimal, localcontext
from fractions import Fraction


K = 205632218873398596256
A = 325919355854421968365
T0 = 11235001691093021257301
XSTAR = 17233559145553948757361


def parity_block(h: Fraction, a: int) -> Fraction:
    value = Fraction(3, 2) * h
    for _ in range(a - 1):
        value = (value - 1) / 2
    return value


def event_formula(h: Fraction, a: int, mutate: bool) -> Fraction:
    power = 1 << (a + (1 if mutate else 0))
    return Fraction(3 * h + 2 - power, 1 << a)


def decimal_t(precision: int) -> Decimal:
    with localcontext() as ctx:
        ctx.prec = precision
        ln2 = Decimal(2).ln()
        theta = Decimal(A) - Decimal(K) * Decimal(3).ln() / ln2
        return +(Decimal(1) / ((theta * ln2).exp() - 1))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mutate-block-map", action="store_true")
    parser.add_argument("--mutate-corner-threshold", action="store_true")
    parser.add_argument("--mutate-decimal-floor", action="store_true")
    args = parser.parse_args()

    blocks = 0
    seeds = (
        Fraction(-17, 9),
        Fraction(-1, 3),
        Fraction(0),
        Fraction(1, 7),
        Fraction(17, 12),
        Fraction((1 << 80) + 1, 3**17),
    )
    for a in range(1, 25):
        for h in seeds:
            observed = parity_block(h, a)
            claimed = event_formula(h, a, args.mutate_block_map)
            if observed != claimed:
                raise AssertionError(
                    f"block map mismatch a={a}, h={h}: {observed} != {claimed}"
                )
            inverse = Fraction((1 << a) * (observed + 1) - 2, 3)
            if inverse != h:
                raise AssertionError(f"block inverse mismatch a={a}, h={h}")
            blocks += 1
    for g in range(25):
        u = Fraction(37, 19)
        inverse = u
        for _ in range(g):
            inverse *= Fraction(2, 3)
        if inverse != Fraction(2**g, 3**g) * u:
            raise AssertionError(f"unit-run aggregation mismatch g={g}")

    upper_rhs = T0 if args.mutate_corner_threshold else 2 * T0
    if not XSTAR + 1 < upper_rhs:
        raise AssertionError(
            f"corner upper threshold failed: {XSTAR+1} !< {upper_rhs}"
        )
    if not (T0 + 2 < (1 << 74) and A - 74 > K):
        raise AssertionError("exact wide-margin bridge for Delta > 2^K failed")

    floors = []
    fractions = []
    for precision in (300, 500, 800, 1000):
        t = decimal_t(precision)
        floors.append(int(t))
        fractions.append(t - Decimal(int(t)))
    expected_floor = T0 + (1 if args.mutate_decimal_floor else 0)
    if any(value != expected_floor for value in floors):
        raise AssertionError(
            f"Decimal floor mismatch floors={floors}, expected={expected_floor}"
        )
    if not all(Decimal("0.43") < value < Decimal("0.45") for value in fractions):
        raise AssertionError(f"corner floor margin unstable: {fractions}")

    print(
        "PASS block_event_map "
        f"{blocks} exact block/ inverse pairs for a=1..24; unit runs g=0..24"
    )
    print(
        "PASS corner_anchor "
        f"X*+1={XSTAR+1}<2t0={2*T0}; floor(T)=t0 at precisions "
        "300/500/800/1000 with fractional margin in (0.43,0.45)"
    )
    print(
        "PASS delta_bridge conditional on certified floor(T): "
        "T+1<t0+2<2^74 and A-74>K imply Delta=2^A/(T+1)>2^K"
    )


if __name__ == "__main__":
    main()
