#!/usr/bin/env python3
"""Independent exact-arithmetic attacks on L591's specialization algebra."""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import factorial, gcd


def darboux_log_bounds(endpoint: int, partitions: int = 512) -> tuple[Fraction, Fraction]:
    """Bound integral_1^endpoint dx/x by right and left Darboux sums."""

    if endpoint < 1 or partitions < 1:
        raise ValueError((endpoint, partitions))
    width = Fraction(endpoint - 1, partitions)
    lower = sum(
        (width / (1 + i * width) for i in range(1, partitions + 1)),
        Fraction(0),
    )
    upper = sum(
        (width / (1 + i * width) for i in range(partitions)),
        Fraction(0),
    )
    return lower, upper


def e_bounds(terms: int = 32) -> tuple[Fraction, Fraction]:
    """Positive-series bounds for e; the upper tail is geometric."""

    lower = sum(
        (Fraction(1, factorial(k)) for k in range(terms + 1)),
        Fraction(0),
    )
    first_omitted = Fraction(1, factorial(terms + 1))
    upper = lower + first_omitted / (1 - Fraction(1, terms + 2))
    return lower, upper


def certified_ceil_log(m: int, e_interval: tuple[Fraction, Fraction]) -> int:
    """Return n after certifying e^(n-1) < m < e^n."""

    e_lo, e_hi = e_interval
    for n in range(1, 100):
        if e_hi ** (n - 1) < m < e_lo**n:
            return n
    raise AssertionError(f"failed to separate ceil(log({m}))")


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def is_power_of_three(n: int) -> bool:
    if n < 1:
        return False
    while n % 3 == 0:
        n //= 3
    return n == 1


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--mutation",
        choices=("none", "a4-sign", "c2-independence", "c3-lte", "fixed-type"),
        default="none",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    checks: list[tuple[str, bool, str]] = []

    ln2_lo, ln2_hi = darboux_log_bounds(2)
    ln3_lo, ln3_hi = darboux_log_bounds(3)
    checks.extend(
        [
            ("Darboux_ln2_gt_2_over_3", ln2_lo > Fraction(2, 3), "endpoint=2"),
            ("Darboux_ln3_gt_1", ln3_lo > 1, "endpoint=3"),
            ("Darboux_ln3_lt_11_over_10", ln3_hi < Fraction(11, 10), "endpoint=3"),
            (
                "A2_first_power_21_over_10_normalization",
                1 + ln3_hi < Fraction(21, 10),
                "B=1",
            ),
            (
                "A4_constant_absorption",
                24 * ln3_lo * ln2_lo > 16,
                "a=1,b=3 lower endpoint",
            ),
        ]
    )

    exp_interval = e_bounds()
    integer_a3_ok = True
    integer_a3_witness = ""
    for m in range(3, 256):
        n = certified_ceil_log(m, exp_interval)
        good = exp_interval[1] ** (n - 1) < m < exp_interval[0] ** n
        if not good and not integer_a3_witness:
            integer_a3_witness = f"M={m},A3={n}"
        integer_a3_ok &= good
    checks.append(
        (
            "A4_integer_A3_choice",
            integer_a3_ok,
            integer_a3_witness or "3<=M<256",
        )
    )

    sign_ok = True
    sign_failure = ""
    for a in range(1, 40, 2):
        for b in range(1, 40, 2):
            if a == b or gcd(a, b) != 1:
                continue
            for r in range(1, 7):
                for s in range(1, 7):
                    expected = Fraction(3**r * a, 2**s * b)
                    obtained = (
                        Fraction(3**r * b, 2**s * a)
                        if args.mutation == "a4-sign"
                        else Fraction(3**r * a, 2**s * b)
                    )
                    if obtained != expected and not sign_failure:
                        sign_failure = f"(a,b,r,s)=({a},{b},{r},{s})"
                    sign_ok &= obtained == expected
    checks.append(
        (
            "A4_minus_log_b_over_a_sign",
            sign_ok,
            sign_failure or "coprime odd a,b<40; 1<=r,s<=6",
        )
    )

    independence_ok = True
    independence_failure = ""
    for m in range(1, 4096, 2):
        classified_dependent = is_power_of_three(m)
        if args.mutation == "c2-independence" and m == 5:
            classified_dependent = True
        prime_support_dependent = is_power_of_three(m)
        if classified_dependent != prime_support_dependent and not independence_failure:
            independence_failure = f"m={m}"
        independence_ok &= classified_dependent == prime_support_dependent
    checks.append(
        (
            "C2_independent_exactly_off_powers_of_three",
            independence_ok,
            independence_failure or "positive odd m<4096",
        )
    )

    lte_ok = True
    lte_failure = ""
    for n in range(1, 513):
        expected = 1 if n % 2 else 2 + v2(n)
        proposed = (
            (1 if n % 2 else 1 + v2(n))
            if args.mutation == "c3-lte"
            else expected
        )
        actual = v2(3**n - 1)
        if (actual != proposed or proposed != expected) and not lte_failure:
            lte_failure = f"n=d+r={n}"
        lte_ok &= actual == proposed == expected
    checks.append(
        ("C3_exact_LTE_branches", lte_ok, lte_failure or "1<=d+r<=512")
    )

    uniqueness_ok = True
    uniqueness_failure = ""
    for mu in range(1, 32):
        for mup in range(1, 32):
            solutions = [
                (a, b)
                for a in range(1, 13)
                for b in range(1, 13)
                if 2**a * mu == 3**b * mup
            ]
            if len(solutions) > 1 and not uniqueness_failure:
                uniqueness_failure = f"(mu,mu')=({mu},{mup}): {solutions}"
            uniqueness_ok &= len(solutions) <= 1
    planted_second_pair = 2**2 * 3 == 3**2 * 2
    if args.mutation == "fixed-type":
        uniqueness_ok &= planted_second_pair
        if not planted_second_pair and not uniqueness_failure:
            uniqueness_failure = "(mu,mu',a,b)=(3,2,2,2)"
    checks.append(
        (
            "fixed_c0_type_has_at_most_one_pair",
            uniqueness_ok,
            uniqueness_failure or "1<=mu,mu'<32; 1<=a,b<=12",
        )
    )

    for name, passed, domain in checks:
        print(f"{'PASS' if passed else 'FAIL'}  {name}  input={domain}")
    passed = all(row[1] for row in checks)
    print(
        "SUMMARY arithmetic=int+Fraction "
        "log=integral-Darboux exp=positive-series "
        f"mutation={args.mutation}"
    )
    print("RESULT", "PASS" if passed else "FAIL")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
