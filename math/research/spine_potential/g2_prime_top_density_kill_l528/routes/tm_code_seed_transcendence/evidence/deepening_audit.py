#!/usr/bin/env python3
"""Finite adversarial audit of the candidate all-k corner proof, k<=12."""

from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
A, B = 256, 243
MU = Fraction(A, B)
MAX_K = 12


def tm(n: int) -> int:
    return n.bit_count() & 1


def poly_eval(poly: list[int], x: Fraction) -> Fraction:
    value = Fraction(0)
    for c in reversed(poly):
        value = value * x + c
    return value


def homogenized(poly: list[int], a: int, b: int, degree: int) -> int:
    assert len(poly) <= degree + 1
    total = 0
    a_power = 1
    b_power = b ** degree
    for i in range(degree + 1):
        c = poly[i] if i < len(poly) else 0
        total += c * a_power * b_power
        a_power *= a
        if i < degree:
            b_power //= b
    return total


def direct_B(k: int) -> Fraction:
    Ak = Fraction(1)
    value = Fraction(0)
    for i in range(k):
        zi = MU ** (1 << i)
        value += Ak * zi / (1 - zi ** 2)
        Ak *= 1 - zi
    return value


def v2(n: int) -> int:
    assert n
    return (abs(n) & -abs(n)).bit_length() - 1


def f2_mod(bits: int) -> int:
    modulus = 1 << bits
    z = A * pow(B, -1, modulus) % modulus
    value = 0
    power = 1
    for n in range((bits + 7) // 8 + 1):
        if tm(n):
            value = (value + power) % modulus
        power = power * z % modulus
    return value


def frac_mod(fr: Fraction, bits: int) -> int:
    modulus = 1 << bits
    return fr.numerator * pow(fr.denominator, -1, modulus) % modulus


def main() -> int:
    rows = []
    for k in range(1, MAX_K + 1):
        m = 1 << (k - 1)
        Tm = [tm(n) for n in range(m)]
        # D=z^m+(1-z)T_m.
        D = [0] * (m + 1)
        for i, c in enumerate(Tm):
            D[i] += c
            D[i + 1] -= c
        D[m] += 1

        T2m = [tm(n) for n in range(2 * m)]
        b_from_prefix = poly_eval(T2m, MU) / (1 - MU ** (2 * m))
        b_direct = direct_B(k)
        b_collapsed = poly_eval(D, MU) / ((1 - MU) * (1 + MU ** m))
        P = homogenized(D, A, B, m)
        Q = 13 * (A ** m + B ** m)
        expected_fraction = Fraction(-B * P, Q)

        target = 16 * m
        bits = target + 24
        diff = (f2_mod(bits) - frac_mod(b_direct, bits)) % (1 << bits)
        height = max(abs(b_direct.numerator), b_direct.denominator)
        row = {
            "k": k,
            "m": m,
            "D_at_1": sum(D),
            "gcd_homogenized_numerator_predicted_denominator": math.gcd(abs(P), Q),
            "three_B_forms_agree": b_direct == b_from_prefix == b_collapsed == expected_fraction,
            "reduced_denominator_exact": b_direct.denominator == Q,
            "observed_error_v2": v2(diff),
            "expected_error_v2": target,
            "height_lt_10Q": height < 10 * Q,
            "height_lt_error_power": height < (1 << target),
            "height_bits": height.bit_length(),
        }
        rows.append(row)

    all_pass = all(
        row["D_at_1"] == 1
        and row["gcd_homogenized_numerator_predicted_denominator"] == 1
        and row["three_B_forms_agree"]
        and row["reduced_denominator_exact"]
        and row["observed_error_v2"] == row["expected_error_v2"]
        and row["height_lt_10Q"]
        and row["height_lt_error_power"]
        for row in rows
    )
    verdict = {
        "probe_kind": "finite_shadow_audit_of_all_k_corner_candidate",
        "k_range": [1, MAX_K],
        "exact_arithmetic": True,
        "all_pass": all_pass,
        "rows": rows,
        "scope": "Finite adversarial audit only; the general proof is in DEEPENING.md.",
    }
    (HERE / "deepening_verdict.json").write_text(json.dumps(verdict, indent=2, sort_keys=True) + "\n")
    print(json.dumps(verdict, indent=2, sort_keys=True))
    assert all_pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
