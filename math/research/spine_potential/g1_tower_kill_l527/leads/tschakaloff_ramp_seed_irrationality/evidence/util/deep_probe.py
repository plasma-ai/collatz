#!/usr/bin/env python3
"""Depth audit for the AP-ramp single-value reduction and 2-adic forms.

This is a finite exact audit of the formulas used in DERIVATION.md.  It does
not replace the asymptotic proof there.
"""

from __future__ import annotations

import argparse
import json
import math
import time
from fractions import Fraction
from pathlib import Path


def v2_int(x: int) -> int:
    if x == 0:
        raise ValueError("v2(0)")
    return (abs(x) & -abs(x)).bit_length() - 1


def v2_fraction(x: Fraction) -> int:
    return v2_int(x.numerator) - v2_int(x.denominator)


def frac_mod(x: Fraction, modulus: int) -> int:
    assert x.denominator & 1
    return (
        (x.numerator % modulus)
        * pow(x.denominator % modulus, -1, modulus)
    ) % modulus


def T_mod(q1: int, q2: int, z: Fraction, precision: int) -> tuple[int, int]:
    modulus = 1 << precision
    e = v2_int(q2)
    s = v2_fraction(z)
    assert e > 0 and s >= 0 and q1 & 1
    total = 0
    i = 0
    while True:
        tri = i * (i - 1) // 2
        valuation = s * i + e * tri
        if valuation >= precision:
            return total, i
        term = z**i * Fraction(q2, q1) ** tri
        assert v2_fraction(term) == valuation
        total = (total + frac_mod(term, modulus)) % modulus
        i += 1


def ap_word(a: int, b: int, g: int, length: int) -> list[int]:
    word: list[int] = []
    i = 0
    while len(word) < length:
        word.extend([1] * (2 * a * i + b))
        word.extend([0] * g)
        i += 1
    return word[:length]


def nu_mod(word: list[int], precision: int) -> int:
    carry = 0
    ones = 0
    for k, letter in enumerate(word[:precision]):
        if letter:
            carry = 3 * carry + (1 << k)
            ones += 1
    modulus = 1 << precision
    return (
        -carry * pow(pow(3, -1, modulus), ones, modulus)
    ) % modulus


def collapse_row(a: int, b: int, g: int, precision: int) -> dict:
    q1, q2 = 3 ** (2 * a), 2 ** (2 * a)
    z1 = Fraction(2 ** (b + g), 3**b)
    z2 = Fraction(2 ** (b + 2 * a + g), 3 ** (b + 2 * a))
    assert z2 == z1 / Fraction(q1, q2)
    word = ap_word(a, b, g, precision)
    seed = nu_mod(word, precision)
    first, n1 = T_mod(q1, q2, z1, precision)
    second, n2 = T_mod(q1, q2, z2, precision)
    modulus = 1 << precision
    package = (
        frac_mod(Fraction(2, 3) ** b, modulus) * second - first
    ) % modulus
    collapsed = (
        -1
        - frac_mod(
            Fraction(2, 3) ** b * ((1 << g) - 1), modulus
        )
        * second
    ) % modulus
    qdifference = (
        1 + frac_mod(z1, modulus) * second
    ) % modulus
    return {
        "a": a,
        "b": b,
        "g": g,
        "q": [q1, q2],
        "z1": [z1.numerator, z1.denominator],
        "z2": [z2.numerator, z2.denominator],
        "terms": [n1, n2],
        "direct_equals_two_value_package": seed == package,
        "direct_equals_single_value_collapse": seed == collapsed,
        "qdifference": first == qdifference,
    }


def polynomial_coefficients(n: int, q: Fraction) -> list[Fraction]:
    coefficients = [Fraction(1)]
    for j in range(1, n + 1):
        qj = q**j
        new = coefficients + [Fraction(0)]
        for k in range(len(coefficients), 0, -1):
            new[k] -= qj * coefficients[k - 1]
        coefficients = new
    return coefficients


def build_AB_general(
    n: int,
    q1: int,
    q2: int,
    z1: int,
    z2: int,
    beta_num: int = 3,
    beta_den: int = 5,
) -> tuple[int, int, Fraction, Fraction]:
    q = Fraction(q1, q2)
    z = Fraction(z1, z2)
    m = (beta_num * n) // beta_den
    C = polynomial_coefficients(n, q)
    B_prime = sum(
        z ** (-k) * C[k] * q ** (k * (k - 1) // 2 + k * m)
        for k in range(n + 1)
    )
    A_prime = sum(
        C[k]
        * sum(
            z ** (ell - k)
            * q ** (k * (k - 1) // 2 + k * m - ell * (ell - 1) // 2)
            for ell in range(k + m + 1)
        )
        for k in range(n + 1)
    )
    clearing = (
        Fraction(z1) ** n
        * Fraction(z2) ** m
        * Fraction(q1) ** (m * (m - 1) // 2)
        * Fraction(q2) ** (n * n + n * m)
    )
    return m, n, A_prime * clearing, B_prime * clearing


def form_row(a: int, b: int, g: int, n: int) -> dict:
    q1, q2 = 3 ** (2 * a), 2 ** (2 * a)
    z1, z2 = 2 ** (b + 2 * a + g), 3 ** (b + 2 * a)
    m, _, A_fr, B_fr = build_AB_general(n, q1, q2, z1, z2)
    integral = A_fr.denominator == B_fr.denominator == 1
    if not integral:
        return {
            "a": a,
            "b": b,
            "g": g,
            "n": n,
            "m": m,
            "integral": False,
            "denominators": [A_fr.denominator, B_fr.denominator],
        }
    A, B = A_fr.numerator, B_fr.numerator
    e = 2 * a
    s = b + 2 * a + g
    predicted = (
        s * n
        + e * (n * n + n * m)
        + s * (n + m + 1)
        + e * ((n + m) * (n + m + 1) // 2)
    )
    precision = predicted + 80
    target, terms = T_mod(q1, q2, Fraction(z1, z2), precision)
    residual = (B * target - A) % (1 << precision)
    actual = precision if residual == 0 else v2_int(residual)
    height = math.log2(max(abs(A), abs(B)))
    return {
        "a": a,
        "b": b,
        "g": g,
        "n": n,
        "m": m,
        "integral": True,
        "predicted_v2": predicted,
        "actual_v2": actual,
        "valuation_exact": predicted == actual,
        "series_terms": terms,
        "height_bits": height,
        "v2_minus_height_bits": actual - height,
        "normalized_margin": (actual - height) / (a * n * n),
    }


def beta_zero_mutation(n: int) -> dict:
    """The stale beta=0 slice at q=9/4, z=1 must lose the height race."""

    q1, q2 = 9, 4
    m, _, A_fr, B_fr = build_AB_general(
        n, q1, q2, 1, 1, beta_num=0, beta_den=1
    )
    assert m == 0 and A_fr.denominator == B_fr.denominator == 1
    A, B = A_fr.numerator, B_fr.numerator
    predicted = 2 * n * n + 2 * (n * (n + 1) // 2)
    precision = predicted + 80
    target, _ = T_mod(q1, q2, Fraction(1), precision)
    residual = (B * target - A) % (1 << precision)
    actual = precision if residual == 0 else v2_int(residual)
    height = math.log2(max(abs(A), abs(B)))
    return {
        "n": n,
        "m": m,
        "predicted_v2": predicted,
        "actual_v2": actual,
        "valuation_exact": predicted == actual,
        "v2_minus_height_bits": actual - height,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--precision", type=int, default=1024)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()

    collapses = [
        collapse_row(a, b, g, args.precision)
        for a in range(1, 5)
        for b in range(1, 5)
        for g in range(1, 5)
    ]
    form_parameters = ((1, 2, 1), (1, 1, 3), (2, 3, 2), (3, 1, 1))
    forms = [
        form_row(a, b, g, n)
        for a, b, g in form_parameters
        for n in (4, 6, 8, 10, 12, 14, 16)
    ]
    beta_zero = [beta_zero_mutation(n) for n in (8, 12, 16, 20, 24, 28)]
    integrity = {
        "all_64_collapses_exact": all(
            row["direct_equals_two_value_package"]
            and row["direct_equals_single_value_collapse"]
            and row["qdifference"]
            for row in collapses
        ),
        "all_28_forms_integral": all(row["integral"] for row in forms),
        "all_28_form_valuations_exact": all(
            row.get("valuation_exact", False) for row in forms
        ),
        "beta_zero_mutation_valuations_exact": all(
            row["valuation_exact"] for row in beta_zero
        ),
        "beta_zero_mutation_loses_height_race": all(
            row["v2_minus_height_bits"] < 0 for row in beta_zero
        ),
        "golden_certificate_3pow89_lt_2pow144": 3**89 < 2**144,
    }
    result = {
        "probe": "general_even_AP_ramp_depth_audit",
        "arithmetic": "exact Python integers and fractions",
        "bounds": {
            "collapse_grid": "1<=a,b,g<=4 at 1024 bits (or CLI precision)",
            "form_parameters": form_parameters,
            "form_n": [4, 6, 8, 10, 12, 14, 16],
        },
        "collapse_rows": collapses,
        "integer_form_rows": forms,
        "beta_zero_window_mutation_z_equals_one": beta_zero,
        "asymptotic_certificate": {
            "beta": [3, 5],
            "p_adic_coefficient_over_2a": [72, 25],
            "height_coefficient_over_2a": "89/50 * log2(3^2) / (2a) = 89/25 log2(3)",
            "equivalent_integer_inequality": "3^89 < 2^144",
            "certificate_holds": 3**89 < 2**144,
        },
        "integrity_assertions": integrity,
        "elapsed_seconds": time.monotonic() - started,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    return 0 if all(integrity.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
