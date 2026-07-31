#!/usr/bin/env python3
"""Structurally disjoint exact checks for mechanism_reach_ceiling.

The frozen evidence scans K upward for a short list of rate pairs and samples a
Sturmian prefix.  This verifier instead:

* clears the logarithms to integer-power comparisons;
* exhausts dyadic admissible-rate boxes at K=1,2;
* certifies an analytic (not least-K search) price for a separate rate grid;
* enumerates the firing window backwards from its largest integral index; and
* constructs a lexicographic full-language prefix with the boundary
  M = H*_w(2) = 1.

No floating-point number is used in a mathematical decision.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product
from pathlib import Path


def ceil_fraction(value: Fraction) -> int:
    return -(-value.numerator // value.denominator)


def best_case_table() -> dict[int, tuple[int, int, bool]]:
    """Clear (3/2)^(2^K) > 2^(K+1) to an integer comparison."""

    table: dict[int, tuple[int, int, bool]] = {}
    for k in range(1, 4):
        lhs = 3 ** (2**k)
        rhs = 2 ** (2**k + k + 1)
        table[k] = (lhs, rhs, lhs > rhs)
    assert table == {
        1: (9, 16, False),
        2: (81, 128, False),
        3: (6561, 4096, True),
    }
    return table


def gamma_below_lambda(gamma: Fraction) -> bool:
    """Decide gamma <= log2(3/2) for a dyadic gamma, exactly."""

    denominator = gamma.denominator
    assert denominator & (denominator - 1) == 0
    exponent = denominator.bit_length() - 1
    # 2^(m/2^q) <= 3/2 iff 2^(m+2^q) <= 3^(2^q).
    return (
        2 ** (gamma.numerator + denominator)
        <= 3**denominator
    )


def propagation(gamma: Fraction, h: Fraction, k: int) -> bool:
    """Decide gamma*2^(hK) > K+1 without roots or logarithms."""

    a, b = h.numerator, h.denominator
    return gamma**b * 2 ** (a * k) > Fraction(k + 1) ** b


def monotone_seed(gamma: Fraction, h: Fraction, k: int) -> bool:
    """The two exact inequalities used to seed the corrected-cap induction."""

    a, b = h.numerator, h.denominator
    return propagation(gamma, h, k) and (
        Fraction(2) ** a >= Fraction(k + 2, k + 1) ** b
    )


def exhaust_admissible_box() -> tuple[int, int]:
    gamma_values: set[Fraction] = set()
    for q in range(1, 7):
        for numerator in range(1, 2**q + 1):
            gamma = Fraction(numerator, 2**q)
            if gamma_below_lambda(gamma):
                gamma_values.add(gamma)

    h_values: set[Fraction] = set()
    for q in range(0, 5):
        for numerator in range(1, 2**q + 1):
            h_values.add(Fraction(numerator, 2**q))

    checks = 0
    for gamma in sorted(gamma_values):
        for h in sorted(h_values):
            assert not propagation(gamma, h, 1)
            assert not propagation(gamma, h, 2)
            checks += 2
    return len(gamma_values) * len(h_values), checks


def price_certificates() -> tuple[int, int]:
    """Check a separate analytic sufficient bound, never searching for K0."""

    checks = 0
    maximum_k = 0
    for ell in range(1, 13):
        gamma = Fraction(1, 2**ell)
        for s in range(0, 7):
            h = Fraction(1, 2**s)
            # The two terms respectively pay for 1/gamma and the polynomial
            # factor; +4 keeps all strict/boundary cases away from equality.
            k = max(
                ceil_fraction(Fraction(2 * ell, 1) / h),
                ceil_fraction(Fraction(16, 1) / (h * h)),
            ) + 4
            assert monotone_seed(gamma, h, k)
            checks += 1
            maximum_k = max(maximum_k, k)
    return checks, maximum_k


def exact_edge_thresholds() -> tuple[int, int, int]:
    """Enumerate the first empty integral lower-edge budget backwards."""

    checks = 0
    first = 0
    last = 0
    for k0 in range(3, 21):
        inhabited = [
            z
            for z in range(1, 2**k0 + 3)
            if any(2**k + 1 > z for k in range(1, k0))
        ]
        first_empty = max(inhabited) + 1
        exact = 2 ** (k0 - 1) + 1
        assert first_empty == exact
        if not first:
            first = exact
        last = exact
        checks += 1
    return checks, first, last


def height_step(value: Fraction, bit: int) -> Fraction:
    return (3 * value + 1) / 2 if bit else value / 2


def append_checked(
    word: list[int],
    bit: int,
    height: Fraction,
    height_star: Fraction,
) -> tuple[Fraction, Fraction]:
    height = height_step(height, bit)
    height_star = max(height_star, height)
    word.append(bit)
    phi = height_star + 1
    # gamma=1/4, so Phi(n) >= 2^(n/4) iff Phi(n)^4 >= 2^n.
    assert phi**4 >= 2 ** len(word)
    return height, height_star


def full_language_boundary(max_k: int = 8) -> dict[str, int]:
    """Build a finite stage of an infinite full-language boundary witness."""

    word: list[int] = []
    height = Fraction(1)
    height_star = Fraction(1)
    for bit in (0, 0):
        height, height_star = append_checked(
            word, bit, height, height_star
        )
    assert height_star == 1

    block = [
        bit
        for bits in product((0, 1), repeat=max_k)
        for bit in bits
    ]

    padding = 0
    while (height_star + 1) ** 4 < 2 ** (len(word) + len(block)):
        height, height_star = append_checked(
            word, 1, height, height_star
        )
        padding += 1

    for bit in block:
        height, height_star = append_checked(
            word, bit, height, height_star
        )

    complexities = {
        k: len(
            {
                tuple(word[start : start + k])
                for start in range(len(word) - k + 1)
            }
        )
        for k in range(1, max_k + 1)
    }
    assert complexities == {k: 2**k for k in range(1, max_k + 1)}

    # M=1, h1=H*(2)=1.  K=1 fires because p(1)=2 and Phi(2)=2.
    m = 1
    h1 = 1
    p1 = complexities[1]
    phi_p1 = 2
    assert p1 == 2
    assert 2**1 + 2 > phi_p1
    assert m * h1 - 1 == 0

    final_phi_fourth = (height_star + 1) ** 4
    return {
        "max_k": max_k,
        "word_length": len(word),
        "padding": padding,
        "block_length": len(block),
        "complexity_checks": len(complexities),
        "m": m,
        "h1": h1,
        "p1": p1,
        "phi_p1": phi_p1,
        "log_argument": m * h1 - 1,
        "final_phi4_num_bits": final_phi_fourth.numerator.bit_length(),
        "final_phi4_den_bits": final_phi_fourth.denominator.bit_length(),
        "final_rate_rhs_exp": len(word),
    }


def float_source_line(source: Path) -> int:
    lines = source.read_text().splitlines()
    hits = [
        index
        for index, line in enumerate(lines, start=1)
        if "0.6180339887" in line
    ]
    assert hits == [33]
    return hits[0]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--frozen-firing-window",
        required=True,
        type=Path,
        help="explicit path to the frozen firing_window.py",
    )
    parser.add_argument(
        "--accept-k2-propagation",
        action="store_true",
        help="red input: demand propagation in the best case already at K=2",
    )
    parser.add_argument(
        "--require-filed-edge-sharp",
        action="store_true",
        help="red input: demand that 2^K0+1 is the first empty edge",
    )
    parser.add_argument(
        "--require-real-log-at-boundary",
        action="store_true",
        help="red input: demand a real log2 at M=h1=1",
    )
    parser.add_argument(
        "--accept-float-as-exact",
        action="store_true",
        help="red input: accept the frozen float generator as exact arithmetic",
    )
    args = parser.parse_args()

    table = best_case_table()
    print(
        "RATE_CEILING_CLEARED"
        f" K1={table[1][0]}<={table[1][1]}"
        f" K2={table[2][0]}<={table[2][1]}"
        f" K3={table[3][0]}>{table[3][1]}"
        " first_true=3"
    )

    pairs, checks = exhaust_admissible_box()
    print(
        f"DYADIC_ADMISSIBLE_EXHAUST pairs={pairs}"
        f" K1_K2_failure_checks={checks}"
    )

    price_checks, maximum_k = price_certificates()
    print(
        f"ANALYTIC_PRICE_CERTIFICATES checks={price_checks}"
        f" maximum_sufficient_K={maximum_k}"
    )

    edge_checks, first, last = exact_edge_thresholds()
    print(
        f"BACKWARD_FIRING_EDGES K0=3..20 checks={edge_checks}"
        f" first_empty_at_K0_3={first}"
        f" first_empty_at_K0_20={last}"
        " formula=2^(K0-1)+1"
    )

    boundary = full_language_boundary()
    print(
        "FULL_LANGUAGE_BOUNDARY"
        + "".join(f" {key}={value}" for key, value in boundary.items())
        + " firing_K1=1"
    )

    float_line = float_source_line(args.frozen_firing_window)
    print(
        "FROZEN_EXACTNESS_COUNTEREXAMPLE"
        f" float_decision_line={float_line}"
        " literal=0.6180339887"
    )
    print(
        "RED_INPUTS"
        " rate_leg=--accept-k2-propagation"
        " edge_leg=--require-filed-edge-sharp"
        " domain_leg=--require-real-log-at-boundary"
        " exactness_leg=--accept-float-as-exact"
    )

    if args.accept_k2_propagation:
        print(
            "REJECTED_RED_INPUT requested=K2_propagates"
            f" lhs={table[2][0]} rhs={table[2][1]}"
        )
        return 1
    if args.require_filed_edge_sharp:
        print(
            "REJECTED_RED_INPUT requested=filed_edge_is_sharp"
            " K0=3 filed_first_empty=9 exact_first_empty=5"
        )
        return 1
    if args.require_real_log_at_boundary:
        print(
            "REJECTED_RED_INPUT requested=real_log_at_boundary"
            " M=1 h1=1 log_argument=0 firing_K=1"
        )
        return 1
    if args.accept_float_as_exact:
        print(
            "REJECTED_RED_INPUT requested=float_is_exact"
            f" source_line={float_line} literal=0.6180339887"
        )
        return 1

    print("LOT6_INDEPENDENT_CORE_PASS_PINNED_ARTIFACT_REFUTED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
