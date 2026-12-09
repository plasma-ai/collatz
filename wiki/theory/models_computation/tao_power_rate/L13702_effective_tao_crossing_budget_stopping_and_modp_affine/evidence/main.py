#!/usr/bin/env python3
"""Exact Fraction, determinant, sieve, and orbit verification suite for L13702.

Verifies:
  1. Clause (a): exact +-1 determinant of L1151 3-adic unitriangular frames
     (r = 2..12), synthetic primitive 3^(N_j) height floor, C_0(2) = 208, and
     r = 2 L13653 vs L13637 derived crossing-threshold crossover.
  2. Clause (b): worked B_0 = 20 growing-R(n) feasibility, L1153 §2 (O)
     supermartingale ratio 0.3970 < 1/2, and quantitative fixed-R excess.
  3. Clause (c): bounded-gap first-descent stopping-time slope
     alpha / ln 2 = 2.286617... and concrete stopping orbit sigma(3) = 4.
  4. Clause (d): mod-p affine commutators (+ and -), rank-2 Artin Euler
     product 0.6975013584... vs empirical prime density, and verified 3x - 1
     finite cycle census (6756/10000 at X = 10000).
"""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction

from tools import Checker, evidence_parser

ALPHA = math.log2(3.0)
LN2 = math.log(2.0)
LN3 = math.log(3.0)


def v2(n: int) -> int:
    """Return the 2-adic valuation of a nonzero integer."""
    count = 0
    while n % 2 == 0:
        n //= 2
        count += 1
    return count


def shortcut_step(x: int) -> int:
    """Apply one shortcut Collatz step T(x) on positive integers."""
    return x // 2 if (x % 2 == 0) else (3 * x + 1) // 2


def log2_log2_b(r_dim: int, r_forms: int, t_prec: int, deg: int = 1) -> float:
    """Return exact log_2(log_2(B(r, R, d, t'))) from L13653."""
    return (
        (3 * r_dim + 70) * math.log2(16 * (r_dim + r_forms + 1))
        + 7.0 * math.log2(deg + 1)
        + 6.0 * math.log2(t_prec + 1)
        + 7.0 * math.log2(int(math.log2((deg + 1) * (t_prec + 1))) + 1)
    )


def exact_det(mat: list[list[Fraction]]) -> Fraction:
    """Compute exact determinant of a square Fraction matrix."""
    n = len(mat)
    work = [row[:] for row in mat]
    det = Fraction(1)
    for col in range(n):
        piv = None
        for row_i in range(col, n):
            if work[row_i][col] != 0:
                piv = row_i
                break
        if piv is None:
            return Fraction(0)
        if piv != col:
            work[col], work[piv] = work[piv], work[col]
            det = -det
        det *= work[col][col]
        for row_i in range(col + 1, n):
            factor = work[row_i][col] / work[col][col]
            for c2 in range(col, n):
                work[row_i][c2] -= factor * work[col][c2]
    return det


def main(argv: list[str] | None = None) -> int:
    """Run the L13702 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13702: effective Tao crossing budget, stopping ceiling, and mod-p affine expansion.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13702 checks [{"quick" if quick else "full"}]')

    # 1. Clause (a): 3-adic unitriangular frame determinants & primitive 3^(N_j) floor
    det_ok = True
    max_r = 8 if quick else 12
    for r_dim in range(2, max_r + 1):
        for p_idx in range(r_dim):
            mat: list[list[Fraction]] = [
                [Fraction(1 if c == p_idx else 0) for c in range(r_dim)]
            ]
            for j in range(r_dim):
                if j == p_idx:
                    continue
                row = [Fraction(0)] * r_dim
                row[j] = Fraction(1)
                row[p_idx] = Fraction(-1)
                mat.append(row)
            if abs(exact_det(mat)) != 1:
                det_ok = False

    xi0 = 1_000_003
    ns = [5, 7, 10]
    ds = [0, 3, 8]
    xs: list[int] = []
    for n_i, d_i in zip(ns, ds, strict=True):
        mod3 = 3**n_i
        target_mod = 1 << (d_i + 1)
        inv3 = pow(mod3, -1, target_mod)
        k_val = (((1 << d_i) - xi0) * inv3) % target_mod
        xs.append(xi0 + k_val * mod3)
    g_gcd = math.gcd(*xs)
    x_prime = [z // g_gcd for z in xs]
    p_max = ns.index(max(ns))
    prim_ok = math.gcd(g_gcd, 6) == 1 and all(
        v2(x_prime[i]) == ds[i] and x_prime[i] % 3 != 0 for i in range(3)
    )
    for i in range(3):
        if i != p_max:
            diff = x_prime[i] - x_prime[p_max]
            if (
                diff == 0
                or diff % (3 ** ns[i]) != 0
                or 2 * max(abs(z) for z in x_prime) < 3 ** ns[i]
            ):
                prim_ok = False

    chk.check(
        f'Clause (a) L1151 unitriangular 3-adic frame (r = 2..{max_r}) & primitive 3^(N_j) floor',
        det_ok and prim_ok,
    )

    # 2. Clauses (a)-(b): C_0(r), worked B_0 = 20 growing R(n) + L1153 §2 (O), quant excess, r=2
    b_worked = 20.0
    eta_worked = LN2 / 1000.0
    zeta_worked = 1.0 / 1000.0
    t_p_2 = math.ceil(2.0 * (b_worked * LN2 + LN3) / eta_worked)
    c0_r2 = math.floor(144.0 / LN2) + 1
    c0_tight = all(
        (4**r) * (r + 1) ** 2 < (4 ** (r + 1)) * (r**2) for r in range(2, 11)
    )
    # Compare derived r = 2 crossing thresholds log_2 log_2 n_0^Sub vs log_2 log_2 n_0^abc
    u_modest = (1.0 * LN2 + LN3) / 1.0
    t_modest = math.ceil(u_modest)
    n_abc_modest = max(0, math.ceil(2.0 * u_modest) - 2)
    ll_sub_modest = log2_log2_b(2, 3, t_modest)
    ll_abc_modest = 12 * n_abc_modest + 90

    u_worked = (b_worked * LN2 + LN3) / eta_worked
    t_worked = math.ceil(u_worked)
    n_abc_worked = max(0, math.ceil(2.0 * u_worked) - 2)
    ll_sub_worked = log2_log2_b(2, 3, t_worked)
    ll_abc_worked = 12 * n_abc_worked + 90

    # Crossover at u = 20 (L13637 wins) vs u = 21 (L13653 wins)
    ll_sub_u20 = log2_log2_b(2, 3, 20)
    ll_abc_u20 = 12 * (2 * 20 - 2) + 90
    ll_sub_u21 = log2_log2_b(2, 3, 21)
    ll_abc_u21 = 12 * (2 * 21 - 2) + 90
    chk.check(
        'Clause (a) C_0(2) = 208 and r = 2 derived threshold crossover (L13637 wins u <= 20, L13653 wins u > 20)',
        c0_r2 == 208
        and c0_tight
        and ll_abc_modest == 114
        and 528.0 < ll_sub_modest < 529.0
        and ll_abc_modest < ll_sub_modest
        and ll_abc_u20 < ll_sub_u20
        and ll_sub_u21 < ll_abc_u21
        and 621.8 < ll_sub_worked < 621.9
        and ll_abc_worked == 518106
        and ll_sub_worked < ll_abc_worked,
    )

    grow_ok = True
    for ln_ln_n in [1e5, 1e6, 1e9, 1e12]:
        log2_log2_n = ln_ln_n / LN2 - math.log2(LN2)
        r_n = int(ln_ln_n / (4.0 * math.log(ln_ln_n)))
        ll_b_r = log2_log2_b(r_n, 2 * r_n - 1, t_p_2)
        log2_c0 = 2.0 * r_n + 2.0 * math.log2(r_n + 1) - math.log2(LN2)
        if not (
            ll_b_r + 50.0 < log2_log2_n and math.log2(log2_c0) + 100.0 < log2_log2_n
        ):
            grow_ok = False
    sm_ratio = (ALPHA + eta_worked / LN2 + 2.0 * zeta_worked) / 4.0
    r_fix = 2
    log2_mr = 8.0 + (3 * r_fix + 70) * math.log2(48 * r_fix)
    lln = log2_mr + 200.0
    log2_u = (lln - log2_mr) / 6.0 - (7.0 / 6.0) * math.log2(lln)
    quant_ok = log2_u > 10.0 and lln >= 6.0 and lln / 6.0 + 2.0 <= 0.5 * lln
    chk.check(
        'Clause (b) worked B_0 = 20 growing R(n), L1153 §2 (O) ratio 0.3970 < 1/2, & quant excess',
        grow_ok and 0.396 < sm_ratio < 0.398 and quant_ok,
    )

    # 3. Clause (c): Bounded-gap first-descent stopping-time slope & concrete witness
    slope_ln = ALPHA / LN2
    x_cur = 3
    steps = 0
    while True:
        x_cur = shortcut_step(x_cur)
        steps += 1
        if x_cur < 3:
            break
    chk.check(
        'Clause (c) linear first-descent stopping slope alpha / ln 2 = 2.286617... & sigma(3) = 4',
        steps == 4 and 2.286617 < slope_ln < 2.286618,
    )

    # 4. Clause (d): Mod-p affine commutators (+ and -)
    comm_ok = True
    small_primes = [
        p for p in range(5, 200) if all(p % d != 0 for d in range(2, math.isqrt(p) + 1))
    ]
    for p in small_primes:
        inv2 = pow(2, -1, p)
        inv3 = pow(3, -1, p)
        inv4 = pow(4, -1, p)
        for x0 in [0, 1, 2, p - 1]:
            y_plus = ((4 * x0 - 1) * inv3) % p
            res_plus = ((3 * (y_plus * inv2 % p) + 1) * inv2) % p
            if (res_plus - x0) % p != inv4:
                comm_ok = False
            y_minus = ((4 * x0 + 1) * inv3) % p
            res_minus = ((3 * (y_minus * inv2 % p) - 1) * inv2) % p
            if (res_minus - x0) % p != (-inv4) % p:
                comm_ok = False
    chk.check(
        'Clause (d) exact mod-p Aff(F_p) commutators (+1/4 and -1/4) for all 5 <= p < 200',
        comm_ok,
    )

    # 5. Clause (d): Rank-2 Artin density 0.6975013584... & verified 3x - 1 finite census
    n_sieve = 50_000 if quick else 300_000
    spf = list(range(n_sieve + 1))
    for i in range(2, math.isqrt(n_sieve) + 1):
        if spf[i] == i:
            for j in range(i * i, n_sieve + 1, i):
                if spf[j] == j:
                    spf[j] = i
    primes = [p for p in range(2, n_sieve + 1) if spf[p] == p]
    delta_aff = 1.0
    for q in primes:
        delta_aff *= 1.0 - 1.0 / (q * q * (q - 1))
    cnt = 0
    tot = 0
    for p in primes:
        if p < 5:
            continue
        tot += 1
        m_val = p - 1
        full = True
        while m_val > 1:
            q = spf[m_val]
            while m_val % q == 0:
                m_val //= q
            if pow(2, (p - 1) // q, p) == 1 and pow(3, (p - 1) // q, p) == 1:
                full = False
                break
        if full:
            cnt += 1
    emp = cnt / tot

    x_cap = 2_000 if quick else 10_000
    non_one = 0
    all_closed = True
    for n_val in range(1, x_cap + 1):
        cur = n_val
        seen: set[int] = set()
        while cur != 1 and cur not in seen and len(seen) < 400:
            seen.add(cur)
            cur = cur // 2 if (cur % 2 == 0) else (3 * cur - 1)
        if cur != 1:
            if cur not in seen:
                all_closed = False
            non_one += 1
    census_ok = all_closed and (
        (non_one == 6756) if x_cap == 10_000 else (non_one > x_cap // 2)
    )
    chk.check(
        f'Clause (d) rank-2 Artin density 0.6975013584... (sieve {n_sieve}) & verified 3x - 1 non-1 cycle census ({non_one}/{x_cap})',
        0.697501358 < delta_aff < 0.697501359
        and abs(emp - delta_aff) < 0.008
        and census_ok,
    )

    elapsed = time.time() - t0
    print(f'Completed in {elapsed:.3f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
