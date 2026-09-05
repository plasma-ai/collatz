#!/usr/bin/env python3
"""Independent exact check of the L619 prefix-budget mechanism."""

from __future__ import annotations

import argparse
import random
from fractions import Fraction


def shortcut(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--control", action="store_true")
    args = parser.parse_args()

    rng = random.Random(0x619C0DE)
    starts = [1, 3, 5, 7, 9, 27, 31, 97]
    starts += [rng.getrandbits(127) | 1 for _ in range(512)]

    failures: list[str] = []
    prefix_count = 0
    identity_count = 0
    control_planted = False

    for start in starts:
        x = start
        odd_count = 0
        pair_numerator = 0
        direct_budget = Fraction(0)
        affine_carry = 0

        for k in range(123):
            prefix_count += 1
            expected_y = Fraction(2**k * (x + 1), 3**odd_count)
            if expected_y != start + 1 + direct_budget:
                failures.append(f"Y identity: start={start}, k={k}")
            identity_count += 1

            if Fraction(pair_numerator, 3**odd_count) != direct_budget:
                failures.append(f"integer pair: start={start}, k={k}")
            identity_count += 1

            expected_rho = 3**odd_count * (1 + direct_budget) - 2**k
            if expected_rho.denominator != 1 or affine_carry != expected_rho:
                failures.append(f"affine carry: start={start}, k={k}")
            if 2**k * x != 3**odd_count * start + affine_carry:
                failures.append(f"affine orbit: start={start}, k={k}")
            identity_count += 2

            if k == 122:
                break

            if x % 2:
                odd_count += 1
                pair_numerator *= 3
                affine_carry = 3 * affine_carry + 2**k
            else:
                direct_budget += Fraction(2**k, 3**odd_count)
                increment = 2**k
                if args.control and start == 1 and k == 1:
                    increment = 2 ** (k + 1)
                    control_planted = True
                pair_numerator += increment
            x = shortcut(x)

    if args.control and not control_planted:
        failures.append("control site was not reached")

    print(
        "L619 LEG1 mechanism:",
        f"{len(starts)} starts, {prefix_count} prefixes,",
        f"{identity_count} exact identities",
    )
    if failures:
        print("first failure:", failures[0])
        if args.control:
            print("CONTROL FLIPPED: even-step pair increment 2^1 -> 2^2")
        else:
            print("REAL LEG FAILED")
        return 1

    print("REAL LEG PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

