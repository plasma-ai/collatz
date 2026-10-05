#!/usr/bin/env python3
"""Exact finite checks of Theorem CS's coprime SP counterexample.

Run from anywhere: python3 coprime_sp_separation.py [OUTPUT_JSON].
Stdlib only; a few seconds. Default output uses a fresh temporary directory.
Every failure produces exit 1, including under python -O.

The universal construction and proof are on the coprime_sp_separation_obstruction
lead. This driver checks the two fixed Pade pairs, their determinant, the
bounded even-coefficient factors, and expanded pairs at m=1..9 (r=9..2559).
At each m it checks degree, norm upper bound, exact formal order, exact 2-adic
remainder valuation, the real-value identity and ratio bound, and the modular
witness. The exact SP and failed-SR2 conditions are required for m>=5; the
stronger coefficient box is required at m=9. Coprimality uses the displayed
determinant/parity certificate at all nine levels and independent modular
Euclidean checks at m=1..6. A small coprime counterexample at r=4 is checked
separately. Three mutations must fail: wrong factor value, removing the
coprimality repair, and omitting the Thue-Morse prefix multiplier.

Finite computations corroborate identities and witnesses. They do not replace
the lead's all-m proof and do not establish a whole-class orbit exclusion.
"""

from __future__ import annotations

import argparse
import json
import tempfile
from fractions import Fraction
from pathlib import Path

ALPHA = Fraction(128, 243)
P1 = [-1, 0, 1, 1, 1, 0, -1, -2]
Q1 = [-1, -1, -1, 0, 0, 1, 1, 1]
P2 = [1, -1, -1, 1, -1, 1, 1, -1]
Q2 = [1, 0, 0, 0, 0, 0, 0, 0, 1]
ELL = [-128, 243]


def norm(p):
    return sum(map(abs, p))


def add(p, q, scale=1):
    result = list(p) + [0] * max(0, len(q) - len(p))
    for j, coefficient in enumerate(q):
        result[j] += scale * coefficient
    return result


def multiply(p, q):
    result = [0] * (len(p) + len(q) - 1)
    left = [(i, c) for i, c in enumerate(p) if c]
    right = [(j, c) for j, c in enumerate(q) if c]
    for i, a in left:
        for j, b in right:
            result[i + j] += a * b
    return result


def inflate(p, step):
    result = [0] * ((len(p) - 1) * step + 1)
    for j, coefficient in enumerate(p):
        result[j * step] = coefficient
    return result


def value(p, x):
    result = 0
    for coefficient in reversed(p):
        result = result * x + coefficient
    return result


def cleared_value(p, degree):
    """Return 243**degree * p(128/243), without repeated Fraction reductions."""
    if len(p) > degree + 1:
        raise ValueError("clearing degree too small")
    result = 0
    power = 1
    for j in range(degree, -1, -1):
        result = result * 128 + (p[j] if j < len(p) else 0) * power
        power *= 243
    return result


def even_factor(h):
    """CS3: the unique even representatives modulo 243 at nonconstant sites."""
    if h < 0:
        raise ValueError("negative degree")
    coefficients = [0] * (h + 1)
    residual = 1
    for k in range(h, 0, -1):
        coefficient = residual * pow(pow(128, k, 243), -1, 243) % 243
        if coefficient % 2:
            coefficient -= 243
        difference = residual - coefficient * 128 ** k
        if difference % 243:
            raise ArithmeticError("factor construction lost divisibility")
        residual = difference // 243
        coefficients[k] = coefficient
    coefficients[0] = residual
    return coefficients


def tm_coefficient(n):
    return -1 if n.bit_count() % 2 else 1


def remainder_prefix(p, q, length):
    source = [tm_coefficient(n) for n in range(length)]
    out = [-p[j] if j < len(p) else 0 for j in range(length)]
    for k, coefficient in enumerate(q):
        if coefficient:
            for j in range(k, length):
                out[j] += coefficient * source[j - k]
    return out


def tm_value_mod(bits):
    """Evaluate the binary product; omitted factors equal 1 modulo 2**bits."""
    modulus = 1 << bits
    power = 128 * pow(243, -1, modulus) % modulus
    valuation = 7
    result = 1
    while valuation < bits:
        result = result * (1 - power) % modulus
        power = power * power % modulus
        valuation *= 2
    return result


def trim_mod(p, prime):
    result = [c % prime for c in p]
    while result and not result[-1]:
        result.pop()
    return result


def modular_gcd_degree(p, q, prime=101):
    p, q = trim_mod(p, prime), trim_mod(q, prime)
    while q:
        inverse = pow(q[-1], -1, prime)
        while len(p) >= len(q):
            scale = p[-1] * inverse % prime
            shift = len(p) - len(q)
            for j, coefficient in enumerate(q):
                p[j + shift] = (p[j + shift] - scale * coefficient) % prime
            while p and not p[-1]:
                p.pop()
        p, q = q, p
    return len(p) - 1


def construct(m, repair=True, multiplier=True):
    step = 1 << m
    factor = even_factor(2 * step - 2)
    companion = add(factor, ELL, 2) if repair else factor[:]
    numerator = add(multiply(factor, inflate(P1, step)),
                    multiply(companion, inflate(P2, step)), 2)
    if multiplier:
        prefix = [tm_coefficient(n) for n in range(step)]
        numerator = multiply(prefix, numerator)
    denominator = add(multiply(factor, inflate(Q1, step)),
                      multiply(companion, inflate(Q2, step)), 2)
    return numerator, denominator, factor, companion


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", type=Path)
    args = parser.parse_args()
    if args.output is None:
        args.output = Path(tempfile.mkdtemp(prefix="coprime_sp_")) / "report.json"
    checks, failures, rows = [], [], []

    def check(name, condition):
        checks.append({"name": name, "ok": bool(condition)})
        if not condition:
            failures.append(name)

    first = remainder_prefix(P1, Q1, 17)
    second = remainder_prefix(P2, Q2, 17)
    cross = add(multiply(P1, Q2), multiply(P2, Q1), -1)
    check("CS1 first remainder", first[:15] == [0] * 15 and first[15] == 2)
    check("CS1 second remainder", second[:16] == [0] * 16)
    check("CS1 determinant", cross == [0] * 15 + [-2])
    check("fixed norms and endpoint values",
          (norm(P1), norm(Q1), norm(P2), norm(Q2), sum(Q1), sum(Q2))
          == (7, 6, 8, 2, 0, 2))
    check("positive real B bound", 1 - ALPHA - ALPHA ** 2 == Fraction(11561, 59049))
    check("geometric contraction", 2 * 243 ** 13 < 128 ** 15)
    check("SR2 bound below one from L=32", 2510 * 2 ** 14 < 18 * 2 ** 32)
    check("uniform SP norm comparison from L=32", 32726 < 1710 * 32)
    check("SP coefficient box from L=512", 5678 <= 20 * 512 - 1)

    # A compact counterexample whose denominator already satisfies the SP box.
    small_q = [-7, 0, 7, 17, 19, 17, 12, 12, 5]
    small_p = [-7, 7, 14, 3, 2, -19, -21, -1, 10]
    check("r=4 coprime exact SP witness",
          norm(small_p) + norm(small_q) == 180
          and 180 <= 9 * 10 * 19 and max(map(abs, small_q)) == 19
          and remainder_prefix(small_p, small_q, 13) == [0] * 13
          and modular_gcd_degree(small_p, small_q) == 0
          and small_p[-1] % 101 != 0 and small_q[-1] % 101 != 0
          and 0 < 251 * abs(value(small_q, ALPHA))
          < 18 * norm(small_q) * ALPHA ** 13)

    for m in range(1, 10):
        step, r = 1 << m, 5 * (1 << m) - 1
        h = 2 * step - 2
        p, q, factor, companion = construct(m)
        prefix = [tm_coefficient(n) for n in range(step)]
        binary_product = [1]
        for j in range(m):
            binary_product = multiply(binary_product, [1] + [0] * ((1 << j) - 1) + [-1])
        check(f"m={m}: binary product", binary_product == prefix)
        check(f"m={m}: factor identity", cleared_value(factor, h) == 1)
        check(f"m={m}: factor size and parity",
              max(map(abs, factor)) < 271 and norm(factor) <= 271 * (h + 1)
              and factor[0] % 2 == 1 and all(c % 2 == 0 for c in factor[1:]))
        check(f"m={m}: coprimality certificate",
              add(companion, factor, -1) == [2 * c for c in ELL] + [0] * (h - 1)
              and companion[0] % 2 == 1 and all(c % 2 == 0 for c in companion[1:])
              and q[0] == factor[0] - 512 and q[0] % 2 == 1
              and sum(q) == 4 * sum(companion))
        if m <= 6:
            prime = next(p0 for p0 in (101, 103, 107, 109)
                         if p[-1] % p0 and q[-1] % p0)
            check(f"m={m}: independent modular gcd", modular_gcd_degree(p, q, prime) == 0)
        check(f"m={m}: degree", len(p) - 1 <= 2 * r - 1 and len(q) - 1 <= 2 * r)
        size = norm(p) + norm(q)
        upper = 271 * (2 * step - 1) * (23 * step + 10) + 1484 * (8 * step + 2)
        check(f"m={m}: derived norm bound",
              size <= upper == 12466 * step ** 2 + 11059 * step + 258
              and upper <= 32726 * step ** 2 and max(map(abs, q)) <= 5678)
        remainder = remainder_prefix(p, q, 15 * step + 1)
        check(f"m={m}: exact formal order",
              remainder[:15 * step] == [0] * (15 * step)
              and remainder[15 * step] == 2 * factor[0])
        bits, predicted = 105 * step + 8, 105 * step + 1
        nq, np = cleared_value(q, 2 * r), cleared_value(p, 2 * r)
        residue = (nq * tm_value_mod(bits) - np) % (1 << bits)
        check(f"m={m}: exact 2-adic valuation",
              residue != 0 and (residue & -residue).bit_length() - 1 == predicted)
        real_value = Fraction(nq, 243 ** (2 * r))
        check(f"m={m}: real-value identity",
              real_value == value(add(Q1, Q2, 2), ALPHA ** step) / 243 ** h
              and real_value > 0)
        ratio = 251 * real_value / (18 * norm(q) * ALPHA ** (3 * r + 1))
        ratio_bound = Fraction(2510 * 2 ** 14, 18 * 2 ** step)
        check(f"m={m}: geometric ratio bound", ratio < ratio_bound)
        check(f"m={m}: modular witness",
              pow(128, h, 115) * sum(factor) % 115 == 1
              and sum(q) % 5 != 0 and sum(q) % 23 != 0)
        sp_bound = (2 * r + 1) * (2 * r + 2) * (4 * r + 3)
        if m >= 5:
            check(f"m={m}: exact SP and failed SR2", size <= sp_bound and ratio < 1)
        if m == 9:
            check("m=9: stronger SP coefficient box", max(map(abs, q)) <= 4 * r + 3)
        rows.append({"m": m, "r": r, "h": h, "total_norm": size,
                     "SP_norm_bound": sp_bound, "Q_height": max(map(abs, q)),
                     "formal_order": 15 * step, "remainder_valuation": predicted,
                     "Q_sum_mod_115": sum(q) % 115,
                     "SR2_holds": ratio > 1,
                     "ratio_bound_numerator": 2510 * 2 ** 14,
                     "ratio_bound_denominator": 18,
                     "ratio_bound_power_of_two": -step})

    # Mutations preserve enough of the construction to target the named seams.
    corrupted = even_factor(6)
    corrupted[0] += 2
    check("mutation: changed constant breaks exact value", cleared_value(corrupted, 6) != 1)
    p_bad, q_bad, _, _ = construct(3, repair=False)
    check("mutation: removing coprimality repair gives a common factor",
          modular_gcd_degree(p_bad, q_bad) > 0)
    p_bad, q_bad, _, _ = construct(3, multiplier=False)
    check("mutation: missing binary multiplier breaks order",
          any(remainder_prefix(p_bad, q_bad, 120)))

    report = {"verdict": "FAIL" if failures else "PASS", "failures": failures,
              "checks": checks, "expanded_pairs": rows,
              "standing": "finite author checks; universal proof on the lead"}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    if failures:
        print("FAIL coprime_sp_separation:", failures)
        print(args.output)
        return 1
    print("PASS coprime_sp_separation: fixed pair determinant, m=1..9, "
          "exact SP and failed SR2 at m=5..9, coprimality certificates 9/9, "
          "modular gcds 6/6, mutations detected 3/3")
    print(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
