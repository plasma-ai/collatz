#!/usr/bin/env python3
"""Direct and non-convergent attacks on conductor identity (9)."""

from __future__ import annotations

import argparse
import math

from exact_common import convergents, determinant_data, independently_certified_digits


def generic_identity(
    p1: int,
    q1: int,
    p2: int,
    q2: int,
    mutate_determinant: bool,
) -> tuple[int, int]:
    determinant = abs(p1 * q2 - p2 * q1)
    if mutate_determinant:
        determinant += 1
    if determinant == 0:
        raise ValueError("identity (9) requires a nonzero determinant")
    h = math.gcd((1 << determinant) - 1, 3**determinant - 1)
    d1 = (1 << p1) - 3**q1
    d2 = (1 << p2) - 3**q2
    via_h = math.gcd(h, math.gcd(d1 % h, d2 % h))
    return math.gcd(abs(d1), abs(d2)), via_h


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mutate-determinant", action="store_true")
    parser.add_argument("--mutate-example", action="store_true")
    args = parser.parse_args()

    digits, _ = independently_certified_digits()
    p, q = convergents(digits)

    direct_pairs = 0
    for j in range(8, 14):
        for r in range(3, j - 1):
            d_r = abs((1 << p[r]) - 3**q[r])
            d_j = abs((1 << p[j]) - 3**q[j])
            direct = math.gcd(d_r, d_j)
            determinant, h, via_h = determinant_data(p, q, r, j)
            if args.mutate_determinant:
                determinant += 1
                h = math.gcd((1 << determinant) - 1, 3**determinant - 1)
                via_h = math.gcd(h, math.gcd(d_r % h, d_j % h))
            if direct != via_h:
                raise AssertionError(f"identity (9) fails at {(r, j)}")
            if d_r % 2 == 0 or d_j % 2 == 0 or d_r % 3 == 0 or d_j % 3 == 0:
                raise AssertionError("a conductor is not coprime to 6")
            direct_pairs += 1

    d, h, common = determinant_data(p, q, 8, 13)
    expected_h = 456 if args.mutate_example else 455
    if (d, h, common) != (12, expected_h, 1):
        raise AssertionError(f"(8,13) example mismatch: {(d, h, common)}")

    generic_cases = 0
    for p1 in range(1, 11):
        for q1 in range(1, 11):
            for p2 in range(1, 11):
                for q2 in range(1, 11):
                    if p1 * q2 == p2 * q1:
                        continue
                    direct, via_h = generic_identity(
                        p1, q1, p2, q2, args.mutate_determinant
                    )
                    if direct != via_h:
                        raise AssertionError(
                            f"non-convergent identity fails at {(p1, q1, p2, q2)}"
                        )
                    generic_cases += 1

    residue_witness = None
    for j in range(8, 21):
        for r in range(3, j - 1):
            determinant = abs(p[r] * q[j] - p[j] * q[r])
            if determinant > 5000:
                continue
            d, h, common = determinant_data(p, q, r, j)
            if h > 1 and common > 1:
                residue_witness = (r, j, d, h, common)
                break
        if residue_witness:
            break
    if residue_witness is None:
        raise AssertionError("no residue-sensitive CP witness found in bounded search")

    print(f"PASS identity9_direct_all_pairs_j8_13 pairs={direct_pairs}")
    print(f"PASS identity9_nonconvergent_box cases={generic_cases}")
    print("PASS identity9_example r=8 j=13 d=12 H=455 actual_gcd=1")
    print(
        "PASS identity9_stronger_than_H_equals_one "
        f"residue_sensitive_witness={residue_witness}"
    )


if __name__ == "__main__":
    main()
