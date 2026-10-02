#!/usr/bin/env python3
"""Exact finite gate for L601's pd-free vacuity stratum.

The output path is positional and defaults under output/ beside this script.
Exit 0 means all named checks passed.  ``--growth-base 1`` is the required
firing mutation: it destroys the run-separation inequality and must exit
nonzero.

Scope: finite exact-integer checks only.  The quantified construction is proved
in the lead text and Lean module, not by this enumeration.
"""

from __future__ import annotations

import argparse
import itertools
from fractions import Fraction
from pathlib import Path


def run_length(bit: int, m: int, growth_base: int) -> int:
    return 16 * growth_base**m + bit


def build_word(bits: tuple[int, ...], growth_base: int) -> tuple[list[int], list[int]]:
    word: list[int] = []
    lengths: list[int] = []
    for m, bit in enumerate(bits):
        length = run_length(bit, m, growth_base)
        lengths.append(length)
        word.extend([1] * length)
        word.append(0)
    return word, lengths


def check(args: argparse.Namespace) -> tuple[bool, list[str]]:
    failures: list[str] = []
    local_checks = 0
    density_checks = 0
    injection_checks = 0
    spacing_checks = 0
    separator_checks = 0

    # The proof's worst-case block inequalities, simultaneously over the two
    # adjacent code bits.  A failed mutation is reported at its first witness.
    for m in range(args.blocks):
        for bit_m, bit_next in itertools.product((0, 1), repeat=2):
            lm = run_length(bit_m, m, args.growth_base)
            lnext = run_length(bit_next, m + 1, args.growth_base)
            lhs = 3 * lnext
            rhs = 5 * lm + 2  # exact worst case: d(k)<=Lm and j<=Lm+1
            local_checks += 1
            if lhs <= rhs:
                failures.append(
                    f"separation m={m} bits={bit_m}{bit_next}: "
                    f"3Lnext={lhs} <= 5L+2={rhs}"
                )
                break
        if failures:
            break

    # Exhaust all short codes.  The run lengths must decode the code, zero
    # gaps must be >=17, and the global prefix count from the proof must hold.
    for width in range(1, args.code_width + 1):
        for bits in itertools.product((0, 1), repeat=width):
            word, lengths = build_word(bits, args.growth_base)
            decoded = tuple(lengths[m] - 16 * args.growth_base**m for m in range(width))
            injection_checks += 1
            if decoded != bits:
                failures.append(f"decode width={width} bits={bits}: got {decoded}")
                continue

            zeros = [i for i, value in enumerate(word) if value == 0]
            if zeros and zeros[0] < 16:
                failures.append(f"first zero too early: {zeros[0]}")
            for left, right in zip(zeros, zeros[1:]):
                spacing_checks += 1
                if right - left < 17:
                    failures.append(f"zero gap {right-left} < 17 for bits={bits}")

            ones = 0
            for n, value in enumerate(word, start=1):
                ones += value
                q, r = divmod(n, 17)
                density_checks += 1
                if ones < 16 * q + r:
                    failures.append(
                        f"density bits={bits} N={n}: O={ones} < 16q+r={16*q+r}"
                    )
                    break

    growth_ok = 3**16 > 2**17
    if not growth_ok:
        failures.append("growth certificate 3^16 > 2^17 failed")

    # Family (11), the scope separator.  At full-stage endpoints the exact
    # scale follows the single-letter affine recurrences used in the proof.
    separator = Fraction(1)
    separator_sizes: list[tuple[int, int]] = []
    for m in range(6):
        length = 6**m
        separator_checks += 1
        if 18 * 6**m <= 17 * 6**m:
            failures.append(f"family11 pd separator failed at m={m}")
        for _ in range(length):
            separator = (3 * separator + 1) / 2
        separator /= 2 ** (6 * length)
        bound = 2 * Fraction(3, 128) ** length
        separator_checks += 1
        if separator > bound:
            failures.append(f"family11 endpoint bound failed at m={m}")
        separator_sizes.append(
            (separator.numerator.bit_length(), separator.denominator.bit_length())
        )

    lines = [
        "PDFREE VACUITY STRATUM EXACT CHECK",
        f"growth_base={args.growth_base}",
        f"local_separation_checks={local_checks}",
        f"density_checks={density_checks}",
        f"spacing_checks={spacing_checks}",
        f"injection_checks={injection_checks}",
        f"family11_separator_checks={separator_checks}",
        f"family11_endpoint_num_den_bitlengths={separator_sizes}",
        f"growth_certificate=3^16={3**16} > 2^17={2**17}: {growth_ok}",
        "arithmetic=Python exact integers/Fraction; no floating point",
        "scope=finite checks only; no infinite behavior or L527 conclusion",
    ]
    if failures:
        lines.extend(f"FAILURE={item}" for item in failures[:20])
        lines.append("RESULT=FAIL")
        return False, lines
    lines.append("RESULT=PASS")
    return True, lines


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        default=Path(__file__).parent / "output" / "main.out",
        help="report destination (default: output/ beside this script)",
    )
    parser.add_argument("--growth-base", type=int, default=4)
    parser.add_argument("--blocks", type=int, default=40)
    parser.add_argument("--code-width", type=int, default=8)
    args = parser.parse_args()
    if args.growth_base < 1 or args.blocks < 1 or args.code_width < 1:
        parser.error("growth-base, blocks, and code-width must be positive")
    return args


def main() -> int:
    args = parse_args()
    ok, lines = check(args)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
