#!/usr/bin/env python3
"""Finite identity, constant, and threshold checks for L13585.

Checks:
  1. 256-bit flint.arb enclosures for all analytic constants in L13585.
  2. Truncated brute-force verification (b_i <= 18 in full mode, <= 14 in
     --quick, vs H = 4K + 60 DP) of clause (a) (double-Parseval identity,
     monotonicity in U, and exact diagonal mass (theta/(2 - theta))^K) at K = 4.
  3. Physical-space top-bit Parseval identity on Z/2^l Z at l = 8 (direct
     O(2^(2l)) two-copy sum) and l = 10 (full mode).
  4. Threshold and index inequalities of clauses (b) and (c).
"""

from __future__ import annotations

import math
import sys
import time
from collections import defaultdict
from fractions import Fraction

from flint import acb, arb, arb_poly, ctx

from tools import Checker, evidence_parser

ctx.prec = 256
LN2 = arb(2).log()
PI = arb.pi()


def log2_b(x: arb) -> arb:
    """Return log2(x) in flint.arb ball arithmetic."""
    return x.log() / LN2


def ceil_arb(val: arb) -> int:
    """Return certified integer ceiling of ball val, raising if ambiguous."""
    res = val.ceil().unique_fmpz()
    if res is None:
        msg = f'ambiguous integer ceiling for {val}'
        raise ValueError(msg)
    return int(res)


def floor_arb(val: arb) -> int:
    """Return certified integer floor of ball val, raising if ambiguous."""
    res = val.floor().unique_fmpz()
    if res is None:
        msg = f'ambiguous integer floor for {val}'
        raise ValueError(msg)
    return int(res)


def frac_arb(val: Fraction) -> arb:
    """Convert an exact Fraction to a certified arb ball."""
    return arb(val.numerator) / val.denominator


def check_1_constants(checker: Checker) -> None:
    """Certify 256-bit flint.arb enclosures for all constants in L13585."""
    alpha = log2_b(arb(3))
    theta = 1 / alpha
    omt = 1 - theta
    h = -(theta * log2_b(theta) + omt * log2_b(omt))
    eta_star = 1 - h
    gamma0 = (theta / 2) * log2_b(arb(1) / 2) + (1 - theta / 2) * log2_b(
        (1 - theta / 2) / omt
    )
    zeta = -log2_b(1 - 2 * theta / 3)
    omega = theta / (3 - 4 * theta)
    diag = theta / (2 - theta)
    diag_exp = -log2_b(diag)
    phys_diag_exp = -log2_b(theta * theta + omt * omt)

    checker.check(
        '256-bit arb enclosures of gamma0, zeta, Omega, theta/(2-theta), and diagonal exponents',
        bool(arb('0.2946127668') < gamma0 < arb('0.2946127669'))
        and bool(arb('0.7874178016') < zeta < arb('0.7874178017'))
        and bool(arb('1.3247006966') < omega < arb('1.3247006967'))
        and bool(arb('0.4608454206') < diag < arb('0.4608454207'))
        and bool(arb('1.1176451800') < diag_exp < arb('1.1176451801'))
        and bool(arb('0.9043180') < phys_diag_exp < arb('0.9043181')),
    )
    checker.check(
        '2*gamma0 - 1/4 > 1/3, 2*zeta - 3/4 > 1/3, and eta* < h',
        bool(2 * gamma0 - arb(1) / 4 > arb(1) / 3)
        and bool(2 * zeta - arb(3) / 4 > arb(1) / 3)
        and bool(eta_star < h),
    )


def check_2_double_parseval(checker: Checker, *, bmax: int, tol: arb) -> None:
    """Verify double-Parseval identity, monotonicity, and diagonal mass at K = 4."""
    alpha = log2_b(arb(3))
    theta = 1 / alpha
    omt = 1 - theta
    K = 4
    mod3 = 3**K
    inv2 = (mod3 + 1) // 2
    inv2_p = [1] * 80
    for A in range(1, 80):
        inv2_p[A] = (inv2_p[A - 1] * inv2) % mod3

    def E_K(u: int) -> arb:
        H = 4 * K + 60
        c = [acb(0)] * (H + 1)
        c[0] = acb(1)
        two_pi = 2 * PI
        for j in range(1, K + 1):
            s = [acb(0)] * (H + 1)
            val = acb(0)
            for A in range(1, H + 1):
                val = theta * c[A - 1] + omt * val
                s[A] = val
            mod_m = 3 ** (K - j + 1)
            for A in range(j, H + 1):
                r = (u * inv2_p[A]) % mod_m
                s[A] *= acb(0, -two_pi * r / mod_m).exp()
            for A in range(j):
                s[A] = acb(0)
            c = s
        return sum((v.real * v.real + v.imag * v.imag for v in c), arb(0))

    # Count exact integer multiplicities per (B4, X4) and per B4 (weights depend only on B4)
    counts_by_b: dict[int, dict[int, int]] = defaultdict(lambda: defaultdict(int))
    total_by_b: dict[int, int] = defaultdict(int)
    for b1 in range(1, bmax + 1):
        B1 = b1
        X1 = inv2_p[B1]
        for b2 in range(1, bmax + 1):
            B2 = B1 + b2
            X2 = (X1 + 3 * inv2_p[B2]) % mod3
            for b3 in range(1, bmax + 1):
                B3 = B2 + b3
                X3 = (X2 + 9 * inv2_p[B3]) % mod3
                for b4 in range(1, bmax + 1):
                    B4 = B3 + b4
                    X4 = (X3 + 27 * inv2_p[B4]) % mod3
                    counts_by_b[B4][X4] += 1
                    total_by_b[B4] += 1

    theta4 = theta**4
    weight_b = {B4: theta4 * (omt ** (B4 - 4)) for B4 in total_by_b}
    diag_mass = sum(
        (arb(cnt) * (weight_b[B4] ** 2) for B4, cnt in total_by_b.items()), arb(0)
    )
    pr_same_B = sum(
        ((arb(cnt) * weight_b[B4]) ** 2 for B4, cnt in total_by_b.items()), arb(0)
    )
    diag_err = abs(diag_mass - (theta / (2 - theta)) ** K)
    checker.check(
        f'K=4 diagonal mass matches (theta/(2-theta))^4 within {float(tol.mid()):.0e} (bmax={bmax})',
        bool(diag_err < tol),
        f'diag_err={float(diag_err.mid()):.3e}',
    )

    # Aggregate weighted pair mass per residue difference d in Z/mod3 Z
    diff_mass = [arb(0)] * mod3
    for B4, x_counts in counts_by_b.items():
        pair_d = [0] * mod3
        items = list(x_counts.items())
        for X1, c1 in items:
            for X2, c2 in items:
                pair_d[(X1 - X2) % mod3] += c1 * c2
        w2 = weight_b[B4] ** 2
        for d in range(mod3):
            if pair_d[d]:
                diff_mass[d] += arb(pair_d[d]) * w2

    e_cache = {u: E_K(u) for u in range(1, 8)}
    parseval_ok = True
    monotone_ok = True
    max_diff = arb(0)
    prev_E: arb | None = None
    for U in (1, 2, 4, 8):
        lhs = 2 * sum(((1 - arb(u) / U) * e_cache[u] for u in range(1, U)), arb(0))
        fejer_sum = diff_mass[0] * U
        for d in range(1, mod3):
            if diff_mass[d] != 0:
                xi = PI * d / mod3
                f_val = ((U * xi).sin() / xi.sin()) ** 2 / U
                fejer_sum += diff_mass[d] * f_val
        rhs = fejer_sum - pr_same_B
        diff = abs(lhs - rhs)
        max_diff = max_diff.max(diff)
        if not bool(diff < tol):
            parseval_ok = False
        if prev_E is not None and not bool(lhs > prev_E):
            monotone_ok = False
        prev_E = lhs

    checker.check(
        f'K=4 double-Parseval identity matches within {float(tol.mid()):.0e} for U in (1,2,4,8) (bmax={bmax})',
        parseval_ok,
        f'max_diff={float(max_diff.mid()):.3e}',
    )
    checker.check(
        'K=4 collision excess E_K(U) is nondecreasing in U in (1,2,4,8)', monotone_ok
    )


def check_3_physical_parseval(checker: Checker, *, levels: tuple[int, ...]) -> None:
    """Verify physical-space top-bit Parseval identity and diagonal mass on Z/2^l Z."""
    theta = 1 / log2_b(arb(3))
    omt = 1 - theta
    tol_eq = arb(1) / 10**50
    diag_ok = True
    parseval_ok = True

    for lvl in levels:
        N = 1 << lvl
        theta_pows = [theta**k for k in range(lvl + 1)]
        omt_pows = [omt**k for k in range(lvl + 1)]
        w = []
        for n_val in range(N):
            x = n_val
            odd = 0
            for _ in range(lvl):
                b = x & 1
                odd += b
                x = (3 * x + 1) >> 1 if b else x >> 1
            w.append(theta_pows[odd] * omt_pows[lvl - odd])
        diag_sum = sum((v * v for v in w), arb(0))
        diag_ref = (theta * theta + omt * omt) ** lvl
        if not (
            diag_sum.overlaps(diag_ref) and bool(abs(diag_sum - diag_ref) < tol_eq)
        ):
            diag_ok = False

        # Exact cyclic autocorrelation via certified arb_poly multiplication
        prod_w = arb_poly(w) * arb_poly(w[::-1])
        corr = [prod_w[N - 1]] + [
            prod_w[N - 1 - d] + prod_w[2 * N - 1 - d] for d in range(1, N)
        ]

        # Certified DFT modes m[u] for u = 1..7
        two_pi_over_n = 2 * PI / N
        m_sq: dict[int, arb] = {}
        for u in range(1, 8):
            acc = acb(0)
            for idx, w_val in enumerate(w):
                acc += w_val * acb(0, -two_pi_over_n * ((u * idx) % N)).exp()
            m_sq[u] = acc.real * acc.real + acc.imag * acc.imag

        for U in (1, 2, 4, 8):
            lhs = 2 * sum(((1 - arb(u) / U) * m_sq[u] for u in range(1, U)), arb(0))
            fejer_tot = corr[0] * U
            for d in range(1, N):
                xi = PI * d / N
                f_val = ((U * xi).sin() / xi.sin()) ** 2 / U
                fejer_tot += corr[d] * f_val
            rhs = fejer_tot - 1
            if not (lhs.overlaps(rhs) and bool(abs(lhs - rhs) < tol_eq)):
                parseval_ok = False

    checker.check(
        f'physical-space diagonal sum w^2 = (theta^2 + (1-theta)^2)^l for l in {levels}',
        diag_ok,
    )
    checker.check(
        f'physical-space top-bit Parseval identity for l in {levels}, U in (1,2,4,8)',
        parseval_ok,
    )


def check_4_thresholds(checker: Checker) -> None:
    """Verify threshold and index inequalities in clauses (b) and (c)."""
    alpha = log2_b(arb(3))
    theta = 1 / alpha

    col_ok = True
    for a_prime_fr in (
        Fraction(1, 100),
        Fraction(1, 20),
        Fraction(1, 5),
        Fraction(1, 2),
        Fraction(3, 2),
        Fraction(3, 1),
    ):
        a_prime_arb = frac_arb(a_prime_fr)
        cand_a = theta * a_prime_arb / 4
        if bool(cand_a < arb(1) / 4):
            a_is_quarter = False
            a_arb = cand_a
        elif bool(cand_a > arb(1) / 4):
            a_is_quarter = True
            a_arb = arb(1) / 4
        else:
            col_ok = False
            continue
        for K_star in (1, 10, 50):
            l0 = max(ceil_arb(2 * K_star / theta), ceil_arb(alpha / a_arb))
            for lvl in (l0, l0 + 1, l0 + 5, l0 + 50):
                K0 = floor_arb((theta / 2) * lvl)
                if a_is_quarter and lvl % 4 == 0:
                    u_ceil = arb(1 << (lvl // 4 + 1))
                else:
                    u_ceil = (arb(2) ** (a_arb * lvl + 1)).ceil()
                for K in (K0 + 1, K0 + 2, lvl):
                    exp_ak = a_prime_fr * K
                    if exp_ak.denominator == 1:
                        rhs_floor = arb(1 << exp_ak.numerator)
                    else:
                        rhs_floor = (arb(2) ** frac_arb(exp_ak)).floor()
                    if K_star > K or not bool(rhs_floor >= u_ceil):
                        col_ok = False

    ex_ok = True
    for a_fr in (Fraction(1, 20), Fraction(1, 5), Fraction(2, 5), Fraction(4, 5)):
        for c_fr in (Fraction(1, 20), Fraction(1, 5), Fraction(1, 2), Fraction(9, 10)):
            eps1 = min(a_fr / (1 - a_fr), c_fr, Fraction(1, 2))
            N0 = max(4, math.ceil(Fraction(2, 1) / eps1))
            for N in (N0, N0 + 1, N0 + 20):
                j = math.floor(eps1 * N)
                if not (2 <= j <= N // 2):
                    ex_ok = False
                for lvl in range(N + 2, N + j + 1):
                    if not (lvl - N - 1 < a_fr * lvl and j - 1 - c_fr * N < 0):
                        ex_ok = False

    checker.check(
        "clause (b) threshold checks: K >= K_* and ceil(2^(a l + 1)) <= floor(2^(a' K))",
        col_ok,
    )
    checker.check(
        'clause (c) threshold checks: 2 <= j <= N//2, l - N - 1 < a l, j - 1 - c N < 0',
        ex_ok,
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13585 check suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13585: two-copy collision and exceptional-set Fourier bridges.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    checker = Checker()
    t0 = time.time()
    print(f'L13585 checks [{"quick" if quick else "full"}]')

    check_1_constants(checker)
    check_2_double_parseval(
        checker,
        bmax=14 if quick else 18,
        tol=arb(1) / 10**10 if quick else arb(1) / 10**12,
    )
    check_3_physical_parseval(checker, levels=(8,) if quick else (8, 10))
    check_4_thresholds(checker)

    print(f'elapsed = {time.time() - t0:.2f}s')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
