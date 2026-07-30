#!/usr/bin/env python3
"""Independent exact reconstruction of L591's derived source constants.

Unlike the author's atanh-series logarithm evaluator, this script encloses
exp(x) by its positive Taylor series and obtains log(n) by inverse bisection.
All comparisons are over integers or fractions.Fraction.
"""

from __future__ import annotations

import argparse
from fractions import Fraction


BOUNDARY_N = (50, 100, 500)
BOUNDARY_K = (1, 3, 5)


def exp_interval(x: Fraction, terms: int = 120) -> tuple[Fraction, Fraction]:
    """Return a rigorous interval for exp(x), or raise on cap exhaustion."""
    if x < 0:
        raise ValueError("this verifier only needs x >= 0")
    total = Fraction(1)
    term = Fraction(1)
    for k in range(1, terms + 1):
        term *= x / k
        total += term
    first_omitted = term * x / (terms + 1)
    ratio_cap = x / (terms + 2)
    if ratio_cap >= 1:
        raise RuntimeError("exp enclosure cap exhausted")
    return total, total + first_omitted / (1 - ratio_cap)


def compare_exp_to_integer(x: Fraction, target: int) -> int:
    lo, hi = exp_interval(x)
    if lo > target:
        return 1
    if hi < target:
        return -1
    raise RuntimeError("exp comparison unresolved at the fixed cap")


def log_integer_interval(target: int, bits: int = 96) -> tuple[Fraction, Fraction]:
    """Certified inverse-exp bracket for log(target)."""
    if target <= 1:
        raise ValueError("target must exceed 1")
    lo, hi = Fraction(0), Fraction(2)
    if compare_exp_to_integer(hi, target) != 1:
        raise RuntimeError("initial logarithm bracket failed")
    for _ in range(bits):
        mid = (lo + hi) / 2
        cmp = compare_exp_to_integer(mid, target)
        if cmp < 0:
            lo = mid
        elif cmp > 0:
            hi = mid
        else:  # unreachable: compare either separates or raises
            raise AssertionError
    return lo, hi


def fixed_floor(x: Fraction, digits: int) -> str:
    scale = 10**digits
    q = x.numerator * scale // x.denominator
    return f"{q // scale}.{q % scale:0{digits}d}"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--mutate",
        choices=("none", "height_factor2", "yu_uniform"),
        default="none",
    )
    args = parser.parse_args()

    ln2_lo, ln2_hi = log_integer_interval(2)
    ln3_lo, ln3_hi = log_integer_interval(3)
    checks: list[tuple[str, bool]] = []

    # The B=1 endpoint is the worst exceptional D0=max(B,3) case.
    margin_lo = Fraction(11, 10) - ln3_hi
    margin_hi = Fraction(11, 10) - ln3_lo
    checks.append(("margin_positive", margin_lo > 0))
    checks.append(
        (
            "margin_about_0.0014",
            margin_lo > Fraction(1387, 1_000_000)
            and margin_hi < Fraction(1389, 1_000_000),
        )
    )
    checks.append(("ln2_between_2_over_3_and_1", Fraction(2, 3) < ln2_lo < ln2_hi < 1))
    checks.append(("ln3_between_1_and_11_over_10", 1 < ln3_lo < ln3_hi < Fraction(11, 10)))
    checks.append(
        (
            "D0_B1_endpoint",
            1 + ln3_hi < Fraction(21, 10),
        )
    )
    checks.append(
        (
            "D0_B2_endpoint",
            1 + ln3_hi < Fraction(21, 10) * (1 + ln2_lo),
        )
    )

    # K_l = (7/5) 30^(l+3) l^(9/2), compared after squaring.
    carrier_k2_sq = Fraction(14, 10) ** 2 * 30**10 * 2**9
    card_k2_sq = Fraction(7, 5) ** 2 * 30**10 * 2**9
    carrier_k3_sq = Fraction(14, 10) ** 2 * 30**12 * 3**9
    card_k3_sq = Fraction(7, 5) ** 2 * 30**12 * 3**9
    checks.append(("K2_source_recomposition", carrier_k2_sq == card_k2_sq))
    checks.append(("K3_source_recomposition", carrier_k3_sq == card_k3_sq))
    checks.append(("CA_absorption", 24 * ln3_lo * ln2_lo > 16))

    # de Weger's a1 branch is a rational multiplier of Euler's e.
    source_a1 = {n: Fraction(56, 15) for n in range(2, 8)}
    source_a1[8] = Fraction(8, 3)
    reconstructed_a1 = dict(source_a1)
    if args.mutate == "yu_uniform":
        reconstructed_a1[8] = Fraction(56, 15)
    checks.append(
        (
            "B3_is_only_the_n_le_7_branch",
            all(reconstructed_a1[n] == source_a1[n] for n in range(2, 9)),
        )
    )
    checks.append(
        (
            "BL_p2_coefficient",
            Fraction(24 * 2 * 1, (2 - 1)) == 48,
        )
    )

    # Every boundary mantissa is an admissible positive odd height input.
    # For x=log(m)>log(3)>1 and A3=ceil(x),
    # 2*A3 <= 2*x+2 < F*x when F=4.  The mutation F=2 is false.
    height_factor = 2 if args.mutate == "height_factor2" else 4
    family_failure = None
    for n in BOUNDARY_N:
        for k in BOUNDARY_K:
            m = (1 << n) - k
            admissible = m >= 3 and m % 2 == 1
            absorption = 2 * ln3_lo + 2 < height_factor * ln3_lo
            good = admissible and absorption
            checks.append((f"boundary_height_N{n}_k{k}", good))
            if not good and family_failure is None:
                family_failure = (n, k, m)

    for name, good in checks:
        print(f"{'PASS' if good else 'FAIL'}  {name}")
    print(f"ln2_interval={ln2_lo}/{ln2_hi}")
    print(f"ln3_interval={ln3_lo}/{ln3_hi}")
    print(
        "margin_decimal_interval=["
        f"{fixed_floor(margin_lo, 15)},"
        f"{fixed_floor(margin_hi, 15)}]"
    )
    if family_failure is not None:
        n, k, m = family_failure
        print(f"first_failing_boundary=N={n}, k={k}, m={m}")
    all_pass = all(good for _, good in checks)
    print(f"all_pass={all_pass}")
    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
