#!/usr/bin/env python3
"""Exact finite audit of the same-TM-function point criterion."""

from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
MAX_K = 10
CASES = [(7, 5), (8, 5), (2, 2), (1, 1), (3, 4), (1, 2)]


def tm(n: int) -> int:
    return n.bit_count() & 1


def poly_eval(poly: list[int], x: Fraction) -> Fraction:
    value = Fraction(0)
    for c in reversed(poly):
        value = value * x + c
    return value


def homogenized(poly: list[int], a: int, b: int, degree: int) -> int:
    total = 0
    ap = 1
    bp = b ** degree
    for i in range(degree + 1):
        total += (poly[i] if i < len(poly) else 0) * ap * bp
        ap *= a
        if i < degree:
            bp //= b
    return total


def v2(n: int) -> int:
    assert n
    return (abs(n) & -abs(n)).bit_length() - 1


def f2_mod(a: int, b: int, r: int, bits: int) -> int:
    modulus = 1 << bits
    z = a * pow(b, -1, modulus) % modulus
    total = 0
    power = 1
    for n in range((bits + r - 1) // r + 1):
        if tm(n):
            total = (total + power) % modulus
        power = power * z % modulus
    return total


def frac_mod(fr: Fraction, bits: int) -> int:
    modulus = 1 << bits
    return fr.numerator * pow(fr.denominator, -1, modulus) % modulus


def audit_case(r: int, s: int) -> dict:
    a, b = 2 ** r, 3 ** s
    alpha = Fraction(a, b)
    rows = []
    for k in range(1, MAX_K + 1):
        m = 1 << (k - 1)
        Tm = [tm(n) for n in range(m)]
        D = [0] * (m + 1)
        for i, c in enumerate(Tm):
            D[i] += c
            D[i + 1] -= c
        D[m] += 1
        T2m = [tm(n) for n in range(2 * m)]
        Bk = poly_eval(T2m, alpha) / (1 - alpha ** (2 * m))
        P = homogenized(D, a, b, m)
        Q = abs(b - a) * (a ** m + b ** m)
        target = 2 * r * m
        bits = target + 24
        diff = (f2_mod(a, b, r, bits) - frac_mod(Bk, bits)) % (1 << bits)
        height = max(abs(Bk.numerator), Bk.denominator)
        rows.append({
            "k": k,
            "m": m,
            "D_at_1": sum(D),
            "gcd_P_Q": math.gcd(abs(P), Q),
            "denominator_exact": Bk.denominator == Q,
            "observed_error_v2": v2(diff),
            "expected_error_v2": target,
            "error_minus_height_bits": target - height.bit_length(),
        })
    point_criterion = 2 ** (2 * r) > 3 ** s
    all_identities = all(
        row["D_at_1"] == 1
        and row["gcd_P_Q"] == 1
        and row["denominator_exact"]
        and row["observed_error_v2"] == row["expected_error_v2"]
        for row in rows
    )
    return {
        "r": r,
        "s": s,
        "alpha": f"2^{r}/3^{s}",
        "real_region": "below_one" if a < b else "above_one",
        "point_criterion_holds": point_criterion,
        "all_exact_identities_pass": all_identities,
        "final_error_minus_height_bits": rows[-1]["error_minus_height_bits"],
        "rows": rows,
    }


cases = [audit_case(r, s) for r, s in CASES]
true_cases = [c for c in cases if c["point_criterion_holds"]]
false_cases = [c for c in cases if not c["point_criterion_holds"]]
checks = {
    "all_exact_identities_pass": all(c["all_exact_identities_pass"] for c in cases),
    "four_registered_positive_controls": len(true_cases) == 4,
    "two_registered_negative_controls": len(false_cases) == 2,
    "positive_controls_have_positive_final_margin": all(c["final_error_minus_height_bits"] > 0 for c in true_cases),
    "negative_controls_have_negative_final_margin": all(c["final_error_minus_height_bits"] < 0 for c in false_cases),
}
verdict = {
    "probe_kind": "finite_audit_same_tm_function_point_criterion",
    "k_range": [1, MAX_K],
    "cases": cases,
    "checks": checks,
    "all_pass": all(checks.values()),
    "scope": "Finite controls only; general candidate proof is GENERALIZATION.md.",
}
(HERE / "generalization_verdict.json").write_text(json.dumps(verdict, indent=2, sort_keys=True) + "\n")
print(json.dumps(verdict, indent=2, sort_keys=True))
assert verdict["all_pass"]
