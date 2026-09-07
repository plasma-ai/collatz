#!/usr/bin/env python3
"""Exact finite checks behind the PB4 route (lead sections 7b through 7d).

Usage:
    python3 pb4_tschakaloff_verdict.py [OUTPUT_JSON]

Without OUTPUT_JSON, a fresh directory outside evidence/ is used. Runtime:
a few seconds. Every failed obligation determines a nonzero exit, also with -O.

Legs (all exact integers / Fractions, stdlib only):

  A. THEOREM U's seed formula for the PB4 germ d* = 2 + mu(xi*),
     xi* = prod_{n>=1} 1^n 0: the I.1 deposit ledger of d*, built letter by
     letter, equals -251/115 - (4/27) theta modulo 2^K, with
     theta = sum_{k>=1} alpha^{o_k}, o_k = (k^2 + 3k - 2)/2, alpha = 128/243;
     the two rational controls mu(0^inf) -> -287/115, mu(1^inf) -> -251/115.
  B. The Tschakaloff identity alpha * theta = T(alpha^2) - 1 modulo 2^K,
     T(z) = sum_k alpha^{C(k,2)} z^k.
  C. For n = 1..N: the Pade denominator Q_n(z) = sum_k (-1)^k [n;k]_alpha
     alpha^{kn} z^k kills the z^m coefficients of Q_n T for m in [n+1, 2n];
     the remainder coefficients r_m for m = 2n+1, 2n+2 equal the closed form
     alpha^{C(m,2)} (alpha^{n+1-m}; alpha)_n; v_2(r_{2n+1}) = 7 n(3n+1)/2;
     v_2(R_n(alpha^2)) = 7 (3n^2 + 9n + 4)/2 with the next term strictly
     higher; 243^{n^2+2n} clears Q_n(alpha^2) and P_n(alpha^2); the exact
     rational bounds [n;k]_alpha < 5, |Q_n(alpha^2)| < 11, |P_n(alpha^2)| < 33;
     and the margin certificate
     2^{7(3n^2+9n+4)} > 243^{2(n^2+2n)} * 2^{21n+28}.
  C2. Full-parameter grid m=1,2,3; a=0,1,2,5; n=1,2,3,4,6, with the
     evaluated remainder computed modulo 2^(V_n+8) from its convergent series.
  C3. TP: n=1..8, three literal cylinder lifts per prefix, exact affine
     precision and integer-form valuation; the stopping rule on these 24 seeds
     and on z=1..256; an affine-constant mutation must be rejected.
  C4. SP: forty exact kernel witnesses (five fixed source families, r=1..8),
     the order and polynomial height, the evaluation-annihilator construction,
     and rational controls where nonvanishing fails.
  C5. SR: real-separation certificates on those forty finite witnesses;
     64 bounded-coefficient factors G_h with G_h(128/243)=243^(-h),
     the normalization margin, and three exact asymptotic-profile samples.
     Perturbing G_h's constant coefficient must be detected for all 64 h.
  D. Certificates: 3^10 < 2^21; 3^4 < 2^9; 101^2 > 5 * 45^2;
     (alpha; alpha)_inf > 1/5 via (1-a)(1-a^2)(1 - a^3/(1-a)).
  E. Mutations that must fail: base 243 -> 2187 (the margin certificate
     fails at every degree: 2^21 < 2187^2); Q_n without the alpha^{kn}
     factor (the order property fails); deposit sign flipped (the ledger
     identity fails).

Finite scope only: nothing here proves the irrationality of T(alpha^2); the
argument is the lead's Lemma. TP, TW and the conditional SR criterion are
proved on the lead, not by this finite computation.
"""

from __future__ import annotations

import argparse
import json
import math
import random
import tempfile
from functools import lru_cache
from fractions import Fraction
from pathlib import Path

A_NUM, B_DEN = 128, 243
ALPHA = Fraction(A_NUM, B_DEN)
K_BITS = 3000
SOURCE_LETTERS = 1200
PADE_DEGREES = 24


def v2_fraction(x: Fraction) -> int:
    if x == 0:
        raise AssertionError("v2 of zero requested")
    n, d = x.numerator, x.denominator
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    while d % 2 == 0:
        d //= 2
        v -= 1
    return v


def frac_mod(fr: Fraction, mod: int) -> int:
    return (fr.numerator % mod) * pow(fr.denominator, -1, mod) % mod


def xi_star(length: int) -> list[int]:
    out: list[int] = []
    n = 1
    while len(out) < length:
        out.extend([1] * n)
        out.append(0)
        n += 1
    return out[:length]


def mu(xi: list[int]) -> list[int]:
    eps: list[int] = []
    for x in xi:
        eps.append(x)
        eps.append(1 - x)
    return eps


def ledger_seed(eps: list[int], mod: int, sign: int = 1) -> int:
    """I.1: nu = -1 - sum_j 2^{p_j} 3^{-D_{j+1}}, p_j = D_{j+1} + j (mod 2^K).

    sign = -1 flips every deposit (the mutation control)."""
    inv3 = pow(3, -1, mod)
    total = 0
    depth_sum = 0
    for j, e in enumerate(eps):
        depth_sum += 2 + e
        p = depth_sum + j
        if p >= K_BITS:
            break
        total = (total + pow(2, p, mod) * pow(inv3, depth_sum, mod)) % mod
    return (-1 - sign * total) % mod


def theta_mod(mod: int) -> int:
    inv243 = pow(B_DEN, -1, mod)
    total = 0
    k = 1
    while True:
        o = (k * k + 3 * k - 2) // 2
        if 7 * o >= K_BITS:
            return total
        total = (total + pow(2, 7 * o, mod) * pow(inv243, o, mod)) % mod
        k += 1


def tschakaloff_at_alpha_sq_mod(mod: int) -> int:
    inv243 = pow(B_DEN, -1, mod)
    total = 0
    k = 0
    while True:
        e = k * (k - 1) // 2 + 2 * k
        if 7 * e >= K_BITS:
            return total
        total = (total + pow(2, 7 * e, mod) * pow(inv243, e, mod)) % mod
        k += 1


@lru_cache(maxsize=None)
def gaussian_binomial(n: int, k: int, q: Fraction) -> Fraction:
    if k < 0 or k > n:
        return Fraction(0)
    num = Fraction(1)
    den = Fraction(1)
    for i in range(1, k + 1):
        num *= 1 - q ** (n - k + i)
        den *= 1 - q ** i
    return num / den


def pochhammer(x: Fraction, q: Fraction, n: int) -> Fraction:
    out = Fraction(1)
    for i in range(n):
        out *= 1 - q ** i * x
    return out


def tschakaloff_coefficient(j: int) -> Fraction:
    return ALPHA ** (j * (j - 1) // 2)


def pade_leg(n: int, drop_power: bool = False, m: int = 1,
             a: int = 2, return_pair: bool = False) -> dict:
    base = ALPHA ** m
    q_coeffs = [
        (-1) ** k * gaussian_binomial(n, k, base)
        * (Fraction(1) if drop_power else base ** (k * n))
        for k in range(n + 1)
    ]
    top = 2 * n + 2
    product = []
    for ell in range(top + 1):
        c = Fraction(0)
        for k in range(0, min(n, ell) + 1):
            j = ell - k
            c += q_coeffs[k] * base ** (j * (j - 1) // 2)
        product.append(c)
    order_ok = all(product[m] == 0 for m in range(n + 1, 2 * n + 1))
    if drop_power:
        return {"order_ok": order_ok}
    closed_ok = all(
        product[ell] == base ** (ell * (ell - 1) // 2)
        * pochhammer(base ** (n + 1 - ell), base, n)
        for ell in (2 * n + 1, 2 * n + 2)
    )
    lead_v2 = v2_fraction(product[2 * n + 1])
    z0 = ALPHA ** a
    remainder_lead_v2 = v2_fraction(product[2 * n + 1] * z0 ** (2 * n + 1))
    remainder_next_v2 = v2_fraction(product[2 * n + 2] * z0 ** (2 * n + 2))
    predicted_lead = 7 * m * n * (3 * n + 1) // 2
    predicted_remainder = predicted_lead + 7 * a * (2 * n + 1)
    clearing = m * n * n + a * n
    q_at = sum(q_coeffs[k] * z0 ** k for k in range(n + 1))
    p_at = sum(product[m] * z0 ** m for m in range(n + 1))
    q_int = Fraction(B_DEN) ** clearing * q_at
    p_int = Fraction(B_DEN) ** clearing * p_at
    binomials_bounded = all(
        gaussian_binomial(n, k, base) < 5 for k in range(n + 1)
    )
    margin_ok = (
        2 ** (2 * predicted_remainder)
        > B_DEN ** (2 * clearing) * 2 ** (7 * (m + a) * n + 14 * a)
    )
    if return_pair:
        if q_int.denominator != 1 or p_int.denominator != 1:
            raise AssertionError("Pade clearing failed")
        return {"q": q_int.numerator, "p": p_int.numerator}
    bits = predicted_remainder + 8
    modulus = 1 << bits
    t_mod = series_mod(m, a, bits)
    rem_mod = (frac_mod(q_at, modulus) * t_mod - frac_mod(p_at, modulus)) % modulus
    evaluated_v2 = v2_fraction(Fraction(rem_mod)) if rem_mod else None
    return {
        "n": n,
        "m": m,
        "a": a,
        "order_ok": order_ok,
        "closed_form_ok": closed_ok,
        "lead_v2_ok": lead_v2 == predicted_lead,
        "remainder_v2_ok": remainder_lead_v2 == predicted_remainder,
        "evaluated_remainder_v2_ok": evaluated_v2 == predicted_remainder,
        "q_is_2adic_unit": v2_fraction(q_at) == 0,
        "next_term_higher": remainder_next_v2 > predicted_remainder,
        "clearing_ok": q_int.denominator == 1 and p_int.denominator == 1,
        "binomials_below_5": binomials_bounded,
        "q_bound_ok": abs(q_at) < 11,
        "p_bound_ok": abs(p_at) < 33,
        "margin_ok": margin_ok,
        "v2_remainder": remainder_lead_v2,
        "cleared_bits": max(abs(q_int.numerator).bit_length(),
                            abs(p_int.numerator).bit_length()),
    }


def series_mod(m: int, a: int, bits: int) -> int:
    """T_(alpha^m)(alpha^a) modulo 2^bits; the omitted tail has that valuation.

    Its exponents increase after k=1, including when a=0.
    """
    modulus = 1 << bits
    alpha_mod = frac_mod(ALPHA, modulus)
    total = 0
    k = 0
    while True:
        exponent = m * k * (k - 1) // 2 + a * k
        if k >= 2 and 7 * exponent >= bits:
            return total
        total = (total + pow(alpha_mod, exponent, modulus)) % modulus
        k += 1


def literal_cylinder(word: list[int]) -> tuple[int, int]:
    """Lift a seed using actual integer endpoints, without the deposit sum."""
    seed = terminal = nclock = dclock = 0
    for depth in word:
        modulus = 1 << (depth + 1)
        digit = ((2 ** depth - terminal) * pow(3 ** dclock, -1, modulus)) % modulus
        seed += digit * 2 ** nclock
        terminal += digit * 3 ** dclock
        if terminal <= 0 or v2_fraction(Fraction(terminal)) != depth:
            raise AssertionError("literal cylinder depth mismatch")
        terminal = (3 ** depth * (terminal // 2 ** depth) + 1) // 2
        nclock += depth + 1
        dclock += depth
    return seed, nclock


def prefix_threshold(z: int) -> tuple[int, int]:
    """The least Padé index of TP, guarded by its proved quadratic bound."""
    c = 40480 * z + 70642
    h = (c - 1).bit_length()
    coarse = 1
    while 5 * coarse * coarse + 31 * coarse + 28 < 2 * h:
        coarse += 1
    for n in range(1, coarse + 1):
        length = 3 * n * n + 9 * n + 4
        valuation = 7 * length // 2
        clearing = n * n + 2 * n
        if 2 ** valuation > c * 243 ** clearing:
            return n, length
    raise AssertionError("TP index not found within its proved bound")


def prefix_checks(check) -> tuple[list[dict], bool]:
    rows = []
    mutant_results = []
    seeds = list(range(1, 257))
    for n in range(1, 9):
        length = 3 * n * n + 9 * n + 4
        valuation = 7 * length // 2
        clearing = n * n + 2 * n
        word = [2 + e for e in mu(xi_star(length // 2))]
        first, nclock = literal_cylinder(word)
        check(f"TP n={n}: balanced clock", nclock == valuation)
        pair = pade_leg(n, return_pair=True)
        q, p = pair["q"], pair["p"]
        for lift in (0, 1, 7):
            seed = first + lift * (1 << nclock)
            # The independent endpoint constructor must agree with literal iteration.
            terminal = seed
            for depth in word:
                if v2_fraction(Fraction(terminal)) != depth:
                    raise AssertionError("TP witness fails its literal prefix")
                terminal = (3 ** depth * (terminal // 2 ** depth) + 1) // 2
            bits = valuation + 6
            delta = (1035 * series_mod(1, 2, bits) + 3680 * seed + 3317) % (1 << bits)
            check(f"TP n={n}, lift={lift}: affine seed precision",
                  delta % (1 << (valuation + 5)) == 0)
            integer_form = -(3680 * seed + 3317) * q - 1035 * p
            check(f"TP n={n}, lift={lift}: exact integer-form valuation",
                  v2_fraction(Fraction(integer_form)) == valuation)
            bound = (40480 * seed + 70642) * 243 ** clearing
            check(f"TP n={n}, lift={lift}: integer-form height",
                  abs(integer_form) < bound)
            check(f"TP n={n}, lift={lift}: prefix inequality", 2 ** valuation < bound)
            wrong = -(3680 * seed + 3319) * q - 1035 * p
            mutant_results.append(v2_fraction(Fraction(wrong)) != valuation)
            rows.append({"n": n, "lift": lift, "blocks": length,
                         "seed_bits": seed.bit_length(), "v2_form": valuation})
            seeds.append(seed)
    # This tests departure from d*, not departure from the full P5 alphabet.
    for seed in seeds:
        _, bound = prefix_threshold(seed)
        word = [2 + e for e in mu(xi_star(bound // 2))]
        terminal = seed
        matched = 0
        for depth in word:
            if v2_fraction(Fraction(terminal)) != depth:
                break
            matched += 1
            terminal = (3 ** depth * (terminal // 2 ** depth) + 1) // 2
        check(f"TP stopping rule for {seed.bit_length()}-bit seed", matched < bound)
    check("TP exact affine-constant mutation rejected", all(mutant_results))
    return rows, all(mutant_results)


def null_vectors(matrix: list[list[int]]) -> list[list[int]]:
    """Exact primitive integer null vectors from row reduction (finite checks)."""
    rows = [[Fraction(x) for x in row] for row in matrix]
    width = len(rows[0])
    rank = 0
    pivots = []
    for column in range(width):
        pivot = next((j for j in range(rank, len(rows)) if rows[j][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        scale = rows[rank][column]
        rows[rank] = [x / scale for x in rows[rank]]
        for j in range(len(rows)):
            if j == rank:
                continue
            scale = rows[j][column]
            rows[j] = [x - scale * y for x, y in zip(rows[j], rows[rank])]
        pivots.append(column)
        rank += 1
        if rank == len(rows):
            break
    out = []
    for free in (j for j in range(width) if j not in pivots):
        vector = [Fraction(0)] * width
        vector[free] = Fraction(1)
        for j, pivot in enumerate(pivots):
            vector[pivot] = -rows[j][free]
        denominator = math.lcm(*(x.denominator for x in vector))
        integer = [int(x * denominator) for x in vector]
        content = math.gcd(*(abs(x) for x in integer))
        out.append([x // content for x in integer])
    return out


def short_form_checks(check) -> list[dict]:
    rng = random.Random(0x5350)
    length = 25
    families = {
        "all_plus": [1] * length,
        "alternating": [(-1) ** j for j in range(length)],
        "pb4": [(-1) ** bit for bit in xi_star(length)],
        "thue_morse": [(-1) ** (j.bit_count() % 2) for j in range(length)],
        "pseudorandom": [rng.choice((-1, 1)) for _ in range(length)],
    }
    report = []
    for name, source in families.items():
        for r in range(1, 9):
            d = 2 * r
            h = 4 * r + 3
            matrix = [[source[j-k] for k in range(d+1)]
                      for j in range(d+1, 3*r+1)]
            basis = null_vectors(matrix)
            if not basis:
                raise AssertionError("short-form kernel unexpectedly empty")
            q = min(basis, key=lambda v: (max(map(abs, v)), sum(map(abs, v))))
            # This witness search is only a finite probe; SP's universal
            # construction is the independent counting proof on the lead.
            if max(map(abs, q)) > h:
                raise AssertionError("row-reduction probe did not find an SP-bounded witness")
            p = [sum(q[k] * source[j-k] for k in range(j+1)) for j in range(d+1)]
            norm = sum(map(abs, q)) + sum(map(abs, p))
            target = (d+1) * (d+2) * h
            check(f"SP {name}, r={r}: nonzero denominator", any(q))
            check(f"SP {name}, r={r}: high coefficient cancellation",
                  all(sum(q[k] * source[j-k] for k in range(d+1)) == 0
                      for j in range(d+1, 3*r+1)))
            check(f"SP {name}, r={r}: coefficient norm", norm <= target)
            check(f"SP {name}, r={r}: pigeonhole counts",
                  (h+1)**(d+1) > (2*(d+1)*h+1)**r)
            barred = []
            for polynomial in (p, q):
                product = [0] * (len(polynomial)+1)
                for j, coefficient in enumerate(polynomial):
                    product[j] -= 128 * coefficient
                    product[j+1] += 243 * coefficient
                barred.append(product)
                check(f"SP {name}, r={r}: annihilator value",
                      sum(c * ALPHA**j for j, c in enumerate(product)) == 0)
                check(f"SP {name}, r={r}: annihilator norm",
                      115 * sum(map(abs, polynomial)) <= sum(map(abs, product))
                      <= 371 * sum(map(abs, polynomial)))
            check(f"SP {name}, r={r}: annihilator preserves order",
                  all(sum(barred[1][k] * source[j-k]
                          for k in range(min(len(barred[1])-1, j)+1))
                      - (barred[0][j] if j < len(barred[0]) else 0) == 0
                      for j in range(3*r+1)))
            if name in ("all_plus", "alternating"):
                value = Fraction(1, 1-ALPHA if name == "all_plus" else 1+ALPHA)
                check(f"SP {name}, r={r}: rational control has zero remainder",
                      sum(q[j]*ALPHA**j for j in range(d+1))*value
                      == sum(p[j]*ALPHA**j for j in range(d+1)))
            report.append({"source": name, "source_prefix": source,
                           "r": r, "P": p, "Q": q,
                           "coefficient_norm": norm, "norm_bound": target})
    return report


def real_small_factor(h: int) -> list[int]:
    """Bounded integer coefficients, evaluation 243**(-h), no zero at alpha."""
    if h < 0:
        raise ValueError("factor degree must be nonnegative")
    coefficients = [0] * (h + 1)
    residual = 1
    for k in range(h, 0, -1):
        coefficient = residual * pow(pow(128, k, 243), -1, 243) % 243
        if coefficient > 121:
            coefficient -= 243
        coefficients[k] = coefficient
        difference = residual - coefficient * 128 ** k
        if difference % 243:
            raise AssertionError("factor coefficient does not clear the residue")
        residual = difference // 243
    coefficients[0] = residual
    return coefficients


def poly_value(coefficients: list[int]) -> Fraction:
    value = Fraction(0)
    for coefficient in reversed(coefficients):
        value = value * ALPHA + coefficient
    return value


def poly_product(left: list[int], right: list[int]) -> list[int]:
    product = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            product[i + j] += a * b
    return product


def real_separation_checks(check, short_rows: list[dict]) -> tuple[dict, bool]:
    factors = []
    mutations = []
    for h in range(1, 65):
        coefficients = real_small_factor(h)
        value = poly_value(coefficients)
        target = Fraction(1, 243 ** h)
        check(f"SR factor h={h}: exact value", value == target)
        check(f"SR factor h={h}: coefficient bound",
              abs(coefficients[0]) < 135
              and all(abs(c) <= 121 for c in coefficients[1:]))
        check(f"SR factor h={h}: odd constant and 2-adic unit",
              coefficients[0] % 2 == 1 and v2_fraction(value) == 0)
        check(f"SR factor h={h}: coefficient norm",
              sum(map(abs, coefficients)) <= 135 * (h + 1))
        corrupted = coefficients.copy()
        corrupted[0] += 1
        mutations.append(poly_value(corrupted) != target)
        factors.append({"h": h, "coefficients": coefficients,
                        "coefficient_norm": sum(map(abs, coefficients))})
    check("SR factor first witness", real_small_factor(1) == [59, -112])
    check("SR factor second witness", real_small_factor(2) == [25, 1, -92])
    check("SR exact factor mutation rejected", all(mutations) and len(mutations) == 64)
    for r in range(1, 65):
        size = (2*r+1) * (2*r+2) * (4*r+3)
        check(f"SR r={r}: normalization margin",
              size < 2 ** (2*r+5)
              and 243 ** (2*r) * size < 2 ** (7*(3*r+1)))
    for z in (1, 4, 8, 37, 1000):
        beta = -Fraction(27, 2) * (z + Fraction(154, 115))
        separation = (1 - ALPHA) * (-beta - 1 / (1 - ALPHA))
        check(f"SR z={z}: real separation constant",
              separation == Fraction(115*z+136, 18))
    for z in (4, 8, 20, 37):
        beta = Fraction(27, 2) * (z - Fraction(154, 115))
        separation = (1 - ALPHA) * (beta - 1 / (1 - ALPHA))
        check(f"SR twin z={z}: real separation constant",
              separation == Fraction(115*z-172, 18))
    for minus_seed, value in ((Fraction(287, 115), Fraction(243, 115)),
                              (Fraction(251, 115), Fraction(-243, 115))):
        check("SR twin rational control in the actual shortcut coordinate",
              Fraction(27, 2) * (minus_seed - 1 - Fraction(154, 115)) == value)
    conditioned = []
    for row in short_rows:
        q, r = row["Q"], row["r"]
        order = 3*r+1
        value = poly_value(q)
        norm = sum(map(abs, q))
        check(f"SR {row['source']}, r={r}: finite separation certificate",
              251 * abs(value) > 18 * norm * ALPHA ** order)
        factor = real_small_factor(r // 2)
        product = poly_product(q, factor)
        numerator_product = poly_product(row["P"], factor)
        product_value = poly_value(product)
        source = row["source_prefix"]
        check(f"SR {row['source']}, r={r}: transformed formal order",
              all(sum(product[k] * source[j-k]
                      for k in range(min(j, len(product)-1)+1))
                  - (numerator_product[j] if j < len(numerator_product) else 0) == 0
                  for j in range(order)))
        check(f"SR {row['source']}, r={r}: transformed coefficient norm",
              sum(map(abs, product)) + sum(map(abs, numerator_product))
              <= 135 * (r // 2 + 1) * row["norm_bound"])
        check(f"SR {row['source']}, r={r}: small real factor multiplication",
              product_value == value / 243 ** (r // 2) and product_value != 0)
        ratio = abs(product_value) / (sum(map(abs, product)) * ALPHA ** order)
        check(f"SR {row['source']}, r={r}: transformed ratio bound",
              ratio < Fraction(32 * row["norm_bound"], 2 ** r))
        conditioned.append({"source": row["source"], "r": r,
                            "finite_separation_certificate": True})
    profiles = []
    for r in (64, 128, 256):
        h, order = r // 2, 3*r+1
        size = (2*r+1) * (2*r+2) * (4*r+3)
        height_bound = 135 * (h+1) * size
        check(f"SR profile r={r}: transformed height margin",
              2 ** (7*order) > 243 ** (2*r+h) * height_bound)
        ratio_bound = Fraction(size, 243 ** h) / ALPHA ** order
        check(f"SR profile r={r}: real certificate can fail",
              ratio_bound < Fraction(18, 251))
        profiles.append({"r": r, "degree_bound": 2*r+h,
                         "order_lower_bound": order,
                         "coefficient_norm_bound": height_bound})
    return {"factors": factors, "conditioned_witnesses": conditioned,
            "profiles": profiles}, all(mutations)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", nargs="?", type=Path,
                        default=None)
    args = parser.parse_args()
    if args.output is None:
        args.output = Path(tempfile.mkdtemp(prefix="pb4_tschakaloff_")) / "report.json"
    mod = 1 << K_BITS
    failures: list[str] = []

    def check(name: str, ok: bool) -> None:
        if not ok:
            failures.append(name)

    # Leg A: THEOREM U on the PB4 germ, and the two rational controls.
    xi = xi_star(SOURCE_LETTERS)
    zeros = [i for i, x in enumerate(xi) if x == 0]
    check("zero positions of xi* are (k^2+3k-2)/2",
          zeros[:40] == [(k * k + 3 * k - 2) // 2 for k in range(1, 41)])
    eps = mu(xi)
    last_deposit = sum(2 + e for e in eps) + len(eps) - 1
    if last_deposit < K_BITS:
        raise AssertionError("source word too short for the precision")
    nu_ledger = ledger_seed(eps, mod)
    theta = theta_mod(mod)
    nu_formula = (frac_mod(Fraction(-251, 115), mod)
                  - frac_mod(Fraction(4, 27), mod) * theta) % mod
    check("ledger(d*) == -251/115 - (4/27) theta mod 2^K",
          nu_ledger == nu_formula)
    check("control mu(0^inf) == -287/115",
          ledger_seed(mu([0] * SOURCE_LETTERS), mod)
          == frac_mod(Fraction(-287, 115), mod))
    check("control mu(1^inf) == -251/115",
          ledger_seed(mu([1] * SOURCE_LETTERS), mod)
          == frac_mod(Fraction(-251, 115), mod))
    check("nu(d*) is odd", nu_ledger % 2 == 1)
    check("deposit-free seed is -1",
          ledger_seed(eps, mod, sign=0) == (-1) % mod)

    # Leg B: alpha * theta = T(alpha^2) - 1.
    t_value = tschakaloff_at_alpha_sq_mod(mod)
    check("alpha theta == T(alpha^2) - 1 mod 2^K",
          (A_NUM * theta) % mod == (B_DEN * (t_value - 1)) % mod)

    # Leg C: the Pade pair, degree by degree.
    pade_rows = [pade_leg(n) for n in range(1, PADE_DEGREES + 1)]
    for row in pade_rows:
        for key, ok in row.items():
            if key in ("n", "m", "a", "v2_remainder", "cleared_bits"):
                continue
            check(f"pade n={row['n']} {key}", bool(ok))

    general_rows = [pade_leg(n, m=m, a=a)
                    for m in (1, 2, 3) for a in (0, 1, 2, 5)
                    for n in (1, 2, 3, 4, 6)]
    for row in general_rows:
        for key, ok in row.items():
            if key in ("n", "m", "a", "v2_remainder", "cleared_bits"):
                continue
            check(f"general Pade {(row['m'], row['a'], row['n'])}: {key}", bool(ok))
    prefix_rows, affine_mutation = prefix_checks(check)
    short_rows = short_form_checks(check)
    real_rows, real_mutation = real_separation_checks(check, short_rows)

    # Leg D: certificates.
    check("3^10 < 2^21", 3 ** 10 < 2 ** 21)
    check("3^4 < 2^9", 3 ** 4 < 2 ** 9)
    check("101^2 > 5 * 45^2", 101 ** 2 > 5 * 45 ** 2)
    a = ALPHA
    lower = (1 - a) * (1 - a ** 2) * (1 - a ** 3 / (1 - a))
    check("(alpha;alpha)_inf > 1/5 via the Weierstrass bound",
          lower > Fraction(1, 5))

    # Leg E: mutations that must fail.
    mutated_margin_fails = all(
        not (2 ** (7 * (3 * n * n + 9 * n + 4))
             > 2187 ** (2 * (n * n + 2 * n)) * 2 ** (21 * n + 28))
        for n in range(1, PADE_DEGREES + 1)
    )
    mutated_order_fails = all(
        not pade_leg(n, drop_power=True)["order_ok"] for n in range(1, 7)
    )
    mutated_sign_fails = ledger_seed(eps, mod, sign=-1) != nu_formula
    mutations_detected = sum(
        [mutated_margin_fails, mutated_order_fails, mutated_sign_fails,
         affine_mutation, real_mutation])
    check("mutation: base 2187 breaks the margin certificate",
          mutated_margin_fails)
    check("mutation: dropping alpha^{kn} breaks the order property",
          mutated_order_fails)
    check("mutation: flipped deposit sign breaks the ledger identity",
          mutated_sign_fails)

    report = {
        "verdict": "PASS" if not failures else "FAIL",
        "failures": failures,
        "scope": {
            "precision_bits": K_BITS,
            "source_letters": SOURCE_LETTERS,
            "pade_degrees": [1, PADE_DEGREES],
            "arithmetic": "exact integers and fractions",
        },
        "pade_rows": pade_rows,
        "general_pade_rows": general_rows,
        "prefix_rows": prefix_rows,
        "short_form_rows": short_rows,
        "real_separation_rows": real_rows,
        "mutations_detected": f"{mutations_detected}/5",
        "claim_not_checked": (
            "Finite checks of the identities and of the Pade valuations; "
            "the irrationality of T(alpha^2) is the lead's Lemma, not a "
            "computation. No P5 or L528 conclusion."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    if failures:
        print("FAIL pb4:", failures)
        print(args.output)
        return 1
    print(
        f"PASS pb4: ledger identity mod 2^{K_BITS}, Pade degrees "
        f"1..{PADE_DEGREES}, 60 parameter cells, 24 prefix forms, "
        "40 short-form witnesses, 64 real-place factors, "
        f"mutations detected {mutations_detected}/5"
    )
    print(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
