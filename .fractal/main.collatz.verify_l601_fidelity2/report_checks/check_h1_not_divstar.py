#!/usr/bin/env python3
"""Exact counterexample template to pointwise WordH1 => DivStar."""

from __future__ import annotations

import argparse
from fractions import Fraction


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--zero-multiplier", type=int, default=6)
    args = parser.parse_args()
    z = args.zero_multiplier

    # The infinite word is 1^{L_m} 0^{z L_m}, L_m = 6^m.  The next run
    # has length 6 L_m.  Its start refutes WordIsPd throughout block m if
    # 3(6L_m) > 3L_m + 2(L_m + zL_m).
    try:
        assert 18 > 5 + 2 * z, (
            f"pd-free inequality fails: 18 <= {5 + 2*z}"
        )
        assert Fraction(3, 2 ** (z + 1)) < 1
    except AssertionError as exc:
        print(f"RESULT=FAIL {exc}")
        return 1

    scale = Fraction(1)
    endpoint_rows: list[tuple[int, int, int, int]] = []
    for m in range(6):
        length = 6**m
        after_ones = Fraction(3, 2) ** length * (scale + 1) - 1
        scale = after_ones / (2 ** (z * length))
        endpoint_rows.append(
            (m, length, scale.numerator.bit_length(), scale.denominator.bit_length())
        )
        assert scale < 2 * (Fraction(3, 2 ** (z + 1)) ** length)

    print("CHECK h1-does-not-pointwise-imply-divstar")
    print(f"WORD=product_m 1^(6^m) 0^({z}*6^m)")
    print(f"PD_FREE_CERTIFICATE=18>{5 + 2*z}")
    print(f"ENDPOINT_CONTRACTION_BASE=3/{2 ** (z + 1)}")
    for m, length, nbits, dbits in endpoint_rows:
        print(
            f"ENDPOINT m={m} L={length} "
            f"scale_num_bits={nbits} scale_den_bits={dbits}"
        )
    print(
        "RESULT=PASS WordH1 is vacuous on this word while a divScale "
        "subsequence tends to zero; the report supplies the quantified proof"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

