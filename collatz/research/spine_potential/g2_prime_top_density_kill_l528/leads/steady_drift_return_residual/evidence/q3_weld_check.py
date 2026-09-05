#!/usr/bin/env python3
"""Exact finite checks of the germ/seed packet weld.

Usage:
    python3 q3_weld_check.py [OUTPUT_JSON]

The optional output path defaults beside this script.  Stdlib only.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction
from pathlib import Path


def v2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1


def constants(word: tuple[int, ...]) -> tuple[int, int, int]:
    n = dsum = b = 0
    for d in word:
        b = pow(3, d) * b + (1 << (n + d))
        n += d + 1
        dsum += d
    return n, dsum, b


def z_cylinder(word: tuple[int, ...]) -> tuple[int, int]:
    n, dsum, b = constants(word)
    mod = 1 << n
    return (-b * pow(pow(3, dsum), -1, mod)) % mod, mod


def x_cylinder(word: tuple[int, ...]) -> tuple[int, int]:
    z, mod = z_cylinder(word)
    return (z - 1) % mod, mod


def block_step(z: int, d: int) -> tuple[int, int]:
    if v2(z) != d:
        raise AssertionError("wrong depth")
    before_even = pow(3, d) * (z >> d)
    if before_even % 2 == 0:
        raise AssertionError("pre-even value not odd")
    return (before_even + 1) // 2, before_even


def run_with_product(z0: int, word: tuple[int, ...]) -> tuple[int, Fraction]:
    z = z0
    product = Fraction(1, 1)
    for d in word:
        z, before_even = block_step(z, d)
        product *= Fraction(before_even + 1, before_even)
    return z, product


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("q3_weld_check_report.json"),
    )
    args = parser.parse_args()

    packet_checks = 0
    factor_checks = 0
    run_checks = 0
    sign_mutant_failures = 0
    product_mutant_failures = 0
    fixed_point_mutant_failures = 0
    max_packet = 0
    digest = hashlib.sha256()

    # Packet formula and tau=H through 12 completed blocks.
    for length in range(0, 12):
        for prefix in itertools.product((2, 3), repeat=length):
            if length == 0:
                r_x, mod = 1, 2  # only used after extending; avoid empty clock
                z_endpoint = 2
                n = dsum = 0
            else:
                r_x, mod = x_cylinder(prefix)
                if r_x == 0:
                    raise AssertionError("odd-word cylinder unexpectedly zero")
                n, dsum, _ = constants(prefix)
                z_endpoint, _ = run_with_product(r_x + 1, prefix)

            for d in (2, 3):
                extended = prefix + (d,)
                r_next, mod_next = x_cylinder(extended)
                if length == 0:
                    # Empty-prefix R_0=0, modulus 1 in the source convention.
                    r_base, mod_base = 0, 1
                    y = 0
                    n_base = dsum_base = 0
                else:
                    r_base, mod_base = r_x, mod
                    y = z_endpoint - 1
                    n_base, dsum_base = n, dsum

                if (r_next - r_base) % mod_base:
                    raise AssertionError("nonintegral packet")
                tau = (r_next - r_base) // mod_base
                if not (0 <= tau < (1 << (d + 1))):
                    raise AssertionError("packet outside canonical range")
                packet_formula = (
                    pow(pow(3, dsum_base), -1, 1 << (d + 1))
                    * ((1 << d) - y - 1)
                ) % (1 << (d + 1))
                if tau != packet_formula:
                    raise AssertionError("tau != H closed formula")
                if r_next != r_base + mod_base * packet_formula:
                    raise AssertionError("packet does not reconstruct next residue")
                max_packet = max(max_packet, tau)
                packet_checks += 1

                # Sign mutation: replace -1 in the packet demand by +1.
                bad_formula = (
                    pow(pow(3, dsum_base), -1, 1 << (d + 1))
                    * ((1 << d) - y + 1)
                ) % (1 << (d + 1))
                if bad_formula != tau:
                    sign_mutant_failures += 1

                digest.update(
                    f"packet|{prefix}|{d}|{r_base}|{r_next}|{tau}|{packet_formula}\n".encode()
                )

    # Exact E0 factorisation on literal prefix realizers.  Use three lifts of
    # every cylinder so the check is not specialized to its least member.
    for length in range(1, 10):
        for word in itertools.product((2, 3), repeat=length):
            r_x, mod = x_cylinder(word)
            nclock, dsum, _ = constants(word)
            for lift in (0, 1, 7):
                seed_x = r_x + lift * mod
                if seed_x <= 0:
                    seed_x += mod
                terminal_z, product = run_with_product(seed_x + 1, word)
                rhs = Fraction((seed_x + 1) * pow(3, dsum), 1 << nclock) * product
                if rhs.denominator != 1 or rhs.numerator != terminal_z:
                    raise AssertionError("Lemma E0 factorisation mismatch")
                factor_checks += 1

                # Mutation: omit the final even-step deposit factor.
                if word:
                    z = seed_x + 1
                    partial = Fraction(1, 1)
                    for idx, d in enumerate(word):
                        z, before_even = block_step(z, d)
                        if idx + 1 < len(word):
                            partial *= Fraction(before_even + 1, before_even)
                    bad_rhs = Fraction((seed_x + 1) * pow(3, dsum), 1 << nclock) * partial
                    if bad_rhs != terminal_z:
                        product_mutant_failures += 1

                digest.update(
                    f"factor|{word}|{seed_x}|{terminal_z}|{rhs.numerator}\n".encode()
                )

    # The exact depth-two fixed-point/run endpoint on a wide deterministic
    # terminal grid.  This is W5's left shell.
    for z in range(4, 200_001, 4):
        expected = v2(z + 4) // 3
        actual = 0
        cur = z
        while v2(cur) == 2:
            nxt, _ = block_step(cur, 2)
            actual += 1
            cur = nxt
        if actual != expected:
            raise AssertionError("depth-two run law mismatch")
        if actual and (1 << (3 * actual)) > z + 4:
            raise AssertionError("run endpoint floor mismatch")
        run_checks += 1

        bad_expected = v2(abs(z - 4)) // 3 if z != 4 else 0
        if bad_expected != actual:
            fixed_point_mutant_failures += 1

    if sign_mutant_failures == 0:
        raise AssertionError("packet sign mutation escaped")
    if product_mutant_failures == 0:
        raise AssertionError("E0 omitted-factor mutation escaped")
    if fixed_point_mutant_failures == 0:
        raise AssertionError("fixed-point mutation escaped")

    report = {
        "verdict": "PASS",
        "scope": {
            "packet_prefix_block_lengths": [0, 11],
            "factor_word_block_lengths": [1, 9],
            "factor_lifts_per_cylinder": [0, 1, 7],
            "run_terminals": "z divisible by 4, 4 <= z <= 200000",
            "arithmetic": "exact integers and fractions",
        },
        "packet_checks": packet_checks,
        "factor_checks": factor_checks,
        "run_checks": run_checks,
        "max_packet": max_packet,
        "mutations": {
            "packet_sign_flip_detected": sign_mutant_failures,
            "E0_final_factor_omission_detected": product_mutant_failures,
            "depth_two_fixed_point_sign_detected": fixed_point_mutant_failures,
        },
        "sha256_of_checked_rows": digest.hexdigest(),
        "claim_not_checked": (
            "Finite packet checks do not prove pointwise non-stabilisation, "
            "the infinite equivalence, P5, or L528."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(
        f"PASS q3: {packet_checks} packets, {factor_checks} E0 factors, "
        f"{run_checks} run endpoints"
    )
    print(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

