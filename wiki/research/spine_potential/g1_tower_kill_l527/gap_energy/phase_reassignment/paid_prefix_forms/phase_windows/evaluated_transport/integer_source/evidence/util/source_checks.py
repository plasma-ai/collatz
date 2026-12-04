"""Exact first tests for the source-class and initial-phase statements; no cofinal H1 claim.

Run under a suitable memory ceiling. The expensive integer expansion is
bounded by g <= 7; the unbounded phase construction is checked modularly.
"""

import importlib.util
import json
from fractions import Fraction
from pathlib import Path


def need(test, message):
    if not test:
        raise AssertionError(message)


def v2(n):
    need(n != 0, "zero has no finite valuation")
    n = abs(n)
    return (n & -n).bit_length() - 1


def exponent(g, h):
    """3**d == 1 - 2**g + 2**(g+h) mod 2**(g+h+1).

    Lift 9**a in the group 1+8Z_2. Exactly one new exponent bit
    changes the next target bit. This is not a brute-force log search.
    """
    need(g >= 3 and h >= 1, "domain")
    m = g + h + 1
    target = 1 - (1 << g) + (1 << (g + h))
    a = 0
    for j in range(3, m):
        mod = 1 << (j + 1)
        if pow(9, a, mod) != target % mod:
            a += 1 << (j - 3)
        need(pow(9, a, mod) == target % mod, "log lift")
    d = 2 * a
    need(v2(d) == g - 2, "LTE exponent valuation")
    need(pow(3, d, 1 << m) == target % (1 << m), "power congruence")
    return d


def finite_orbit_pd(g):
    d = exponent(g, g)
    n = (1 << d) - 1
    y = pow(3, d) - 1
    need(v2(y) == g, "first even gap")
    y_next = (y >> g) + 1
    need(v2(y_next) == g, "next raw depth")
    x = n
    time = 0
    anchors = []
    limit = 500000
    while x != 1:
        need(x & 1, "anchor")
        depth = v2(x + 1)
        bank = (x + 1) >> depth
        anchors.append((time, depth, bank))
        xe = pow(3, depth) * bank - 1
        gap = v2(xe)
        time += depth + gap
        x = xe >> gap
        need(time <= limit, "finite control step limit")
    anchors.append((time, 1, 1))
    future_score = 3 - 2 * time
    pd = []
    for at, dep, bank in reversed(anchors):
        score = 3 * dep - 2 * at
        if score >= future_score:
            pd.append((at, dep, bank))
        future_score = max(future_score, score)
    pd.reverse()
    need(pd[0] == (0, d, 1), "initial pd")
    at, dn, un = pd[1]
    G = at - d
    k = G + dn
    need(dn >= g and k >= 2 * g, "large complete pd row")
    # Complete source row, retaining every letter between its endpoints.
    x = n
    O = 0
    C = 0
    for t in range(at):
        if x & 1:
            x = (3 * x + 1) // 2
            C *= 3
            O += 1
        else:
            x //= 2
            C += 1 << t
    need(C % (1 << d) == 0, "source normalization")
    A = C >> d
    need(pow(3, O) + A == (1 << k) * un, "complete row")
    need(A > 0 and A & 1, "complete positive odd toll")
    need(A**5 < pow(3, 3 * k), "positive luck control")
    return {
        "g": g, "d0": d, "u0": 1, "next_raw_depth": g,
        "next_pd_time": at, "next_pd_depth": dn,
        "G": G, "k": k, "P": O, "toll_bits": A.bit_length(),
        "terminal_bank_bits": un.bit_length(), "termination_time": time,
    }


def scope_controls():
    spec = importlib.util.spec_from_file_location(
        "native_checks", Path(__file__).with_name("native_rows.py")
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    # Positive endpoint parity: the relaxed canonical bank is even.
    endpoint_examples = []
    for x in range(3, 100, 2):
        rows = mod.rows_from_orbit(3, 1, x, 2)
        K, P, C = mod.prefix_data(3, rows)
        for n in (1, 2):
            M = 1 << K[n]
            rho = mod.canon(3, K, P, C, n)
            rn = mod.bank(3, K, P, C, n, rho)
            if rn & 1:
                continue
            exact = rho + M
            exact_bank = mod.bank(3, K, P, C, n, exact)
            need(exact_bank & 1, "parity-refined minimum")
            endpoint_examples.append({"seed": x, "N": n, "rho": rho,
                                      "K": K[n], "endpoint_bank": rn,
                                      "exact_rho": exact})
    need(bool(endpoint_examples), "positive parity distinction")
    # Natural negative-toll row has a zero bank at the relaxed minimum.
    D, A, k = 1, -3, 3
    rho = (-A * pow(3, -1, 1 << k)) % (1 << k)
    need(rho == 1 and (3 * rho - 3) // 8 == 0, "zero-bank control")
    need((3 * (rho + 8) - 3) // 8 == 3, "physical parity control")
    # Five chart: the binary minimum need not be an integer x source.
    five_examples = []
    for x in range(1, 80, 2):
        rows = mod.rows_from_orbit(5, 1, x, 2)
        if not rows:
            continue
        d0 = v2(3 * x + 1)
        K, P, C = mod.prefix_data(5, rows[:1])
        M = 1 << K[1]
        rho = mod.canon(5, K, P, C, 1)
        root = next(rho + t * M for t in range(3)
                    if ((1 << d0) * (rho + t * M) - 1) % 3 == 0)
        if root != rho:
            five_examples.append({"seed": x, "d0": d0, "K": K[1],
                                  "rho": rho, "chart_rho": root})
    need(bool(five_examples), "five chart discriminates")
    # Sign-based upper bounds are not necessarily |L|-monotone.
    # F(u)=M-u on u=1+M*t is nonzero on the class and |F| dips.
    M = 8
    vals = [M - (1 + M * t) for t in range(3)]
    need(vals == [7, -1, -9], "non-monotone absolute value")
    # Finite realizability does not block a uniform escape proof on a grammar.
    escape = []
    for n in range(1, 8):
        M = 1 << (4 * n)
        rho = (-pow(11, -1, M)) % M
        need((11 * rho + 1) % M == 0 and 11 * rho + 1 >= M,
             "constant-depth escape")
        escape.append({"N": n, "rho": rho, "clock": 4 * n})
    exclusions = []
    for n in (1, 2, 4, 8):
        M = 1 << (2 * n)
        # Constant-depth-one prefix: canonical rho=1; H1 excludes source 1.
        carry = M - 3**n
        rho = (-carry * pow(3**n, -1, M)) % M
        need(rho == 1, "cycle prefix residue")
        for t in (1, 2, 3):
            u = 1 + M * t
            v = u
            for _ in range(n):
                need((3 * v + 1) % 4 == 0, "cycle prefix class")
                v = (3 * v + 1) // 4
            need(u - 1 != 0 and (u - 1) % M == 0, "eligible restricted form")
        exclusions.append({"N": n, "rho": 1, "least_source_except_1": 1 + M,
                           "source_form": "u-1", "v2_lower_bound": 2 * n})
    # An integer-valued rational function with its denominator fully paid.
    # Algebraic bank conversion produces dyadic denominators already present.
    F = Fraction(27 * 7 + 3, 64)
    need(F == 3, "bank rational conversion")
    bank_examples = []
    for m in range(2, 7):
        d = 1 + (1 << m)
        x = (1 << d) - 1
        rows = mod.rows_from_orbit(3, 1, x, 20)
        K, P, C = mod.prefix_data(3, rows)
        N = next(i for i in range(1, len(K)) if K[i] >= m + 2)
        rho = mod.canon(3, K, P, C, N)
        need(rho == 1 and rows[0] == (d, 1, 2), "bank-norm fixture")
        r1 = mod.bank(3, K, P, C, 1, rho)
        need(v2(r1 - 1) == m, "bank form valuation")
        need(r1 > 1, "bank form has no positive-class zero")
        # Primitive original-source numerator is 3**(d-1)*u-1;
        # its valuation is m+2, with the dyadic denominator fully paid.
        need(v2(pow(3, d - 1) - 1) == m + 2, "source numerator valuation")
        bank_examples.append({"m": m, "d0": d, "rho": rho,
                              "K": K[N], "bank_coefficient_height": 1,
                              "bank_form_v2": m,
                              "primitive_source_height_bits": pow(3, d - 1).bit_length(),
                              "primitive_source_v2": m + 2})
    return {"endpoint": endpoint_examples[:4], "negative_zero_bank":
            {"rho": 1, "bank": 0, "exact_rho": 9, "exact_bank": 3},
            "five_chart": five_examples[:4], "absolute_value": vals,
            "finite_grammar_escape": escape, "bank_norm": bank_examples,
            "restricted_eligibility": exclusions}


def critical_real_source():
    """A formal H1 word with bounded Gamma and divergent real source sum.

    Choose d_i=16+floor(log2(i+1)), P_N=sum d_i,
    K_N=floor(log2(3**P_N)), and g_i=K_(i+1)-K_i-d_(i+1).
    The proof of divergence is harmonic comparison, not these finite values.
    """
    P = 0
    K = 0
    qP = 1
    S = Fraction(0)
    report = []
    for i in range(512):
        d = 16 + ((i + 1).bit_length() - 1)
        dn = 16 + ((i + 2).bit_length() - 1)
        qPn = qP * pow(3, d)
        Kn = qPn.bit_length() - 1
        k = Kn - K
        g = k - dn
        need(g >= 1, "positive gap")
        need(3 * dn <= 5 * d + 2 * g, "anchor pd scores")
        need(3 * dn - 2 * g >= d, "cofinal clearance lower bound")
        A = (1 << g) - 1
        inc = Fraction((1 << K) * A, qPn)
        need(Fraction(1, 1 << (dn + 2)) <= inc < Fraction(1, 1 << dn),
             "harmonic comparison for full source increment")
        S += inc
        qP = qPn
        P += d
        K = Kn
        if i + 1 in [8, 32, 128, 512]:
            rho = (-(S * qP).numerator * pow(qP, -1, 1 << K)) % (1 << K)
            need((S * qP).denominator == 1, "original integer carry")
            report.append({"N": i + 1, "P": P, "K": K,
                           "S_numerator_bits": S.numerator.bit_length(),
                           "S_denominator_bits": S.denominator.bit_length(),
                           "rho_bits": rho.bit_length()})
    return report


def exact_repetition_first_test():
    """A non-affine formal H1 word defeats exact repeated-row coverage.

    d_i = 16+i+floor(sqrt(i)), with one even step per anchor hop.
    Differences are 1 or 2, so anchor scores strictly decrease;
    Q_i=3*d_(i+1)-2, and all pd depths tend to infinity.
    No two anchor rows can be equal, because the first coordinate d_i
    is strictly increasing. This says nothing about all twisted words.
    """
    from math import isqrt
    ds = [16 + i + isqrt(i) for i in range(257)]
    for d, dn in zip(ds, ds[1:]):
        need(d < dn <= d + 2, "depth increment")
        need(3 * dn <= 5 * d + 2, "pd anchor score")
        need(3 * dn - 2 > 0, "clearance")
    rows = [(d, 1, dn + 1) for d, dn in zip(ds, ds[1:])]
    need(len(set(rows)) == len(rows), "no repeated row")
    P = 0
    K = 0
    C = 0
    residues = []
    for n, (D, A, k) in enumerate(rows[:12], 1):
        C = pow(3, D) * C + (1 << K) * A
        P += D
        K += k
        rho = (-C * pow(pow(3, P), -1, 1 << K)) % (1 << K)
        need(rho & 1, "positive finite source")
        residues.append({"N": n, "K": K, "rho_bits": rho.bit_length()})
    return {"tested_rows": len(rows), "distinct_rows": len(set(rows)),
            "finite_prefixes": residues}


def main():
    from functools import reduce
    from math import gcd, prod

    def outside(n):
        n = abs(n)
        while n % 2 == 0:
            n //= 2
        while n % 3 == 0:
            n //= 3
        return n

    columns = [3**4 * 5455, 9, 8 * 63, -(2**14 * 27)]
    content = reduce(gcd, columns)
    primitive = [x // content for x in columns]
    norm = Fraction(max(map(abs, primitive)), prod(outside(x) for x in primitive))
    need(sum(columns) == 0 and content == 9, "complete 21819 relation")
    need(norm * 5455 * 63 / (2**14) == 27, "endpoint and gcd refund")
    need(outside(9 + 8 * 63) == 19 < 8 * outside(63) == 56, "grouping loss")
    banks = [(Fraction(1, 8), Fraction(1, 8)),
             (Fraction(27, 32), Fraction(35, 32)),
             (Fraction(81, 256), Fraction(201, 256)),
             (Fraction(243, 4096), Fraction(2395, 4096))]
    weights, scales = [629, -963, 295, 195], [9, 1, 1, 1]
    U = sum(w * s * a for w, s, (a, b) in zip(weights, scales, banks))
    V = sum(w * s * b for w, s, (a, b) in zip(weights, scales, banks))
    need((U, V) == (Fraction(9, 4096), Fraction(-63, 4096)) and U * 7 + V == 0,
         "complete affine zero at seven")
    modular = []
    for g in [3, 4, 5, 6, 7, 8, 12, 24, 48, 96]:
        d = exponent(g, g)
        modular.append({"g": g, "d0": d, "d0_bits": d.bit_length(),
                        "certified_k_lower_bound": 2 * g})
    out = {"hidden_initial_phase": modular,
           "preserved_controls": {"original_norm": str(norm),
                                  "omitted_norm_ratio": 27, "grouping": [19, 56],
                                  "delta": [str(U), str(V)], "delta_at_seven": 0},
           "complete_pd_orbits": [finite_orbit_pd(g) for g in range(3, 8)],
           "scope_controls": scope_controls(),
           "critical_real_source": critical_real_source(),
           "repetition_test": exact_repetition_first_test()}
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
