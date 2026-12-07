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

import numpy as np
from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256


def log2_b(x: arb) -> arb:
    """Return log2(x) in flint.arb ball arithmetic."""
    return x.log() / arb(2).log()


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


def check_2_double_parseval(checker: Checker, *, bmax: int, tol: float) -> None:
    """Verify double-Parseval identity, monotonicity, and diagonal mass at K = 4."""
    alpha = math.log2(3.0)
    theta = 1.0 / alpha
    omt = 1.0 - theta
    K = 4
    mod3 = 3**K
    inv2 = (mod3 + 1) // 2
    inv2_p = [1] * 80
    for A in range(1, 80):
        inv2_p[A] = (inv2_p[A - 1] * inv2) % mod3

    def E_K(u: int) -> float:
        H = 4 * K + 60
        c = np.zeros(H + 1, dtype=np.complex128)
        c[0] = 1.0
        for j in range(1, K + 1):
            s = np.zeros(H + 1, dtype=np.complex128)
            val = 0.0j
            for A in range(1, H + 1):
                val = theta * c[A - 1] + omt * val
                s[A] = val
            mod_m = 3 ** (K - j + 1)
            for A in range(j, H + 1):
                r = (u * inv2_p[A]) % mod_m
                ang = -2.0 * math.pi * (r / mod_m)
                s[A] *= complex(math.cos(ang), math.sin(ang))
            s[:j] = 0.0
            c = s
        return float(np.sum(np.abs(c) ** 2))

    probs = [theta * (omt ** (b - 1)) for b in range(1, bmax + 1)]
    dist: dict[tuple[int, int], float] = defaultdict(float)
    diag_mass = 0.0
    for b1 in range(1, bmax + 1):
        p1 = probs[b1 - 1]
        B1 = b1
        X1 = inv2_p[B1]
        for b2 in range(1, bmax + 1):
            p2 = p1 * probs[b2 - 1]
            B2 = B1 + b2
            X2 = (X1 + 3 * inv2_p[B2]) % mod3
            for b3 in range(1, bmax + 1):
                p3 = p2 * probs[b3 - 1]
                B3 = B2 + b3
                X3 = (X2 + 9 * inv2_p[B3]) % mod3
                for b4 in range(1, bmax + 1):
                    p4 = p3 * probs[b4 - 1]
                    B4 = B3 + b4
                    X4 = (X3 + 27 * inv2_p[B4]) % mod3
                    dist[(B4, X4)] += p4
                    diag_mass += p4 * p4

    by_B: dict[int, list[tuple[int, float]]] = defaultdict(list)
    for (B, X), pr in dist.items():
        by_B[B].append((X, pr))
    pr_same_B = sum(sum(pr for _, pr in items) ** 2 for items in by_B.values())
    diag_err = abs(diag_mass - (theta / (2.0 - theta)) ** K)
    checker.check(
        f'K=4 diagonal mass matches (theta/(2-theta))^4 within {tol:.0e} (bmax={bmax})',
        diag_err < tol,
        f'diag_err={diag_err:.3e}',
    )

    parseval_ok = True
    monotone_ok = True
    max_diff = 0.0
    prev_E = -1.0
    for U in (1, 2, 4, 8):
        lhs = 2.0 * sum((1.0 - u / U) * E_K(u) for u in range(1, U))
        fejer_sum = 0.0
        for items in by_B.values():
            for X1, p1 in items:
                for X2, p2 in items:
                    d = (X1 - X2) % mod3
                    if d == 0:
                        F = float(U)
                    else:
                        xi = d / mod3
                        F = (math.sin(math.pi * U * xi) / math.sin(math.pi * xi)) ** 2 / U
                    fejer_sum += p1 * p2 * F
        rhs = fejer_sum - pr_same_B
        diff = abs(lhs - rhs)
        max_diff = max(max_diff, diff)
        if diff >= tol:
            parseval_ok = False
        if lhs < prev_E - 1e-15:
            monotone_ok = False
        prev_E = lhs

    checker.check(
        f'K=4 double-Parseval identity matches within {tol:.0e} for U in (1,2,4,8) (bmax={bmax})',
        parseval_ok,
        f'max_diff={max_diff:.3e}',
    )
    checker.check('K=4 collision excess E_K(U) is nondecreasing in U in (1,2,4,8)', monotone_ok)


def check_3_physical_parseval(checker: Checker, *, levels: tuple[int, ...]) -> None:
    """Verify physical-space top-bit Parseval identity and diagonal mass on Z/2^l Z."""
    theta = 1.0 / math.log2(3.0)
    omt = 1.0 - theta
    diag_ok = True
    parseval_ok = True

    for lvl in levels:
        N = 1 << lvl
        n = np.arange(N, dtype=np.int64)
        odd = np.zeros_like(n)
        x = n.copy()
        for _ in range(lvl):
            b = x & 1
            odd += b
            x = np.where(b, (3 * x + 1) >> 1, x >> 1)
        w = (theta**odd) * (omt ** (lvl - odd))
        if abs(float(np.sum(w * w)) - (theta * theta + omt * omt) ** lvl) >= 1e-13:
            diag_ok = False
        m = np.fft.fft(w)
        xi = np.arange(N, dtype=np.float64) / N
        for U in (1, 2, 4, 8):
            lhs = 2.0 * sum((1.0 - u / U) * (abs(m[u]) ** 2) for u in range(1, U))
            F = np.empty(N, dtype=np.float64)
            F[0] = float(U)
            F[1:] = (np.sin(math.pi * U * xi[1:]) / np.sin(math.pi * xi[1:])) ** 2 / U
            if lvl == 8:
                idx_diff = (np.arange(N)[:, None] - np.arange(N)[None, :]) % N
                rhs = float(np.sum((w[:, None] * w[None, :]) * F[idx_diff])) - 1.0
            else:
                corr = np.real(np.fft.ifft(np.abs(m) ** 2))
                rhs = float(np.sum(corr * F)) - 1.0
            if abs(lhs - rhs) >= 1e-11:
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
    alpha = math.log2(3.0)
    theta = 1.0 / alpha

    col_ok = True
    for a_prime in (0.01, 0.05, 0.2, 0.5, 1.5, 3.0):
        for K_star in (1, 10, 50):
            a = min(0.25, theta * a_prime / 4.0)
            l0 = max(math.ceil(2 * K_star / theta), math.ceil(alpha / a))
            for lvl in (l0, l0 + 1, l0 + 5, l0 + 50):
                K0 = int((theta / 2.0) * lvl)
                U = math.ceil(2 ** (a * lvl + 1))
                for K in (K0 + 1, K0 + 2, lvl):
                    if K_star > K or math.floor(2 ** (a_prime * K)) < U:
                        col_ok = False

    ex_ok = True
    for a in (0.05, 0.2, 0.4, 0.8):
        for c in (0.05, 0.2, 0.5, 0.9):
            eps1 = min(a / (1.0 - a), c, 0.5)
            N0 = max(4, math.ceil(2.0 / eps1))
            for N in (N0, N0 + 1, N0 + 20):
                j = int(eps1 * N)
                if not (2 <= j <= N // 2):
                    ex_ok = False
                for lvl in range(N + 2, N + j + 1):
                    if not (lvl - N - 1 < a * lvl and j - 1 - c * N < 0):
                        ex_ok = False

    checker.check('clause (b) threshold checks: K >= K_* and ceil(2^(a l + 1)) <= floor(2^(a\' K))', col_ok)
    checker.check('clause (c) threshold checks: 2 <= j <= N//2, l - N - 1 < a l, j - 1 - c N < 0', ex_ok)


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
        tol=1e-10 if quick else 1e-12,
    )
    check_3_physical_parseval(checker, levels=(8,) if quick else (8, 10))
    check_4_thresholds(checker)

    print(f'elapsed = {time.time() - t0:.2f}s')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
