#!/usr/bin/env python3
"""Certify L588's corner exponents, linear form, floor, and endpoints."""

from __future__ import annotations

import argparse
from decimal import Decimal, localcontext
from fractions import Fraction as F
from math import factorial


K_CORNER = 205_632_218_873_398_596_256
A_CORNER = 325_919_355_854_421_968_365
EXPECTED_FLOOR = 11_235_001_691_093_021_257_301
WINDOW_MIN = 11_235_001_691_093_021_257_303
X_STAR = 17_233_559_145_553_948_757_361
X_WORD = 8_320_000_000_000_000_000_000


def sci(value: F) -> str:
    with localcontext() as context:
        context.prec = 18
        return f"{Decimal(value.numerator) / Decimal(value.denominator):.12E}"


def atanh_log_bounds(x: F, terms: int = 120) -> tuple[F, F]:
    total = F(0)
    power = x
    square = x * x
    for n in range(terms):
        total += power / (2 * n + 1)
        power *= square
    tail = power / (2 * terms + 1) / (1 - square)
    return 2 * total, 2 * (total + tail)


def interval_cf(interval: tuple[F, F], count: int) -> tuple[list[int], list[int]]:
    lo, hi = interval
    ps: list[int] = []
    qs: list[int] = []
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    for index in range(count):
        a_lo = lo.numerator // lo.denominator
        a_hi = hi.numerator // hi.denominator
        if a_lo != a_hi:
            raise ArithmeticError(f"continued-fraction straddle at {index}")
        a = a_lo
        p, q = a * pm1 + pm2, a * qm1 + qm2
        ps.append(p)
        qs.append(q)
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
        lo, hi = lo - a, hi - a
        lo, hi = 1 / hi, 1 / lo
    return ps, qs


def expm1_bounds(lo: F, hi: F, terms: int = 6) -> tuple[F, F]:
    """Outward exp(z)-1 bounds on 0<lo<=z<=hi<1."""
    if not 0 < lo <= hi < 1:
        raise ValueError("expm1 enclosure requires 0 < lo <= hi < 1")
    lower = sum((lo**n) / factorial(n) for n in range(1, terms + 1))
    partial_hi = sum((hi**n) / factorial(n) for n in range(1, terms + 1))
    first_omitted = hi ** (terms + 1) / factorial(terms + 1)
    # Every subsequent term ratio is at most hi/(terms+2).
    tail = first_omitted / (1 - hi / (terms + 2))
    return lower, partial_hi + tail


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control",
        choices=["decrement-A"],
        help="replace the upper-convergent numerator A by A-1",
    )
    args = parser.parse_args()
    failures: list[str] = []

    ln2 = atanh_log_bounds(F(1, 3))
    ln15 = atanh_log_bounds(F(1, 5))
    alpha = (F(1) + ln15[0] / ln2[1], F(1) + ln15[1] / ln2[0])
    ps, qs = interval_cf(alpha, 44)
    effective_a = A_CORNER - 1 if args.control == "decrement-A" else A_CORNER

    if (qs[43], ps[43]) != (K_CORNER, effective_a):
        failures.append("corner pair is not the certified index-43 convergent")

    lam_lo = (effective_a - K_CORNER) * ln2[0] - K_CORNER * ln15[1]
    lam_hi = (effective_a - K_CORNER) * ln2[1] - K_CORNER * ln15[0]
    floor_lo: int | None = None
    floor_hi: int | None = None
    t_lo: F | None = None
    t_hi: F | None = None
    if not 0 < lam_lo <= lam_hi < 1:
        failures.append("corner linear form is not certified in (0,1)")
    else:
        denominator_lo, denominator_hi = expm1_bounds(lam_lo, lam_hi)
        # Since K>3000 and (2/3)^3<1/2, (2/3)^K<2^-1000.
        correction = F(1, 2**1000)
        t_lo = (1 - correction) / denominator_hi
        t_hi = 1 / denominator_lo
        floor_lo = t_lo.numerator // t_lo.denominator
        floor_hi = t_hi.numerator // t_hi.denominator
        if floor_lo != EXPECTED_FLOOR or floor_hi != EXPECTED_FLOOR:
            failures.append("corner threshold floor differs")
        if not t_lo > F(135, 100) * X_WORD:
            failures.append("1.35 headroom fails")

    endpoint_checks = {
        "least_odd": EXPECTED_FLOOR % 2 == 1 and WINDOW_MIN == EXPECTED_FLOOR + 2,
        "upper_odd": X_STAR % 2 == 1 and WINDOW_MIN <= X_STAR,
        "population": (X_STAR - EXPECTED_FLOOR) // 2
        == 2_999_278_727_230_463_750_030,
        "upper_below_2^74": X_STAR < 2**74,
        "scale_bracket": F(3, 2) ** 125 < WINDOW_MIN <= F(3, 2) ** 126,
    }
    for name, result in endpoint_checks.items():
        if not result:
            failures.append(name)

    print(f"CONTROL={args.control or 'none'}")
    print(f"CF43={qs[43]},{ps[43]} EFFECTIVE_PAIR={K_CORNER},{effective_a}")
    print(f"LAMBDA_INTERVAL=[{sci(lam_lo)},{sci(lam_hi)}]")
    print(f"T_PRIME_FLOORS={floor_lo},{floor_hi}")
    if t_lo is not None and t_hi is not None:
        print(f"T_PRIME_INTERVAL=[{sci(t_lo)},{sci(t_hi)}]")
    print(f"ODD_WINDOW=[{WINDOW_MIN},{X_STAR}]")
    print(f"FAILURES={len(failures)}")
    for failure in failures:
        print(f"FAIL={failure}")
    print(f"VERDICT={'PASS' if not failures else 'FAIL'}")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
