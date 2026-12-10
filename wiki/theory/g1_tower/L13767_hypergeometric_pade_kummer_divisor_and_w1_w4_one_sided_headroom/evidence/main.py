#!/usr/bin/env python3
"""Zero-assert exact int, Fraction, and 256-bit flint.arb verification suite for L13767."""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction as F
from pathlib import Path

from flint import arb, ctx

_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))

from pade_cert import (  # noqa: E402
    TH,
    ball,
    cell,
    count_triple_a_rows_needing_e20,
    data_rows,
    extra_row,
    verify_prime_free_growth,
    verify_strong_certificate,
)

from tools import Checker, evidence_parser  # noqa: E402

ctx.prec = 256


def pade_P_poly(n_val: int, p: int, q: int) -> list[int]:
    """Return integer coefficients of the hypergeometric Pade numerator P_(N,p,q)(z)."""
    return [
        ((-1) ** j) * math.comb(p + q - j, q) * math.comb(n_val + q, j)
        for j in range(p + 1)
    ]


def pade_Q_poly(n_val: int, p: int, q: int) -> list[int]:
    """Return integer coefficients of the hypergeometric Pade denominator Q_(N,p,q)(z)."""
    return [
        math.comb(p + q - j, p) * math.comb(n_val - p - 1 + j, j) for j in range(q + 1)
    ]


def eval_poly(coeffs: list[int], z: int) -> int:
    """Evaluate a polynomial given in ascending-degree coefficient order at integer z."""
    acc = 0
    for c in reversed(coeffs):
        acc = acc * z + c
    return acc


def mul_poly(a: list[int], b: list[int]) -> list[int]:
    """Multiply two integer polynomials in ascending-degree order."""
    out = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            out[i + j] += ai * bj
    return out


def sub_poly(a: list[int], b: list[int]) -> list[int]:
    """Subtract integer polynomial b from a in ascending-degree order."""
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0) for i in range(n)]


def num_size(n_val: int, p: int, q: int, r: int) -> int:
    """Compute the l1-weighted numerator coefficient sum at radius r."""
    return sum(
        math.comb(p + q - j, q) * math.comb(n_val + q, j) * (r**j) for j in range(p + 1)
    )


def shifted_num_size(n_val: int, p: int, q: int, r: int) -> int:
    """Compute the shifted numerator P(1 - w) coefficient sum at radius r."""
    return sum(
        math.comb(n_val + q, j) * math.comb(n_val - 1 - j, p - j) * (r**j)
        for j in range(p + 1)
    )


def den_size(n_val: int, p: int, q: int, r: int) -> int:
    """Compute the l1-weighted denominator coefficient sum at radius r."""
    return sum(
        math.comb(p + q - j, p) * math.comb(n_val - p - 1 + j, j) * (r**j)
        for j in range(q + 1)
    )


def sieve_primes(limit: int) -> list[int]:
    """Return all primes up to limit via a bytearray sieve."""
    sieve = bytearray(b'\x01') * (limit + 1)
    sieve[0:2] = b'\x00\x00'
    for p in range(2, math.isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p : limit + 1 : p] = b'\x00' * (((limit - p * p) // p) + 1)
    return [i for i, v in enumerate(sieve) if v]


def check_clause_a_algebra_and_prime_free(chk: Checker, quick: bool) -> None:
    """Verify Clause (a): exact Beta remainder, shifted numerator, Wronskian, prime-free growth/rows, counterfamilies."""
    max_n = 9 if quick else 13
    triples_ok = True
    triples_count = 0
    wronskian_count = 0

    for n_val in range(2, max_n):
        omz = [((-1) ** k) * math.comb(n_val, k) for k in range(n_val + 1)]
        for p in range(n_val):
            for q in range(9):
                p_poly = pade_P_poly(n_val, p, q)
                q_poly = pade_Q_poly(n_val, p, q)
                e_poly = sub_poly(mul_poly(omz, q_poly), p_poly)
                if any(
                    (e_poly[k] if k < len(e_poly) else 0) != 0 for k in range(p + q + 1)
                ):
                    triples_ok = False
                pref = F(
                    ((-1) ** (p + 1)) * math.factorial(n_val + q),
                    math.factorial(p)
                    * math.factorial(q)
                    * math.factorial(n_val - p - 1),
                )
                for m in range(n_val - p):
                    k = p + q + 1 + m
                    beta_int = F(
                        math.factorial(q + m) * math.factorial(p),
                        math.factorial(p + q + m + 1),
                    )
                    rhs = pref * ((-1) ** m) * math.comb(n_val - p - 1, m) * beta_int
                    closed = (
                        ((-1) ** (p + 1 + m))
                        * math.comb(n_val + q, k)
                        * math.comb(q + m, q)
                    )
                    if (
                        rhs.denominator != 1
                        or rhs.numerator != closed
                        or e_poly[k] != closed
                    ):
                        triples_ok = False
                for w in (-8, 1, 9):
                    lhs = eval_poly(p_poly, 1 - w)
                    rhs = sum(
                        ((-1) ** (p - k))
                        * math.comb(n_val + q, k)
                        * math.comb(n_val - 1 - k, p - k)
                        * (w**k)
                        for k in range(p + 1)
                    )
                    if lhs != rhs:
                        triples_ok = False
                if not (
                    eval_poly(p_poly, -8) == num_size(n_val, p, q, 8) > 0
                    and eval_poly(p_poly, 9)
                    == ((-1) ** p) * shifted_num_size(n_val, p, q, 8)
                    and eval_poly(q_poly, 9) == den_size(n_val, p, q, 9) > 0
                    and abs(eval_poly(q_poly, -8)) <= den_size(n_val, p, q, 8)
                    and ((9**n_val) * eval_poly(q_poly, -8) - eval_poly(p_poly, -8))
                    % (2 ** (3 * (p + q + 1)))
                    == 0
                    and (((-8) ** n_val) * eval_poly(q_poly, 9) - eval_poly(p_poly, 9))
                    % (3 ** (2 * (p + q + 1)))
                    == 0
                ):
                    triples_ok = False
                if p + 1 < n_val:
                    p1_poly = pade_P_poly(n_val, p + 1, q)
                    q1_poly = pade_Q_poly(n_val, p + 1, q)
                    w_poly = sub_poly(
                        mul_poly(p_poly, q1_poly), mul_poly(p1_poly, q_poly)
                    )
                    exp_w = (
                        ((-1) ** p)
                        * math.comb(n_val + q, p + q + 1)
                        * math.comb(p + q + 1, q)
                    )
                    if (
                        any(
                            val != (exp_w if idx == p + q + 1 else 0)
                            for idx, val in enumerate(w_poly)
                        )
                        or exp_w == 0
                    ):
                        triples_ok = False
                    if not (
                        num_size(n_val, p + 1, q, 8)
                        <= 9 * (n_val + q) * num_size(n_val, p, q, 8)
                        and shifted_num_size(n_val, p + 1, q, 8)
                        <= 9 * (n_val + q) * shifted_num_size(n_val, p, q, 8)
                        and den_size(n_val, p + 1, q, 8)
                        <= (n_val + q) * den_size(n_val, p, q, 8)
                        and den_size(n_val, p + 1, q, 9)
                        <= (n_val + q) * den_size(n_val, p, q, 9)
                    ):
                        triples_ok = False
                    wronskian_count += 1
                triples_count += 1

    # Negative/cancellation/sign controls.
    ctrl_ok = (
        eval_poly(pade_Q_poly(17, 15, 1), -8) == 0
        and eval_poly(pade_Q_poly(17, 16, 1), -8) == 9
        and 7 * eval_poly(pade_P_poly(3, 1, 1), -8)
        + 17 * eval_poly(pade_Q_poly(3, 1, 1), -8)
        == 0
        and 7 * eval_poly(pade_P_poly(3, 2, 1), -8)
        + 17 * eval_poly(pade_Q_poly(3, 2, 1), -8)
        == 3072
        and (-1) * 10 * eval_poly(pade_P_poly(3, 1, 1), 9)
        - 17 * eval_poly(pade_Q_poly(3, 1, 1), 9)
        == 0
        and (-1) * 10 * eval_poly(pade_P_poly(3, 2, 1), 9)
        - 17 * eval_poly(pade_Q_poly(3, 2, 1), 9)
        == -4374
        and (
            eval_poly(pade_P_poly(3, 1, 1), -8)
            - 295 * eval_poly(pade_Q_poly(3, 1, 1), -8)
        )
        % (2**9)
        != 0
        and (
            2 * eval_poly(pade_P_poly(3, 1, 1), 9)
            - 295 * eval_poly(pade_Q_poly(3, 1, 1), 9)
        )
        % (3**6)
        != 0
    )
    chk.check(
        f'Clause (a) exact Beta remainder, shifted numerator, p-adic contact ({triples_count} triples), Wronskian/switch ({wronskian_count}), and 4 controls',
        triples_ok and ctrl_ok,
    )

    # Complete zero-import prime-free growth mu = 1.55478 (H >= 20,000).
    pf_stats = verify_prime_free_growth()
    c_pf = arb(1) / (arb(77739) / arb(50000)).log()
    chk.check(
        f'Clause (a) prime-free mu=1.55478 growth ({pf_stats["rows"]} rows, {pf_stats["roots"]} roots, {pf_stats["witnesses"]} witnesses, {pf_stats["edges"]} edges; 1/ln(mu) > 2.26585)',
        bool(c_pf > arb(226585) / arb(100000))
        and bool(c_pf < arb(226586) / arb(100000)),
    )

    # Prime-free single-hop floor (13/25, 21/50), L >= 6000 + vanishing-cofactor limits + counterfamilies.
    d_pf, p_pf, q_pf, n_cells_pf, sav_pf = extra_row(3, '13/25', '21/50', 2000, False)
    pf_row_ok = (
        n_cells_pf == 0
        and sav_pf == 0
        and bool(d_pf < arb(3))
        and bool(
            (d_pf - p_pf) * F(2000, 6002).numerator / F(2000, 6002).denominator
            > ball(F('0.003136'))
        )
        and bool(
            (d_pf - q_pf) * F(2000, 6002).numerator / F(2000, 6002).denominator
            > ball(F('0.23304'))
        )
        and bool((d_pf - p_pf) / 3 < ball(F('0.003138')))  # unsafe rounding control
    )
    k_pf = ball(1 - F('0.23304')) * TH
    w_pf = (TH - k_pf) / (k_pf + 2 - TH)
    pf_van_ok = (
        bool(k_pf < ball(F('1.216')))
        and bool(w_pf > 0)
        and bool(k_pf * (1 + w_pf) < ball(F('1.49096')))
    )

    # Both zero-height counterfamilies (source m=1 with 9^j == -7 + 2^n mod 2^(n+1), target m'=1 with d'=2*3^t-1).
    cf_ok = True
    for t in range(1, 9):
        d = t + 1
        n = 2 * (3**t)
        m = ((1 << n) - 1) // (3**d)
        if not (m % 2 == 1 and (3**d) * m + 1 == (1 << n)):
            cf_ok = False
    j = 0
    for n in range(4, 65):
        if pow(9, j, 1 << n) != (-7) % (1 << n):
            j += 1 << (n - 4)
        trial = j
        if pow(9, trial, 1 << (n + 1)) != ((1 << n) - 7) % (1 << (n + 1)):
            trial += 1 << (n - 3)
        if pow(9, trial, 1 << (n + 1)) != ((1 << n) - 7) % (1 << (n + 1)):
            cf_ok = False
    chk.check(
        'Clause (a) prime-free single-hop floor (0.23304 / 0.003136 at L>=6000; 0.003138 control), vanishing-cofactor limits (1.49096 / 1.216), and both counterfamilies',
        pf_row_ok and pf_van_ok and cf_ok,
    )


def check_clause_b_kummer_and_triple_b(chk: Checker, quick: bool) -> None:
    """Verify Clause (b): defect-2 Kummer divisibility, Chebyshev endpoints, 77-cell divisor, Triple B rows & ablation."""
    primes = sieve_primes(1160000)
    prime_set = set(primes)

    # 1. Concrete defect-2 divisibility at BOTH p and p+1 + 3 negative controls.
    kum_ok = True
    for n_val, a_f, b_f in [
        (60, F(13, 25), F(13, 25)),
        (120, F(13, 25), F(13, 25)),
        (200, F(3, 5), F(9, 25)),
    ]:
        p, q = int(a_f * n_val), int(b_f * n_val)
        c0, c1 = n_val - p - 1, n_val - (p + 1) - 1
        d_n = 1
        for ell in primes:
            if ell > n_val + q:
                break
            if ell < 5:
                continue
            cond0 = (p // ell) + (q // ell) + (c0 // ell) + 2 <= (n_val + q) // ell
            cond1 = ((p + 1) // ell) + (q // ell) + (c1 // ell) + 2 <= (
                n_val + q
            ) // ell
            if cond0 and cond1:
                d_n *= ell
        if math.gcd(d_n, 6) != 1 or d_n <= 1:
            kum_ok = False
        for poly in (
            pade_P_poly(n_val, p, q),
            pade_Q_poly(n_val, p, q),
            pade_P_poly(n_val, p + 1, q),
            pade_Q_poly(n_val, p + 1, q),
        ):
            if any(coeff % d_n != 0 for coeff in poly):
                kum_ok = False
    # 3 negative controls: composite ell=4, defect-1 ell=2, spurious endpoint prime 7 at N=60.
    p60 = pade_P_poly(60, 31, 31)
    q60 = pade_Q_poly(60, 31, 31)
    ep_gcd = math.gcd(abs(p60[0]), abs(p60[-1]), abs(q60[0]), abs(q60[-1]))
    all_gcd = 0
    for coeff in p60 + q60:
        all_gcd = math.gcd(all_gcd, abs(coeff))
    neg_ok = (
        (
            2 // 4 + 2 // 4 + 3 // 4 + 2 <= 8 // 4
            and (math.comb(4, 2) * math.comb(8, 0)) % 4 != 0
        )
        and (
            0 // 2 + 1 // 2 + 1 // 2 + 1 <= 3 // 2
            and (math.comb(1, 1) * math.comb(3, 0)) % 2 != 0
        )
        and (ep_gcd % 7 == 0 and all_gcd % 7 != 0)
    )
    chk.check(
        'Clause (b) defect-2 Kummer divisibility at both p and p+1 (N=60,120,200) and 3 negative controls',
        kum_ok and neg_ok,
    )

    # 2. Exact Chebyshev theta boundary transitions at 487,381 (RS 75) and 1,155,901 (Sch 76).
    if not quick:

        def theta_exact(limit_x: int) -> arb:
            acc = arb(0)
            for ell in primes:
                if ell > limit_x:
                    break
                acc += arb(ell).log()
            return acc

        t480, t481 = theta_exact(487380), theta_exact(487381)
        t1150, t1151 = theta_exact(1155900), theta_exact(1155901)
        ep_ok = (
            487381 in prime_set
            and 1155901 in prime_set
            and bool(t480 < ball(F(499, 500)) * 487380)
            and bool(t481 > ball(F(499, 500)) * 487381)
            and bool(t1150 < ball(F(998697, 1000000)) * 1155900)
            and bool(t1151 > ball(F(998697, 1000000)) * 1155901)
        )
        chk.check(
            'Clause (b) exact prime-sieve Chebyshev theta transitions at 487,381 (RS 75) and 1,155,901 (Sch 76)',
            ep_ok,
        )

    # 3. Exact 77-cell analytic divisor at (13/25, 13/25), N_0 = 62,500,000.
    n0 = 62500000
    a13, b13 = F(13, 25), F(13, 25)
    u_fine = F(10001, 10000)
    lo_rs, hi_sch = F(499, 500), F(998697, 1000000)
    cells_77 = []
    sigma_new = F(0)
    for a_i in range(65, -1, -1):
        cs = [12 * (a_i + 1) // 13, 12 * a_i // 13]
        if cs[0] == cs[1]:
            cs = [cs[0]]
        for c_i in cs:
            lo, hi = cell(a13, b13, n0, (a_i, a_i, c_i))
            if lo < hi and hi * n0 >= 487381:
                beta_c = hi_sch if hi * n0 >= 1155901 else lo_rs
                sav = beta_c * hi - u_fine * lo
                if sav > 0:
                    cells_77.append((lo, hi))
                    sigma_new += sav
    disjoint_77 = (
        len(cells_77) == 77
        and all(cells_77[i][1] <= cells_77[i + 1][0] for i in range(76))
        and all(lo * n0 >= 5 for lo, _ in cells_77)
    )
    exp_sigma = F(
        48224704325246366139376816929131166882564264019741925923016621,
        146729325221100053831565392184795351479248956100000000000000000,
    )
    chk.check(
        'Clause (b) exact 77-cell analytic divisor sigma_new = 0.328664391... > 16433/50000 = 0.32866',
        disjoint_77 and sigma_new == exp_sigma and sigma_new > F(16433, 50000),
    )

    # 4. Certified Triple B single-hop headroom rows, unsafe rounding controls, RS 75 ablation, and vanishing-cofactor limits.
    d2, p2, q2, nc2, _ = extra_row(2, '3/5', '2/5', n0, True)
    d3a, p3a, q3a, nc3a, _ = extra_row(3, '3/5', '9/25', n0, True)
    d3b, p3b, q3b, nc3b, _ = extra_row(3, '11/25', '13/25', n0, True)
    rows_b_ok = (
        nc2 == 45
        and nc3a == 48
        and nc3b == 54
        and bool(3 - d2 > 0)
        and bool((3 - d2) * n0 > 1)
        and bool(d2 - p2 > ball(F('0.03406')) * ball(2 + F(1, n0)) * TH)
        and bool(d2 - q2 > ball(F('0.4058')) * ball(2 + F(1, n0)) * TH)
        and bool(d3a > 3 + ball(F(2, n0)))
        and bool(1 - p3a / 3 > ball(F('0.019208')))
        and bool(1 - q3a / 3 > ball(F('0.43834')))
        and bool(d3b > 3 + ball(F(2, n0)))
        and bool(1 - p3b / 3 > ball(F('0.22589')))
        and bool(1 - q3b / 3 > ball(F('0.19855')))
        # Unsafe upward-rounding negative controls.
        and bool((d3a.min(arb(3)) - p3a) / 3 < ball(F('0.01921')))
        and bool((3 - q3b) / 3 < ball(F('0.1986')))
        # Gains over L13743's 2^(-48).
        and F(19208, 10**6) * (2**48) > 5400000000000
        and F(22589, 10**5) * (2**48) > 63500000000000
    )

    # RS 75 ablation: dropping RS 75 causes all 3 Triple B rows to fail their advertised constants at N_0 = 62.5M.
    d2_n, p2_n, _q2_n, _, _ = extra_row(2, '3/5', '2/5', n0, True, allow_rs75=False)
    d3a_n, p3a_n, _q3a_n, _, _ = extra_row(3, '3/5', '9/25', n0, True, allow_rs75=False)
    d3b_n, p3b_n, _q3b_n, _, _ = extra_row(
        3, '11/25', '13/25', n0, True, allow_rs75=False
    )
    rs_ablation_ok = (
        bool((d2_n - p2_n) / (2 * TH) < ball(F('0.03406')))
        and bool((d3a_n.min(arb(3)) - p3a_n) / 3 < ball(F('0.019208')))
        and bool((d3b_n.min(arb(3)) - p3b_n) / 3 < ball(F('0.22589')))
    )

    k_b = ball(1 - F('0.43834')) * TH
    w_b = (TH - k_b) / (k_b + 2 - TH)
    van_b_ok = (
        bool(k_b < ball(F('0.891')))
        and bool(k_b < arb(1))
        and bool(w_b > 0)
        and bool(k_b * (1 + w_b) < ball(F('1.36405')))
    )

    chk.check(
        'Clause (b) Triple B headroom rows (0.03406/0.4058, 0.019208/0.43834, 0.22589/0.19855), rounding controls, RS 75 ablation (3/3 fail), and vanishing-cofactor limits (1.36405 / 0.891 < 1)',
        rows_b_ok and rs_ablation_ok and van_b_ok,
    )


def check_clause_c_triple_a_and_w1_w4(chk: Checker) -> None:
    """Verify Clause (c): 1.4409 Triple A certificate, e^20 ablation, restricted graphs, and W1-W4 simultaneous floors."""
    stats = verify_strong_certificate()
    prefactors = stats['prefactors']
    if not isinstance(prefactors, dict):
        raise AssertionError('prefactors must be dict')
    pref_ok = (
        prefactors[F(1, 50)] == F(1)
        and prefactors[F(1, 10)] == F(1)
        and prefactors[F(1, 4)] == F(9972785485275, 9826885173248)
        and F('1.014847') < prefactors[F(1, 4)] < F('1.014848')
    )
    c_strong = arb(1) / (arb(14409) / arb(10000)).log()
    chk.check(
        f'Clause (c) Triple A mu=1.4409 certificate ({stats["rows"]} rows, {stats["roots"]} roots, {stats["witnesses"]} witnesses, {stats["retained"]} direct leaves, {stats["edges"]} edges; 1/ln(mu) > 2.7377) and restricted prefactors',
        pref_ok and bool(c_strong > arb(27377) / arb(10000)),
    )

    e20_needed = count_triple_a_rows_needing_e20()
    chk.check(
        f'Clause (c) BKLNW e^20 ablation: {e20_needed}/182 Triple A rows strictly require e^20',
        e20_needed == 96,
    )

    # Simultaneous W1-W4 source and target floors at d >= 2*10^9 + card-unit comparisons + unbalanced W4 check.
    rows = data_rows()
    u_rat = F(317, 200)
    w_ok = True
    for t_gap, s2, s3, h2, h3 in [
        (F(1, 2), ('13/25', '12/25'), ('13/25', '12/25'), F('0.231'), F('0.316')),
        (F(29, 50), ('3/5', '11/25'), ('14/25', '2/5'), F('0.075'), F('0.108')),
        (F(0), ('7/25', '8/25'), ('12/25', '26/25'), F('0.065'), F('0.668')),
    ]:
        for place, slopes, h_floor in [(2, s2, h2), (3, s3, h3)]:
            d_r, p_r, q_r = next(
                row[:3]
                for (pl, _i), row in rows.items()
                if pl == place and row[3:] == tuple(map(F, slopes))
            )
            t0 = F(1, 2 * 10**9)
            n_c = (1 + t_gap) / 3 if place == 3 else F(1, 2)
            hi = n_c + 2 * t0 / 3 if place == 3 else n_c
            lo = n_c - 2 * t0 if place == 3 else n_c - t0
            cap = F(1584962, 10**6) if place == 3 else 1 + t_gap - t0
            if not (
                lo * 2 * 10**9 >= 625000000
                and min(cap, d_r * lo) > max(h_floor + p_r * hi, t_gap + t0 + q_r * hi)
            ):
                w_ok = False
        if not (
            h2 / (u_rat + h2) > F('0.03406')
            and h3 / (1 + t_gap + F(2, 2 * 10**9)) > F('0.01921')
        ):
            w_ok = False
    # Verify unbalanced W4 fails L >= 3*floor(d/2) - 1 for d >= 10 (L = d + 2).
    w4_unbal = all((d + 2) < 3 * (d // 2) - 1 for d in (10, 1000, 2 * 10**9))
    chk.check(
        'Clause (c) W1-W4 simultaneous linear headroom (W1/W3: 0.231d/0.316d, W2: 0.075d/0.108d, W4: 0.065d/0.668d) and card-unit bounds',
        w_ok and w4_unbal,
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13767 verification suite."""
    parser = evidence_parser(
        'Verification suite for L13767 (hypergeometric Pade, Kummer divisor, and W1-W4 headroom).'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)
    chk = Checker()
    t0 = time.time()
    print(f'L13767 checks [{"quick" if quick else "full"}]')
    check_clause_a_algebra_and_prime_free(chk, quick)
    check_clause_b_kummer_and_triple_b(chk, quick)
    check_clause_c_triple_a_and_w1_w4(chk)
    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
