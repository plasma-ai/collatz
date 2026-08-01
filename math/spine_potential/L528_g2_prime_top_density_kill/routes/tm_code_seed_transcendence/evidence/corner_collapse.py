#!/usr/bin/env python3
"""Exact W6/W6P corner-point check at mu=256/243, k<=10."""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
MU = Fraction(256, 243)
A_EXP = 8
B_EXP = 5
MAX_K = 10


def v2_int(n: int) -> int:
    assert n
    return (abs(n) & -abs(n)).bit_length() - 1


def two_adic_fraction(fr: Fraction, bits: int) -> int:
    modulus = 1 << bits
    assert fr.denominator & 1
    return (fr.numerator % modulus) * pow(fr.denominator, -1, modulus) % modulus


def thue_morse(j: int) -> int:
    return j.bit_count() & 1


def f2_mod(bits: int) -> int:
    modulus = 1 << bits
    z = (MU.numerator * pow(MU.denominator, -1, modulus)) % modulus
    total = 0
    power = 1
    # v2(mu^j)=8j; all later terms vanish modulo 2^bits.
    for j in range((bits + A_EXP - 1) // A_EXP + 1):
        if thue_morse(j):
            total = (total + power) % modulus
        power = (power * z) % modulus
    return total


def poly_add(left: list[int], right: list[int]) -> list[int]:
    size = max(len(left), len(right))
    out = [0] * size
    for i in range(size):
        out[i] = (left[i] if i < len(left) else 0) + (right[i] if i < len(right) else 0)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def shift(poly: list[int], amount: int, sign: int = 1) -> list[int]:
    return [0] * amount + [sign * x for x in poly]


def mul_one_plus_power(poly: list[int], power: int) -> list[int]:
    return poly_add(poly, shift(poly, power))


def mul_one_minus_power(poly: list[int], power: int) -> list[int]:
    return poly_add(poly, shift(poly, power, -1))


def divide_one_minus_power(numerator: list[int], power: int) -> tuple[list[int], list[int]]:
    """Long divide by 1-z^power over Z; return quotient and remainder."""
    work = numerator[:]
    quotient = [0] * max(1, len(work) - power)
    for degree in range(len(work) - 1, power - 1, -1):
        coeff = work[degree]
        if coeff:
            # Leading coefficient of 1-z^power is -1.
            q = -coeff
            quotient[degree - power] += q
            work[degree - power] -= q
            work[degree] += q
    while len(quotient) > 1 and quotient[-1] == 0:
        quotient.pop()
    remainder = work[:power]
    while len(remainder) > 1 and remainder[-1] == 0:
        remainder.pop()
    return quotient, remainder


def evaluate(poly: list[int], z: Fraction) -> Fraction:
    value = Fraction(0)
    for coeff in reversed(poly):
        value = value * z + coeff
    return value


def main() -> int:
    # Rational-function polynomial state: C_1=z, A_1=1-z.
    C = [0, 1]
    A_poly = [1, -1]
    A_value = Fraction(1)
    B_value = Fraction(0)
    rows = []
    all_checks = True

    for k in range(1, MAX_K + 1):
        i = k - 1
        mu_i = MU ** (1 << i)
        B_value += A_value * mu_i / (1 - mu_i ** 2)
        A_value *= 1 - mu_i

        expected_denominator = 13 * (
            3 ** (B_EXP * (1 << (k - 1)))
            + 2 ** (A_EXP * (1 << (k - 1)))
        )
        denominator_holds = B_value.denominator == expected_denominator

        one_minus_z_C = mul_one_minus_power(C, 1)
        D_poly, remainder = divide_one_minus_power(one_minus_z_C, 1 << (k - 1))
        polynomial_divides = all(x == 0 for x in remainder)
        collapsed_value = evaluate(D_poly, MU) / (
            (1 - MU) * (1 + MU ** (1 << (k - 1)))
        )
        direct_C_value = evaluate(C, MU) / (1 - MU ** (1 << k))
        evaluation_agrees = B_value == collapsed_value == direct_C_value

        target_v2 = A_EXP * (1 << k)
        probe_bits = target_v2 + 32
        difference = (f2_mod(probe_bits) - two_adic_fraction(B_value, probe_bits)) % (1 << probe_bits)
        observed_v2 = v2_int(difference)
        valuation_holds = observed_v2 == target_v2

        height = max(abs(B_value.numerator), B_value.denominator)
        height_bit_length = height.bit_length()
        error_power_gt_height = (1 << target_v2) > height
        row = {
            "k": k,
            "denominator_holds": denominator_holds,
            "denominator": B_value.denominator,
            "expected_denominator": expected_denominator,
            "polynomial_divides": polynomial_divides,
            "collapsed_and_direct_evaluations_agree": evaluation_agrees,
            "observed_error_v2": observed_v2,
            "expected_error_v2": target_v2,
            "error_valuation_holds": valuation_holds,
            "height_bit_length": height_bit_length,
            "error_minus_height_bit_length": target_v2 - height_bit_length,
            "error_power_gt_height": error_power_gt_height,
        }
        rows.append(row)
        all_checks = all_checks and denominator_holds and polynomial_divides and evaluation_agrees and valuation_holds

        if k < MAX_K:
            C = poly_add(mul_one_plus_power(C, 1 << k), shift(A_poly, 1 << k))
            A_poly = mul_one_minus_power(A_poly, 1 << k)

    point_margin = (1 << (2 * A_EXP)) > 3 ** B_EXP
    collapse_holds = all_checks
    verdict = {
        "probe_kind": "F(256/243)_corner_denominator_collapse",
        "arithmetic": "exact integer/Fraction and modular arithmetic",
        "mu": "256/243 = 2^8/3^5",
        "k_range": [1, MAX_K],
        "observed_denominator_form": "13*(3^(5*2^(k-1)) + 2^(8*2^(k-1)))",
        "collapse_holds": collapse_holds,
        "point_margin_test": "2^16 > 3^5",
        "point_margin_holds": point_margin,
        "all_error_powers_exceed_heights": all(r["error_power_gt_height"] for r in rows),
        "minimum_error_minus_height_bit_length": min(r["error_minus_height_bit_length"] for r in rows),
        "upgrade_condition_fires": collapse_holds and point_margin,
        "rows": rows,
        "scope": "Same-equation corner instance only; no transport to distinct balanced-code Mahler systems.",
    }
    (HERE / "verdict.json").write_text(json.dumps(verdict, indent=2, sort_keys=True) + "\n")
    print(json.dumps(verdict, indent=2, sort_keys=True))
    assert collapse_holds
    assert point_margin
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
