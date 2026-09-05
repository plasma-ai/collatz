#!/usr/bin/env python3
"""Independent refutation-first check of the candidate proof's two seams.

This script deliberately does not import either probe module.  It compares
the cleared linear form with a direct p-adic evaluation of I_n, and compares
finite AP blocks with their two Tschakaloff partial sums as exact fractions.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


def v2(x: int) -> int:
    if x == 0:
        raise ValueError
    x = abs(x)
    return (x & -x).bit_length() - 1


def vf(x: Fraction) -> int:
    return v2(x.numerator) - v2(x.denominator)


def mod_fraction(x: Fraction, modulus: int) -> int:
    assert x.denominator % 2
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def poly(n: int, q: Fraction) -> list[Fraction]:
    p = [Fraction(1)]
    for j in range(1, n + 1):
        old = p
        p = [Fraction(0)] * (len(old) + 1)
        for k, coefficient in enumerate(old):
            p[k] += coefficient
            p[k + 1] -= coefficient * q**j
    return p


def direct_T(q: Fraction, z: Fraction, bits: int) -> int:
    modulus = 1 << bits
    total = 0
    i = 0
    while True:
        term = z**i * q ** (-(i * (i - 1) // 2))
        if vf(term) >= bits:
            return total
        total = (total + mod_fraction(term, modulus)) % modulus
        i += 1


def one_form(a: int, b: int, g: int, n: int) -> dict:
    q1, q2 = 3 ** (2 * a), 2 ** (2 * a)
    zn, zd = 2 ** (b + 2 * a + g), 3 ** (b + 2 * a)
    q, z = Fraction(q1, q2), Fraction(zn, zd)
    m = 3 * n // 5
    coefficients = poly(n, q)
    b0 = sum(
        z ** (-k) * coefficients[k] * q ** (k * (k - 1) // 2 + k * m)
        for k in range(n + 1)
    )
    a0 = sum(
        coefficients[k]
        * sum(
            z ** (ell - k)
            * q ** (k * (k - 1) // 2 + k * m - ell * (ell - 1) // 2)
            for ell in range(k + m + 1)
        )
        for k in range(n + 1)
    )
    D = (
        Fraction(zn) ** n
        * Fraction(zd) ** m
        * Fraction(q1) ** (m * (m - 1) // 2)
        * Fraction(q2) ** (n * n + n * m)
    )
    A, B = D * a0, D * b0
    assert A.denominator == B.denominator == D.denominator == 1
    A, B, Dint = A.numerator, B.numerator, D.numerator

    s, e = b + 2 * a + g, 2 * a
    prediction = (
        s * n
        + e * (n * n + n * m)
        + s * (n + m + 1)
        + e * ((n + m) * (n + m + 1) // 2)
    )
    bits = prediction + 64
    modulus = 1 << bits
    linear = (B * direct_T(q, z, bits) - A) % modulus

    # A second evaluation starts from I_n itself rather than equation (8).
    direct_I = 0
    t = n + 1
    direct_terms = 0
    while True:
        R = Fraction(1)
        for j in range(1, n + 1):
            R *= 1 - q ** (j - t)
        term = R * z ** (t + m) * q ** (-(t + m) * (t + m - 1) // 2)
        cleared = Dint * term
        if vf(cleared) >= bits:
            break
        direct_I = (direct_I + mod_fraction(cleared, modulus)) % modulus
        direct_terms += 1
        t += 1

    actual = bits if linear == 0 else v2(linear)
    return {
        "parameters": [a, b, g, n],
        "m": m,
        "direct_I_terms": direct_terms,
        "linear_form_equals_direct_I_mod_2K": linear == direct_I,
        "predicted_v2": prediction,
        "actual_v2": actual,
        "exact_valuation": prediction == actual,
    }


def block_identity(a: int, b: int, g: int, blocks: int) -> dict:
    q = Fraction(3 ** (2 * a), 2 ** (2 * a))
    z1 = Fraction(2 ** (b + g), 3**b)
    z2 = Fraction(2 ** (b + 2 * a + g), 3 ** (b + 2 * a))
    word_sum = Fraction(0)
    r = 0
    O = 0
    for i in range(blocks):
        depth = 2 * a * i + b
        for j in range(depth):
            O += 1
            word_sum -= Fraction(2 ** (r + j), 3**O)
        r += depth + g
    t1 = sum(z1**i * q ** (-(i * (i - 1) // 2)) for i in range(blocks))
    t2 = sum(z2**i * q ** (-(i * (i - 1) // 2)) for i in range(blocks))
    package = Fraction(2, 3) ** b * t2 - t1
    return {
        "parameters": [a, b, g, blocks],
        "exact_fraction_equality": word_sum == package,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    forms = [
        one_form(a, b, g, n)
        for a, b, g in ((1, 2, 1), (2, 1, 3), (3, 4, 2))
        for n in (3, 5, 7, 9, 11)
    ]
    blocks = [
        block_identity(a, b, g, 9)
        for a, b, g in ((1, 2, 1), (2, 1, 3), (3, 4, 2), (4, 3, 4))
    ]
    checks = {
        "all_15_linear_forms_equal_direct_I": all(
            row["linear_form_equals_direct_I_mod_2K"] for row in forms
        ),
        "all_15_valuations_exact": all(row["exact_valuation"] for row in forms),
        "all_4_block_regroupings_exact": all(
            row["exact_fraction_equality"] for row in blocks
        ),
    }
    output = {
        "audit": "independent_candidate_proof_seam_check",
        "forms": forms,
        "block_identities": blocks,
        "checks": checks,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
