#!/usr/bin/env python3
"""Second implementation of the DICT arithmetic.

This is an author-side cross-check, not an independent verification tier.  It
uses per-shortcut-step affine updates rather than the producer's block deposit
recursion, and writes its verdict to a caller-selected destination.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from itertools import product
from pathlib import Path


A = (2, 1)
B = (3, 1)
C = (4, 2)


def cylinder_min(q: int, carry: int, exponent: int) -> int:
    modulus = 1 << exponent
    residue = (-carry * pow(q, -1, modulus)) % modulus
    return residue or modulus


def affine_from_blocks(blocks: list[tuple[int, int]]) -> tuple[int, int, int, int]:
    """Return (3^D,c,N,D) by literal odd/even shortcut-step updates."""
    q, carry, clock, depth_sum = 1, 0, 0, 0
    for depth, gap in blocks:
        for _ in range(depth):
            carry = 3 * carry + (1 << clock)
            q *= 3
            depth_sum += 1
            clock += 1
        clock += gap
    return q, carry, clock, depth_sum


def verify_prefix(blocks: list[tuple[int, int]], next_depth: int) -> tuple[bool, bool]:
    q, carry, clock, depth_sum = affine_from_blocks(blocks)
    assert q == 3**depth_sum
    modulus = 1 << clock
    n_min = cylinder_min(q, carry, clock)
    endpoint = (q * n_min + carry) // modulus
    assert q * n_min + carry == endpoint * modulus

    n_plus = cylinder_min(q, carry + modulus, clock + next_depth)
    assert n_plus >= n_min and (n_plus - n_min) % modulus == 0
    shift = (n_plus - n_min) // modulus
    assert shift == (-(endpoint + 1) * pow(q, -1, 1 << next_depth)) % (
        1 << next_depth
    )
    assert (n_plus == n_min) == (
        endpoint % (1 << next_depth) == (1 << next_depth) - 1
    )

    aug_modulus = modulus << next_depth
    numerator = q * n_plus + carry + modulus
    assert numerator % aug_modulus == 0
    big_g = numerator // aug_modulus
    phi = Fraction(n_min) + Fraction(carry, q)
    epsilon = Fraction(modulus, q)
    z = Fraction(big_g * modulus, q)
    assert (1 << next_depth) * z == phi + shift * modulus + epsilon

    # Negative controls, recorded separately because the wrong sign can
    # accidentally agree when the residue is self-opposite.
    omit_plus_rejected = (
        q * cylinder_min(q, carry, clock + next_depth) + carry + modulus
    ) % aug_modulus != 0
    wrong_sign_rejected = (
        ((endpoint + 1) * pow(q, -1, 1 << next_depth)) % (1 << next_depth)
        != shift
    )
    return omit_plus_rejected, wrong_sign_rejected


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--input",
        type=Path,
        default=Path(__file__).with_name("anchor_rate_composition.json"),
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("anchor_rate_composition_validation.txt"),
    )
    args = parser.parse_args()
    recorded = json.loads(args.input.read_text())
    assert recorded["overall"] == "PASS"
    expected_checks = sum(2 * h * (1 << h) for h in range(1, 9))
    assert (
        recorded["dictionary"]["separator"][
            "prefix_checks_with_repetition_across_terminal_codes"
        ]
        == expected_checks
    )
    assert recorded["hypothesis_intersection"]["exact_ledger_range"] == "c>1"

    checks = omit_rejections = sign_rejections = 0
    # Fresh exhaustive subset, with different (per-step) affine construction.
    for horizon in range(1, 7):
        for bits in product((0, 1), repeat=horizon):
            blocks = [token for bit in bits for token in (C, A if bit == 0 else B)]
            for index in range(len(blocks)):
                next_depth = blocks[index + 1][0] if index + 1 < len(blocks) else C[0]
                omit, sign = verify_prefix(blocks[: index + 1], next_depth)
                checks += 1
                omit_rejections += int(omit)
                sign_rejections += int(sign)

    # A c=2 band generated without calling the producer.
    extra = 0
    band_depths: list[int] = []
    for j in range(120):
        depth_sum = j + extra
        below = 3**depth_sum < 2 ** (depth_sum + j) * (j + 2) ** 2
        depth = 2 if below else 1
        band_depths.append(depth)
        extra += depth - 1
    assert band_depths.index(1) == 74
    for index in range(119):
        blocks = [(depth, 1) for depth in band_depths[: index + 1]]
        omit, sign = verify_prefix(blocks, band_depths[index + 1])
        checks += 1
        omit_rejections += int(omit)
        sign_rejections += int(sign)

    assert omit_rejections > 0 and sign_rejections > 0
    text = (
        "PASS second implementation (author-side, no tier): "
        f"checks={checks}, omit_plus_rejections={omit_rejections}, "
        f"wrong_sign_rejections={sign_rejections}\n"
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
