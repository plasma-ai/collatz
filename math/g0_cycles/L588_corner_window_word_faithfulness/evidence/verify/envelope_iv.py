#!/usr/bin/env python3
"""Exhaust L588 clause (iv)'s exact (j,c) envelope and method ceiling."""

from __future__ import annotations

import argparse
from decimal import Decimal, localcontext
from fractions import Fraction as F


X_STAR = 17_233_559_145_553_948_757_361
T_ODD = 11_235_001_691_093_021_257_303


def sci(value: F) -> str:
    with localcontext() as context:
        context.prec = 18
        return f"{Decimal(value.numerator) / Decimal(value.denominator):.12E}"


def rho_envelope(j: int, c: int) -> int:
    total = 3 ** (j - 1)
    for i in range(1, j):
        chain_cap = 1 << (c - (j - i))
        realisability_cap = (1 << (2 * i)) * X_STAR
        total += 3 ** (j - 1 - i) * min(chain_cap, realisability_cap)
    return total


def admissible_weights(j: int):
    power3 = 3**j
    c = power3.bit_length()
    cap = (1 << (2 * j)) * X_STAR
    while (1 << c) <= cap:
        yield c
        c += 1


def first_failure(floor: int, max_j: int) -> tuple[int, int] | None:
    for j in range(1, max_j + 1):
        power3 = 3**j
        for c in admissible_weights(j):
            if rho_envelope(j, c) >= floor * ((1 << c) - power3):
                return j, c
    return None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control",
        choices=["lower-floor"],
        help="replace the odd corner floor by 9e21",
    )
    args = parser.parse_args()
    failures: list[str] = []
    effective_floor = 9_000_000_000_000_000_000_000 if args.control else T_ODD

    first = first_failure(effective_floor, 123)
    if first != (123, 195):
        failures.append(f"first failure is {first}, not (123,195)")

    worst_by_index: dict[int, tuple[int, F]] = {}
    pass_through_122 = True
    for j in range(1, 123):
        power3 = 3**j
        ratios = [
            (c, F(rho_envelope(j, c), (1 << c) - power3))
            for c in admissible_weights(j)
        ]
        c_worst, ratio_worst = max(ratios, key=lambda item: item[1])
        worst_by_index[j] = (c_worst, ratio_worst)
        if ratio_worst >= effective_floor:
            pass_through_122 = False
    if not pass_through_122:
        failures.append("envelope does not pass every j<=122")
    if worst_by_index[41][0] != 65:
        failures.append("j=41 worst weight differs")
    if worst_by_index[121][0] != 192:
        failures.append("j=121 worst weight differs")
    if worst_by_index[122][0] != 194:
        failures.append("j=122 worst weight differs")

    # Literal extremal vector at (123,195): c_i=72+i for i>=1.
    literal_carry = 3**122
    caps_hold = True
    for i in range(1, 123):
        c_i = 72 + i
        caps_hold = caps_hold and c_i == 195 - (123 - i)
        caps_hold = caps_hold and (1 << c_i) <= (1 << (2 * i)) * X_STAR
        literal_carry += 3 ** (122 - i) * (1 << c_i)
    closed_carry = 3**122 * (1 + 2**73) - 2**195
    ceiling_checks = {
        "cap_feasible": caps_hold,
        "carry_identity": literal_carry == closed_carry,
        "rho_equality": literal_carry == rho_envelope(123, 195),
        "floor_failure": literal_carry
        >= T_ODD * ((1 << 195) - 3**123),
        "scale_bracket": F(3, 2) ** 125 < T_ODD <= F(3, 2) ** 126,
        "weight_lower_bound": 2**194 < 3**123 < 2**195,
        "window_width": X_STAR - T_ODD < 2**73,
        "modulus_ratio": 2**196 >= (X_STAR - T_ODD) * 2**123,
    }
    for name, result in ceiling_checks.items():
        if not result:
            failures.append(name)

    failure_ratio = F(rho_envelope(123, 195), (1 << 195) - 3**123)
    print(f"CONTROL={args.control or 'none'} EFFECTIVE_FLOOR={effective_floor}")
    print(f"FIRST_FAILURE={first}")
    print(
        "WORST_ROWS="
        f"j41={worst_by_index[41][0]} "
        f"j121={worst_by_index[121][0]}:{sci(worst_by_index[121][1])} "
        f"j122={worst_by_index[122][0]}:{sci(worst_by_index[122][1])}"
    )
    print(f"FAILURE_123_195={sci(failure_ratio)}")
    print(f"EXTREMAL_CARRY={literal_carry}")
    print(f"CHECKED_INDICES=123 FAILURES={len(failures)}")
    for failure in failures:
        print(f"FAIL={failure}")
    print(f"VERDICT={'PASS' if not failures else 'FAIL'}")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
