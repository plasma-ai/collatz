#!/usr/bin/env python3
"""Exact 2-adic probe of the Tschakaloff ramp identity.

The modular series stop only after every omitted term is divisible by 2^K.
The Padé/Zudilin algebra section is deliberately restricted to z = 1; it is
an arithmetic transposition harness, not a theorem about the ramp argument.
"""

from __future__ import annotations

import argparse
import json
import math
import time
from fractions import Fraction
from pathlib import Path


def valuation2_int(x: int) -> int:
    if x == 0:
        raise ValueError("v2(0) is infinite")
    return (abs(x) & -abs(x)).bit_length() - 1


def valuation2_fraction(x: Fraction) -> int:
    return valuation2_int(x.numerator) - valuation2_int(x.denominator)


def fraction_mod_2k(x: Fraction, modulus: int) -> int:
    if x.denominator % 2 == 0:
        raise ValueError("rational is not 2-adically integral")
    return (
        (x.numerator % modulus)
        * pow(x.denominator % modulus, -1, modulus)
    ) % modulus


def tschakaloff_mod(z: Fraction, precision: int) -> tuple[int, int, int]:
    """T_{9/4}(z) modulo 2^precision and its tail certificate."""

    modulus = 1 << precision
    vz = valuation2_fraction(z)
    if vz < 0:
        raise ValueError("this harness requires a 2-adically integral argument")
    total = 0
    i = 0
    while True:
        exponent = i * (i - 1) // 2
        term_v2 = i * vz + 2 * exponent
        if term_v2 >= precision:
            # v2(term_i) is nondecreasing for i >= 0 because vz >= 0.
            break
        term = z**i * Fraction(4, 9) ** exponent
        assert valuation2_fraction(term) == term_v2
        total = (total + fraction_mod_2k(term, modulus)) % modulus
        i += 1
    return total, i, i * vz + i * (i - 1)


def template_word(length: int) -> list[int]:
    word: list[int] = []
    i = 0
    while len(word) < length:
        word.extend([1] * (2 * i + 2))
        word.append(0)
        i += 1
    return word[:length]


def nu_mod(word: list[int], precision: int) -> int:
    carry = 0
    ones = 0
    for k in range(precision):
        if word[k]:
            carry = 3 * carry + (1 << k)
            ones += 1
    modulus = 1 << precision
    return (
        -carry * pow(pow(3, -1, modulus), ones, modulus)
    ) % modulus


def prefix_data(word: list[int], cutoff: int) -> tuple[Fraction, Fraction, int]:
    """Return P_H, a_H, O_H in nu(w)=P_H+a_H nu(sigma^H w)."""

    prefix = Fraction(0)
    ones = 0
    for k in range(cutoff):
        if word[k]:
            ones += 1
            prefix -= Fraction(1 << k, 3**ones)
    scale = Fraction(1 << cutoff, 3**ones)
    return prefix, scale, ones


def finite_modification_checks(
    base_word: list[int], base_nu: int, precision: int
) -> list[dict]:
    modulus = 1 << precision
    cutoff = 24
    base_prefix, base_scale, base_ones = prefix_data(base_word, cutoff)
    cases = ([0], [2], [1, 7, 10])
    rows = []
    for flips in cases:
        modified = base_word.copy()
        for k in flips:
            modified[k] ^= 1
        direct = nu_mod(modified, precision)
        mod_prefix, mod_scale, mod_ones = prefix_data(modified, cutoff)
        ratio = mod_scale / base_scale
        predicted = (
            fraction_mod_2k(mod_prefix, modulus)
            + fraction_mod_2k(ratio, modulus)
            * (base_nu - fraction_mod_2k(base_prefix, modulus))
        ) % modulus
        rows.append(
            {
                "cutoff": cutoff,
                "flipped_positions": list(flips),
                "base_prefix_ones": base_ones,
                "modified_prefix_ones": mod_ones,
                "affine_multiplier": {
                    "numerator": ratio.numerator,
                    "denominator": ratio.denominator,
                },
                "direct_equals_transport_mod_2K": direct == predicted,
            }
        )
    return rows


def build_AB(
    n: int, beta_num: int, beta_den: int, q1: int, q2: int
) -> tuple[int, int, Fraction, Fraction]:
    """Zudilin's z=1 integer-form algebra from the docket appendix."""

    q = Fraction(q1, q2)
    m = (beta_num * n) // beta_den
    coefficients = [Fraction(1)]
    for j in range(1, n + 1):
        qj = q**j
        new = coefficients + [Fraction(0)]
        for k in range(len(coefficients), 0, -1):
            new[k] = new[k] - qj * coefficients[k - 1]
        coefficients = new
    B_prime = sum(
        coefficients[k] * q ** (k * (k - 1) // 2 + k * m)
        for k in range(n + 1)
    )
    A_prime = sum(
        coefficients[k]
        * sum(
            q ** (k * (k - 1) // 2 + k * m - ell * (ell - 1) // 2)
            for ell in range(0, k + m + 1)
        )
        for k in range(n + 1)
    )
    clearing = Fraction(q2) ** (
        n * (n + 1) // 2 + n * (n - 1) // 2 + n * m
    )
    clearing *= Fraction(q1) ** (m * (m - 1) // 2)
    return n, m, A_prime * clearing, B_prime * clearing


def T_at_one_mod(q1: int, q2: int, precision: int) -> int:
    e = valuation2_int(q2)
    modulus = 1 << precision
    total = 0
    nu = 0
    while True:
        exponent = nu * (nu - 1) // 2
        if e * exponent >= precision:
            return total
        total = (
            total
            + pow(q2, exponent, modulus) * pow(q1, -exponent, modulus)
        ) % modulus
        nu += 1


def pade_rows() -> list[dict]:
    q1, q2 = 9, 4
    e = valuation2_int(q2)
    rows = []
    for n in (6, 8, 10, 12, 14, 16):
        _, m, A_fraction, B_fraction = build_AB(n, 3, 5, q1, q2)
        integral = A_fraction.denominator == B_fraction.denominator == 1
        if not integral:
            rows.append({"n": n, "m": m, "integral": False})
            continue
        A = A_fraction.numerator
        B = B_fraction.numerator
        predicted = (
            e * (n * n + n * m)
            + e * ((n + m) * (n + m + 1) // 2)
        )
        precision = predicted + 96
        residual = (B * T_at_one_mod(q1, q2, precision) - A) % (
            1 << precision
        )
        actual = precision if residual == 0 else valuation2_int(residual)
        height_bits = math.log2(max(abs(A), abs(B)))
        rows.append(
            {
                "n": n,
                "m_floor_3n_over_5": m,
                "integral": True,
                "predicted_v2": predicted,
                "actual_v2": actual,
                "valuation_exact": actual == predicted,
                "height_bits": height_bits,
                "v2_minus_height_bits": actual - height_bits,
            }
        )
    return rows


def first_difference_valuation(left: int, right: int, precision: int) -> int:
    diff = (left - right) % (1 << precision)
    return precision if diff == 0 else valuation2_int(diff)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--precision", type=int, default=4096)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()

    precision = args.precision
    modulus = 1 << precision
    q = Fraction(9, 4)
    z1 = Fraction(8, 9)
    z2 = Fraction(32, 81)
    assert z2 == z1 / q

    word = template_word(precision)
    seed = nu_mod(word, precision)
    T1, terms1, tail1 = tschakaloff_mod(z1, precision)
    T2, terms2, tail2 = tschakaloff_mod(z2, precision)
    original = (
        fraction_mod_2k(Fraction(4, 9), modulus) * T2 - T1
    ) % modulus
    collapsed = (
        -1 - fraction_mod_2k(Fraction(4, 9), modulus) * T2
    ) % modulus
    qdifference_rhs = (
        1 + fraction_mod_2k(z1, modulus) * T2
    ) % modulus

    transports = finite_modification_checks(word, seed, precision)
    pade = pade_rows()

    wrong_z = z1 * q
    T_wrong, wrong_terms, wrong_tail = tschakaloff_mod(wrong_z, precision)
    wrong_qdifference_rhs = (
        1 + fraction_mod_2k(z1, modulus) * T_wrong
    ) % modulus
    wrong_coefficient_value = (
        fraction_mod_2k(Fraction(5, 9), modulus) * T2 - T1
    ) % modulus
    mutations = {
        "Q_wrong_ladder_point": {
            "wrong_argument": {
                "numerator": wrong_z.numerator,
                "denominator": wrong_z.denominator,
            },
            "terms_used": wrong_terms,
            "first_differing_bit": first_difference_valuation(
                T1, wrong_qdifference_rhs, precision
            ),
            "breaks_qdifference_mod_2K": T1 != wrong_qdifference_rhs,
            "omitted_tail_term_v2_lower_bound": wrong_tail,
        },
        "C_coefficient_4_over_9_to_5_over_9": {
            "first_differing_bit": first_difference_valuation(
                seed, wrong_coefficient_value, precision
            ),
            "breaks_ramp_identity_mod_2K": seed != wrong_coefficient_value,
        },
    }

    integrity = {
        "nu_equals_original_mod_2K": seed == original,
        "nu_equals_collapsed_mod_2K": seed == collapsed,
        "qdifference_identity_mod_2K": T1 == qdifference_rhs,
        "all_three_finite_modification_transports": all(
            row["direct_equals_transport_mod_2K"] for row in transports
        ),
        "all_six_pade_forms_integral": all(row["integral"] for row in pade),
        "all_six_predicted_valuations_exact": all(
            row.get("valuation_exact", False) for row in pade
        ),
        "both_mutations_detected": (
            mutations["Q_wrong_ladder_point"]["breaks_qdifference_mod_2K"]
            and mutations["C_coefficient_4_over_9_to_5_over_9"][
                "breaks_ramp_identity_mod_2K"
            ]
        ),
        "all_omitted_series_terms_divisible_by_2K": min(
            tail1, tail2, wrong_tail
        )
        >= precision,
    }
    result = {
        "probe": "tschakaloff_h1_ramp_single_value_collapse",
        "arithmetic": "exact Python integers and fractions",
        "precision_bits": precision,
        "series": {
            "T_9over4_8over9": {
                "terms_used": terms1,
                "omitted_tail_term_v2_lower_bound": tail1,
            },
            "T_9over4_32over81": {
                "terms_used": terms2,
                "omitted_tail_term_v2_lower_bound": tail2,
            },
        },
        "identities": {
            "nu_equals_original_mod_2K": seed == original,
            "nu_equals_collapsed_mod_2K": seed == collapsed,
            "qdifference_identity_mod_2K": T1 == qdifference_rhs,
            "original_equals_collapsed_mod_2K": original == collapsed,
        },
        "finite_modification_transports": transports,
        "pade_z_equals_one_rows": pade,
        "pade_scope": (
            "This is the z=1 exact integer-form/valuation harness only; "
            "it is not a proof or citation for z=32/81."
        ),
        "mutations": mutations,
        "integrity_assertions": integrity,
        "elapsed_seconds": time.monotonic() - started,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    return 0 if all(integrity.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
