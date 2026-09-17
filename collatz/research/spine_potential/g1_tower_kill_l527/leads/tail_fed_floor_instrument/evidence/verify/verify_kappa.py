#!/usr/bin/env python3
"""Exact disjoint refutation/reproduction leg for KAPPA's target sign.

The frozen author battery works with Bernstein-series sums, closed forms, and
periodization; the preserved earlier verifier uses direct exponent enumeration
with a common denominator.  This driver instead enumerates input residues and
propagates the affine cylinder numerator

    2^N x_N = 3^O n + C

using integers only.  It therefore audits the sign of the inverse parity map
without summing the Bernstein series.
"""

from __future__ import annotations

import argparse


def step(x: int) -> tuple[int, int]:
    odd = x & 1
    return odd, (3 * x + 1) // 2 if odd else x // 2


def cylinder(seed: int, depth: int) -> tuple[str, int, int, int]:
    """Return parity word, O, C, and the actual depth-N iterate."""
    x = seed
    carry = 0
    ones = 0
    bits: list[str] = []
    for index in range(depth):
        odd, x = step(x)
        bits.append(str(odd))
        if odd:
            carry = 3 * carry + (1 << index)
            ones += 1
        # an even letter leaves C and O unchanged while the denominator doubles
    return "".join(bits), ones, carry, x


def period_data(bits: str) -> tuple[int, int, int, int]:
    carry = 0
    ones = 0
    for index, bit in enumerate(bits):
        if bit == "1":
            carry = 3 * carry + (1 << index)
            ones += 1
    denominator = (1 << len(bits)) - 3**ones
    if denominator == 0:
        raise AssertionError("impossible equality of a power of two and an odd power")
    return len(bits), ones, carry, denominator


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--depth", type=int, default=12)
    parser.add_argument("--expect-page-sign", action="store_true")
    args = parser.parse_args()
    if not (2 <= args.depth <= 16):
        parser.error("--depth must lie in [2,16]")

    modulus = 1 << args.depth
    failures = 0
    seen_words: set[str] = set()
    for seed in range(modulus):
        word, ones, carry, iterate = cylinder(seed, args.depth)
        seen_words.add(word)
        if 3**ones * seed + carry != modulus * iterate:
            failures += 1
        s_residue = carry * pow(3**ones, -1, modulus) % modulus
        nu_residue = (-s_residue) % modulus
        if s_residue != (-seed) % modulus:
            failures += 1
        if nu_residue != seed:
            failures += 1

    if len(seen_words) != modulus:
        failures += 1
    print(
        f"CYLINDER_RESIDUE_INVERSION depth={args.depth} residues={modulus} "
        f"parity_words={len(seen_words)} failures={failures}"
    )

    # The compatible residues of -nu for the positive seed 1 are 2^A-1.
    # They are the 2-adic integer -1, not the non-negative integer +1.
    neg_nu_residues: list[int] = []
    for depth in range(1, args.depth + 1):
        _, ones, carry, _ = cylinder(1, depth)
        mod = 1 << depth
        s_residue = carry * pow(3**ones, -1, mod) % mod
        nu_residue = (-s_residue) % mod
        if nu_residue != 1 % mod:
            failures += 1
        neg_nu_residues.append((-nu_residue) % mod)
    expected_negative_one = [(1 << depth) - 1 for depth in range(1, args.depth + 1)]
    if neg_nu_residues != expected_negative_one:
        failures += 1
    print(
        "POSITIVE_SEED_1 nu=+1; residues(-nu)="
        f"{neg_nu_residues[-5:]} (tail; equals residues of -1)"
    )

    # The page's contracting 110 control is correctly B=5, but the same affine
    # block calculation shows that its plus-lane seed is nu=-5.  Thus it lives
    # on the opposite sign from a positive Collatz enemy.
    length, ones, carry, denominator = period_data("110")
    fixed_seed = carry // denominator
    exact_division = carry == fixed_seed * denominator
    contraction_num, contraction_den = 1 << length, 3**ones
    real_closed_num = carry
    real_closed_den = contraction_den - contraction_num
    if not exact_division or (fixed_seed, real_closed_num, real_closed_den) != (-5, 5, 1):
        failures += 1
    print(
        "PERIOD_110_AFFINE composite=(9*x+5)/8 fixed_seed=-5 "
        "real_B=5 two_adic_S=5"
    )

    page_sign_holds_for_seed_one = neg_nu_residues == [1 % (1 << d) for d in range(1, args.depth + 1)]
    if args.expect_page_sign:
        # This is the deliberately failing input: demand the page's sentence
        # that -nu of the enemy is the non-negative seed itself.
        if not page_sign_holds_for_seed_one:
            print("EXPECTED_PAGE_SIGN_FAIL seed=1 gives -nu=-1, not +1")
            return 1
        return 0

    if page_sign_holds_for_seed_one:
        failures += 1
    print("KAPPA_SIGN_REFUTATION_PASS" if failures == 0 else "KAPPA_SIGN_REFUTATION_FAIL")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
