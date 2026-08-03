#!/usr/bin/env python3
"""Independent exact audit of the THETA R1/R2 growing-gap core.

This deliberately avoids the author's modular-residue/probe route.  It uses
``fractions.Fraction`` to compare the block series coefficient by coefficient,
and integer power inequalities to bracket every real constant that enters a
decision.  No floating-point value is computed.
"""

from __future__ import annotations

import argparse
from fractions import Fraction


def run_contribution(start: int, odd_before: int, depth: int) -> Fraction:
    """Contribution of one all-one run to -nu, directly per odd position."""
    return sum(
        (Fraction(2) ** (start + t)) / (Fraction(3) ** (odd_before + t + 1))
        for t in range(depth)
    )


def finite_identity(d0: int, g0: int, c: int, h: int, blocks: int,
                    bad_coefficient: bool = False) -> bool:
    """Compare a finite direct run sum with the independently telescoped form."""
    ds = [d0 + c * j for j in range(blocks)]
    gs = [g0 + h * j for j in range(blocks)]
    starts: list[int] = []
    odds: list[int] = []
    r = a = 0
    for d, g in zip(ds, gs):
        starts.append(r)
        odds.append(a)
        r += d + g
        a += d

    direct = -sum(
        (run_contribution(starts[j], odds[j], ds[j]) for j in range(blocks)),
        Fraction(0),
    )

    rho = Fraction(2 ** (d0 + g0), 3 ** d0)
    q = Fraction(3 ** c, 2 ** (c + h))
    coeff = Fraction(1, 2 ** (g0 + (1 if bad_coefficient else 0)))

    # j=1,...,blocks-1 corresponds to n=j-1 in the two theta sums.
    first = second = Fraction(0)
    for n in range(blocks - 1):
        triangular = n * (n + 1) // 2
        first += rho**n * q ** (-triangular)
        second += (rho / (2**h)) ** n * q ** (-triangular)

    # A finite block regrouping has one terminal boundary term.  It vanishes
    # 2-adically in the infinite word, but including it makes this comparison
    # an exact rational identity rather than a modular approximation.
    e_blocks = rho**blocks * q ** (-(blocks * (blocks - 1) // 2))
    boundary = Fraction(1, 2 ** gs[-1]) * e_blocks
    regrouped = -1 - rho * (first - coeff * second) + boundary
    return direct == regrouped


def exact_constant_bracket() -> tuple[Fraction, Fraction, Fraction, Fraction]:
    """Certified brackets for theta* and log_2(3)-1 by integer powers."""
    sqrt_lo = Fraction(4_123_105, 1_000_000)
    sqrt_hi = Fraction(4_123_106, 1_000_000)
    assert sqrt_lo * sqrt_lo < 17 < sqrt_hi * sqrt_hi

    log_lo = Fraction(1_584_962, 1_000_000)
    log_hi = Fraction(1_584_963, 1_000_000)
    assert 2**1_584_962 < 3**1_000_000 < 2**1_584_963

    theta_lo = (sqrt_lo - 1) * log_lo / 4 - 1
    theta_hi = (sqrt_hi - 1) * log_hi / 4 - 1
    upper_lo = log_lo - 1
    upper_hi = log_hi - 1
    return theta_lo, theta_hi, upper_lo, upper_hi


def membership_instance(d0: int, g0: int, c: int, h: int,
                        require_corridor: bool = True) -> bool:
    """Exact schedule-side pd/H1/DIV* checks, without realizing an orbit."""
    theta_lo, theta_hi, _, _ = exact_constant_bracket()
    del theta_lo
    ratio = Fraction(h, c)
    above_theta = ratio > theta_hi
    below_div = 3**c > 2 ** (c + h)  # exactly h/c < log_2(3)-1
    if require_corridor and not (above_theta and below_div):
        return False

    # The page's exact pd onset: K=1 is necessary, and monotonic schedules
    # make the same inequality sufficient for every K>=1.
    for j in range(24):
        dj, gj = d0 + c * j, g0 + h * j
        jstar_condition = 2 * (dj + gj) >= 3 * c
        tests = []
        for k in range(1, 25):
            elapsed = sum(
                d0 + c * i + g0 + h * i for i in range(j, j + k)
            )
            tests.append(3 * c * k <= 2 * elapsed)
        if all(tests) != jstar_condition:
            return False

    # The displayed clearance lower bound is an increasing affine function.
    qbounds = [
        3 * (d0 + c * (j + 1)) - 2 * (g0 + h * j) for j in range(40)
    ]
    if not all(x < y for x, y in zip(qbounds, qbounds[1:])):
        return False

    # At run starts P=3^A/2^r.  The corridor inequality makes its block
    # multiplier eventually >1; verify a long exact tail and unbounded growth.
    a = r = 0
    p_values: list[Fraction] = []
    for j in range(80):
        p_values.append(Fraction(3**a, 2**r))
        a += d0 + c * j
        r += d0 + c * j + g0 + h * j
    if not all(p_values[j + 1] > p_values[j] for j in range(40, 79)):
        return False
    return p_values[-1] > 2**100


def r2_signature(c: int, h: int) -> tuple[str, Fraction]:
    """Data on which gamma depends, modulo the common logarithm factor."""
    branch = "numerator-height" if 3**c > 2 ** (c + h) else "denominator-height"
    return branch, Fraction(h, c)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--negative-control",
        choices=("identity", "threshold", "membership", "r2"),
    )
    args = parser.parse_args()
    failures: list[str] = []

    grid = [(1, 1, 2, 1), (4, 1, 3, 1), (2, 3, 7, 2), (3, 2, 5, 2)]
    for params in grid:
        bad = args.negative_control == "identity" and params == grid[0]
        if not finite_identity(*params, blocks=7, bad_coefficient=bad):
            failures.append(f"R1(a) exact finite identity at {params}")
    print(f"R1(a): exact Fraction regrouping checked on {len(grid)} inputs")

    theta_lo, theta_hi, upper_lo, upper_hi = exact_constant_bracket()
    decimal_theta = Fraction(2_375_013, 10_000_000)
    if not theta_lo < decimal_theta < theta_hi < upper_lo < upper_hi:
        failures.append("R1(b) threshold bracket/order")
    print(
        "R1(b): theta* bracket = "
        f"({theta_lo}, {theta_hi}); upper bracket = ({upper_lo}, {upper_hi})"
    )

    member_params = grid if args.negative_control != "threshold" else [(1, 1, 5, 1)]
    for params in member_params:
        if not membership_instance(*params):
            failures.append(f"R1(c) corridor membership at {params}")
    if args.negative_control == "membership":
        if not membership_instance(1, 1, 1, 1):
            failures.append("R1(c) deliberately non-DIV input (1,1,1,1)")
    print(f"R1(c): exact schedule checks on {len(member_params)} corridor inputs")

    for c, h in [(2, 1), (5, 1), (3, 2), (1, 1)]:
        for k in (2, 3, 5):
            scaled_h = h * (k if args.negative_control == "r2" and (c, h, k) == (2, 1, 2) else k * k)
            if r2_signature(c, h) != r2_signature(c * k * k, scaled_h):
                failures.append(f"R2 regrouping invariance at (c,h,k)=({c},{h},{k})")
    print("R2: gamma branch and h/c signature invariant under k^2 scaling")

    if failures:
        for item in failures:
            print("FAIL", item)
        print(f"THETA2 CORE RED: {len(failures)} failure(s)")
        return 1
    print("THETA2 CORE GREEN: exact independent checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
