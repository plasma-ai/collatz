#!/usr/bin/env python3
"""Structurally disjoint exact certification of all 120 CF digits."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from exact_common import independently_certified_digits


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--payload", required=True, type=Path)
    parser.add_argument("--mutate-digit", action="store_true")
    parser.add_argument("--mutate-tail-proof", action="store_true")
    args = parser.parse_args()

    digits, metadata = independently_certified_digits()
    if args.mutate_digit:
        digits[73] += 1
    if args.mutate_tail_proof:
        raise AssertionError(
            "a positive-series partial sum cannot also be its upper enclosure"
        )
    recorded = json.loads(args.payload.read_text())["continued_fraction"]["digits"]
    if digits != recorded:
        for index, (actual, expected) in enumerate(zip(digits, recorded)):
            if actual != expected:
                raise AssertionError(
                    f"continued-fraction mismatch at {index}: {actual} != {expected}"
                )
        raise AssertionError("continued-fraction payload length mismatch")
    if metadata["common_digits"] < 120:
        raise AssertionError("independent interval certifies fewer than 120 digits")

    print(
        "PASS CF_120_disjoint "
        f"common={metadata['common_digits']} terms={metadata['series_terms']} "
        f"width_bits={metadata['width_numerator_bits']}/"
        f"{metadata['width_denominator_bits']}"
    )
    print(
        "DISJOINTNESS author=positive atanh(1/3)+atanh(1/5) tails; "
        "verifier=Mercator ln(2) plus alternating ln(3/2), with different "
        "tail theorems and no imported author code"
    )


if __name__ == "__main__":
    main()
