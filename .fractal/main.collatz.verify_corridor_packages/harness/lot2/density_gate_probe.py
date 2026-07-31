#!/usr/bin/env python3
"""Exact counterexample to the pinned density check's claimed six-place tooth."""

from __future__ import annotations

import argparse
from fractions import Fraction


REFERENCE = Fraction(6_309_297_535_714_574, 10_000_000_000_000_000)
TOLERANCE = Fraction(1, 100)
DENOMINATOR = 1_000_000


def round_six(q: Fraction) -> int:
    scaled = q * 1_000_000
    return (2 * scaled.numerator + scaled.denominator) // (2 * scaled.denominator)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidate-count", type=int, default=631_930)
    args = parser.parse_args()
    candidate = Fraction(args.candidate_count, DENOMINATOR)
    accepted = abs(candidate - REFERENCE) < TOLERANCE
    rounded = round_six(candidate)
    required = 630_930
    if not accepted or rounded == required:
        raise AssertionError(
            ("not-a-silent-green-counterexample", accepted, rounded, required)
        )
    print(
        "PASS density_gate_counterexample "
        f"count={args.candidate_count} denominator={DENOMINATOR} "
        f"accepted_by_artifact={accepted} rounded_six={rounded} "
        f"required_rounded_six={required}"
    )
    print("CHECKS=2 FAILURES=0")


if __name__ == "__main__":
    main()
