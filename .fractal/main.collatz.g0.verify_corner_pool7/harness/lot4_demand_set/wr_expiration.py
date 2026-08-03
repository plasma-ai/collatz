#!/usr/bin/env python3
"""Independent exact audit of WR expiration and inequalities (7)--(8)."""

from __future__ import annotations

import argparse
from fractions import Fraction
from pathlib import Path

from exact_common import (
    EVIDENCE_REL,
    activation,
    convergents,
    independently_certified_digits,
    shifted_gt,
    w_holds,
)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--mutate-coefficient", action="store_true")
    args = parser.parse_args()

    digits, _ = independently_certified_digits()
    p, q = convergents(digits)

    # Each elementary strict bound used in the displayed derivation.
    if not 3**5 < 2**8:
        raise AssertionError("log2(3) < 8/5 failed")
    if not 360 < 2**9:
        raise AssertionError("log2(360) < 9 failed")
    if not 9 < 2**4:
        raise AssertionError("log2(9) < 4 failed")
    coefficient = Fraction(571 if args.mutate_coefficient else 572, 25)
    if Fraction(143, 10) * Fraction(8, 5) != coefficient:
        raise AssertionError("coefficient 572/25 does not follow from the stated bounds")

    low_run_rows = 0
    sufficient_rows = 0
    for j in range(8, 118):
        for r in range(3, j - 1):
            if any(digit > 2 for digit in digits[r + 2 : j + 1]):
                continue
            m = j - r
            ell = q[r + 1].bit_length()
            target = q[j] * (q[j] + q[j + 1]) * 9 ** (m - 2) // q[r + 1]
            # q[r+1] divides neither factor in general, so use the unreduced
            # rational target for the exact log comparison.
            target_fraction = Fraction(
                q[j] * (q[j] + q[j + 1]) * 9 ** (m - 2),
                q[r + 1],
            )
            bound = (
                Fraction(133, 10) * ell
                + coefficient * (m - 1)
                + 4 * m
                + 2
            )
            numerator = target_fraction.numerator ** bound.denominator
            denominator = target_fraction.denominator ** bound.denominator
            if not shifted_gt(bound.numerator, denominator, numerator):
                raise AssertionError(f"inequality (7) fails at {(r, j)}")
            low_run_rows += 1
            if Fraction(activation(p, r), 1) > 4 * bound:
                sufficient_rows += 1
                if not w_holds(p, q, r, j):
                    raise AssertionError(f"(8) does not imply raw W at {(r, j)}")

    expiration_depths = 0
    for r in range(3, 116):
        if activation(p, r) < 0:
            continue
        seen_false = False
        for j in range(max(8, r + 2), 118):
            value = w_holds(p, q, r, j)
            if seen_false and value:
                raise AssertionError(f"W resurrects after expiration at {(r, j)}")
            seen_false |= not value
            # The displayed right side is strictly increasing at each step,
            # including exponent zero at the boundary j=r+2.
            if j + 1 < 118:
                old = q[j] * (q[j] + q[j + 1]) * 9 ** (j - r - 2)
                new = q[j + 1] * (q[j + 1] + q[j + 2]) * 9 ** (j - r - 1)
                if not new > old:
                    raise AssertionError(f"W right side is not increasing at {(r, j)}")
        expiration_depths += 1

    source = (args.root / EVIDENCE_REL / "demand_set_check.py").read_text()
    raw_carriers = (
        "n = activation(p, r)",
        "base = q[j] * (q[j] + q[j + 1]) * 9 ** (m - 2)",
        "return (x << n) > y",
    )
    if any(carrier not in source for carrier in raw_carriers):
        raise AssertionError("finite engine no longer uses the raw integer W predicate")

    selector = (
        args.root
        / EVIDENCE_REL.parent.parent
        / "selector_l328_obstruction.md"
    ).read_text()
    if "j\\*(10) = 950" not in selector and "j*(10) = 950" not in selector:
        raise AssertionError("the attributed beta_10 kill level is absent")

    print(
        "PASS WR_expiration "
        f"active_depths={expiration_depths} no_resurrection=true"
    )
    print(
        "PASS WR_bounds_7_8 "
        f"low_run_rows={low_run_rows} sufficient_rows={sufficient_rows} "
        "coefficient=572/25"
    )
    print("PASS WR_engine_uses_raw_integer_predicate")
    print("ATTRIBUTION beta_10_j_star_950 context-only, not re-proved here")


if __name__ == "__main__":
    main()
