#!/usr/bin/env python3
"""Exact algebraic and finite-B checks for L13587 (multi-block Subspace separation).

Checks:

1. Exact {2, 3}-free part identities and the inductive subspace-elimination
   identities (i')-(iv') of P(k).
2. Finite-B empirical separation check for K = 2 and K = 3 free blocks
   (B in {140, 210, 280}; B = 140 under --quick) confirming H_0 ||theta d|| > 1
   on all sampled nonzero pairs.
3. Load-bearing hypothesis-(2) negative control: violating c_m D_m <= P_3
   yields an explicit nonzero d = P_3 with ||theta d|| = 1/Q <= 1/H_0.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13587_multiblock_subspace_separation/evidence/main.py
"""

from __future__ import annotations

import math
import random
import sys

from tools import Checker, evidence_parser


def free_23(z: int) -> int:
    """Return [z] = |z| |z|_2 |z|_3, the {2, 3}-free part of nonzero integer z."""
    n = abs(z)
    while n % 2 == 0:
        n //= 2
    while n % 3 == 0:
        n //= 3
    return n


def check_inductive_algebra(checker: Checker) -> None:
    """Check {2, 3}-free part inequalities and subspace elimination (i')-(iv')."""
    rng = random.Random(20261207)
    free_ok = True
    for _ in range(200):
        y = rng.randint(1, 500) * rng.choice([-1, 1])
        z = rng.randint(1, 500) * rng.choice([-1, 1])
        a = rng.randint(0, 6)
        b = rng.randint(0, 4)
        if free_23((1 << a) * (3**b) * z) != free_23(z):
            free_ok = False
        if free_23(y * z) > abs(y) * free_23(z):
            free_ok = False
    checker.check(
        '{2, 3}-free part identities [2^a 3^b z] = [z] and [yz] <= |y|[z] hold', free_ok
    )

    # Check subspace elimination algebra on synthetic tuples with Q | (U + sum T_m)
    elim_ok = True
    for k in (2, 3, 4):
        q_mod = 1 << 16
        for _ in range(30):
            ts = [rng.randint(-50, 50) or 1 for _ in range(k - 1)]
            lams = [rng.randint(-7, 7) or 1 for _ in range(k)]
            # Construct T_k so sum lam_m T_m = 0 by scaling ts by lam_k
            ts = [t * lams[-1] for t in ts]
            t_last = -sum(lams[m] * ts[m] for m in range(k - 1)) // lams[-1]
            if t_last == 0:
                continue
            ts.append(t_last)
            u_val = q_mod * rng.randint(10, 30) - sum(ts)
            j = k - 1
            lam_j = lams[j]
            s_prime = [m for m in range(k) if m != j and lams[m] != lam_j]
            u_prime = lam_j * u_val
            t_primes = [(lam_j - lams[m]) * ts[m] for m in s_prime]
            if (u_prime + sum(t_primes)) % q_mod != 0:
                elim_ok = False
            # Product bound check: |U'||U'|_3 prod [T'_m] <= |lam_j| prod |lam_j - lam_m| * |U||U|_3 prod [T_m]
            lhs_prod = free_23(u_prime) * (
                1 << ((abs(u_prime) & -abs(u_prime)).bit_length() - 1)
            )
            rhs_prod = (
                free_23(u_val)
                * (1 << ((abs(u_val) & -abs(u_val)).bit_length() - 1))
                * abs(lam_j)
            )
            for idx, m in enumerate(s_prime):
                lhs_prod *= free_23(t_primes[idx])
                rhs_prod *= abs(lam_j - lams[m])
            for t_m in ts:
                rhs_prod *= free_23(t_m)
            if lhs_prod > rhs_prod:
                elim_ok = False
    checker.check(
        "inductive subspace elimination preserves Q-divisibility and product bound (iv')",
        elim_ok,
    )


def check_finite_b_separation(checker: Checker, quick: bool) -> None:
    """Empirical finite-B multi-block separation check for K = 2 and K = 3."""
    p_dens = 1.0 / math.log2(3)
    rng = random.Random(20261207)
    bs = (140,) if quick else (140, 210, 280)
    all_sep = True
    pairs_checked = 0
    for k_blk in (2, 3):
        for b_val in bs:
            l_len = (10 * b_val) // 7
            e_len = l_len - b_val
            c_start = max(12, b_val // 10)
            tot_free = e_len - 12
            h_m = tot_free // k_blk
            g_m = max(10, (l_len // 2 - tot_free - c_start) // k_blk)
            o_m = max(1, round(0.385 * h_m))
            j_start = round(p_dens * c_start)
            j_end = j_start + k_blk * o_m + (k_blk - 1) * g_m
            q_mod = 1 << (l_len - c_start)
            p3 = 3**j_end
            q_inv = pow(p3, -1, q_mod)
            h_0 = 1 << (e_len - 6)

            c_list = [
                (1 << (m * (h_m + g_m))) * (3 ** ((k_blk - 1 - m) * (o_m + g_m)))
                for m in range(k_blk)
            ]

            def rand_free_c(h_loc: int = h_m, o_loc: int = o_m) -> int:
                pos = sorted(rng.sample(range(h_loc), o_loc))
                return sum(
                    (1 << pos_i) * (3 ** (o_loc - 1 - idx))
                    for idx, pos_i in enumerate(pos)
                )

            n_samples = 150 if quick else 300
            pts = sorted(
                (q_inv * sum(c_list[m] * rand_free_c() for m in range(k_blk))) % q_mod
                for _ in range(n_samples)
            )
            min_gap = min(
                min(pts[i + 1] - pts[i] for i in range(len(pts) - 1)),
                q_mod - pts[-1] + pts[0],
            )
            if min_gap * h_0 <= q_mod:
                all_sep = False
            pairs_checked += (n_samples * (n_samples - 1)) // 2

    checker.check(
        f'finite-B multi-block separation (K = 2, 3) passes across {pairs_checked} sampled pairs',
        all_sep and pairs_checked > 0,
    )


def check_hypothesis2_control(checker: Checker) -> None:
    """Verify hypothesis (2) is load-bearing by violating c_m D_m <= P_3."""
    q_mod = 1 << 60
    p3 = 3**15  # 14,348,907 < 2^24
    q_inv = pow(p3, -1, q_mod)
    h_0 = 1 << 30
    # Choose k = 2, c_1 = 1, c_2 = 2^4, d_1 = P_3 - 16, d_2 = 1 -> d = P_3 != 0
    # Here D_1 = P_3, D_2 = 1, so D_1 * D_2 = P_3 << H_0 (hypothesis (1) holds!),
    # while c_1 D_1 = P_3 violates hypothesis (2), giving ||theta d|| = 1/Q <= 1/H_0!
    c1, c2 = 1, 16
    d1, d2 = p3 - 16, 1
    d_val = c1 * d1 + c2 * d2
    rem = (q_inv * d_val) % q_mod
    dist = min(rem, q_mod - rem)
    checker.check(
        'negative control: violating hypothesis (2) yields nonzero d = P_3 with ||theta d|| = 1/Q <= 1/H_0',
        d_val == p3 and d_val != 0 and p3 < h_0 and dist == 1 and dist * h_0 <= q_mod,
    )


def main() -> int:
    """Run every check and return the Checker exit status."""
    args = evidence_parser((__doc__ or '').split('\n')[0]).parse_args()
    checker = Checker()
    check_inductive_algebra(checker)
    check_finite_b_separation(checker, quick=args.quick)
    check_hypothesis2_control(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
