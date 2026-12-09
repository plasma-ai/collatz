#!/usr/bin/env python3
"""Pure-Python 60-digit mpmath.iv and exact integer/Fraction verification for L13734.

Verifies:
  1. Clauses (a) & (c): K_* - 1 = 3.818841679306..., C_* = 8.383067881709...,
     P_{1/16} = 0.591496... > 1/2, delta_{1/16} = 0.024292..., exact reverse-gap
     residue max-atom <= (2/3)^r (r = 1..3), and 4,440 recentering congruences
     (with exact mod-5 cancellation for c = +5).
  2. Clause (c2): exact global fair branch gradient maxima for ell = 1..20,
     carry conjugation, exact large-d coupling I = c(3^d - 1)/2, and TV = 1
     local wall (j = 1..5, recovering q_0 from c^(-1) 2^j I_j mod 3^j).
  3. Clause (d): 3 genuine theta = 1/16 fertile heads and live exact marginal
     arrival-time kernel identity on actual tau_1 (first tilted minimizer z in R,
     exact H steps, r < 17(k + 4)) for (k, h) in {(3, 8), (5, 20), (7, 40)}
     across c in {+1, -1, +5}.
"""

from __future__ import annotations

import math
import sys
import time
from collections import defaultdict
from fractions import Fraction
from functools import cache
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

iv: Any = _mp.iv
iv.dps = 60

LN2 = iv.log(2)
SIGMA = iv.log(3) / LN2


def h2_iv(x: Any) -> Any:
    """Return binary entropy H_2(x) in interval arithmetic."""
    return -(x * iv.log(x) + (1 - x) * iv.log(1 - x)) / LN2


def step_t(x: int, c: int) -> int:
    """Apply shortcut map T_c."""
    return (3 * x + c) // 2 if (x & 1) else (x // 2)


def child_canon(c: int, d: int, intercept: int, q: int) -> tuple[int, int]:
    """Canonicalized pair-kernel child (d >= 0 via endpoint swap)."""
    b = q ^ (intercept & 1)
    e = d + q - b
    if e >= 0:
        return e, ((3**q) * intercept + c * (q - (3**e) * b)) // 2
    return -e, (c * (b - (3 ** (-e)) * q) - (3**b) * intercept) // 2


def check_reverse_gap_max_atom() -> bool:
    """Verify exact reverse-gap residue max-atom <= (2/3)^r for r = 1..3."""
    probs: list[Fraction] = [Fraction(1)]
    for r in range(1, 4):
        mod = 3**r
        ord2 = 2 * (3 ** (r - 1))
        denom = (1 << ord2) - 1
        inv2 = pow(2, -1, mod)
        nxt = [Fraction(0)] * mod
        p2_inv = 1
        for g in range(1, ord2 + 1):
            p2_inv = (p2_inv * inv2) % mod
            w = Fraction(1 << (ord2 - g), denom)
            for y_prev, pr in enumerate(probs):
                if pr == 0:
                    continue
                x_new = (p2_inv * (1 + 3 * y_prev)) % mod
                nxt[x_new] += w * pr
        if max(nxt) > Fraction(2, 3) ** r:
            return False
        probs = nxt
    return True


def _prefix_end(x: int, steps: int, c: int) -> tuple[int, int]:
    a = 0
    for _ in range(steps):
        a += x & 1
        x = step_t(x, c)
    return x, a


def check_recentering_congruences() -> bool:
    """Verify 4,440 (a2) recentering congruences (1,480 per carry) and +5 mod-5 cancellation."""
    total = 0
    for c in (1, -1, 5):
        checks = 0
        for i in range(2, 5):
            for u in range(1 << i):
                x_end, a_c = _prefix_end(u, i, c)
                y_end, b_c = _prefix_end(u + 1, i, c)
                a0 = _prefix_end(u, 2, c)[1]
                b0 = _prefix_end(u + 1, 2, c)[1]
                da = a_c - a0
                db = b_c - b0
                delta = db - da
                d = a_c - b_c
                i_val = (3 ** max(-d, 0)) * x_end - (3 ** max(d, 0)) * y_end
                if c == 5:
                    inv2i = pow(1 << i, -1, 5)
                    rhs_mod5 = (-inv2i * pow(3, max(a_c, b_c), 5)) % 5
                    if (i_val % 5) != rhs_mod5:
                        return False
                    xi = (pow(3, b0 + da, 5) * inv2i) % 5
                    if xi not in (1, 2, 3, 4):
                        return False
                    if delta >= 0:
                        cmp_num = (-i_val - pow(3, delta + max(d, 0), 5) * xi) % 5
                    else:
                        cmp_num = (
                            -pow(3, -delta, 5) * i_val - pow(3, max(d, 0), 5) * xi
                        ) % 5
                    if cmp_num != 0:
                        return False
                stride = 3 ** (2 - da)
                inv3a = pow(3**a_c, -1, 256)
                inv_stride = pow(stride, -1, 256)
                inv3dp = pow(3 ** max(d, 0), -1, 256)
                for v in range(5):
                    for e in range(stride):
                        for j in range(2):
                            n = u + (1 << i) * (v + e + stride * j)
                            w = ((v + e + x_end * inv3a) * inv_stride + j) % 256
                            x_rec = (3 ** (a0 + 2)) * w
                            y_rec = (3 ** (b0 + 2 + delta)) * w - i_val * inv3dp
                            if (x_rec - _prefix_end(n, i, c)[0]) % 256 != 0:
                                return False
                            if (y_rec - _prefix_end(n + 1, i, c)[0]) % 256 != 0:
                                return False
                            checks += 1
        if checks != 1480:
            return False
        total += checks
    return total == 4440


def check_gradient_and_local_walls() -> bool:
    """Verify exact global gradient maxima ell=1..20, conjugation, large-d family, and TV=1 wall."""
    expected_20 = (
        2,
        4,
        8,
        16,
        32,
        63,
        124,
        245,
        484,
        958,
        1899,
        3767,
        7478,
        14851,
        29508,
        58654,
        116627,
        231967,
        461489,
        918300,
    )

    @cache
    def hit_unit(ell: int, d: int, intercept: int) -> int:
        if d == 0 and intercept == 0:
            return 1 << ell
        if ell == 0 or d > ell:
            return 0
        c0 = child_canon(1, d, intercept, 0)
        c1 = child_canon(1, d, intercept, 1)
        return hit_unit(ell - 1, c0[0], c0[1]) + hit_unit(ell - 1, c1[0], c1[1])

    def grad_unit(ell: int, d: int, intercept: int) -> int:
        c0 = child_canon(1, d, intercept, 0)
        c1 = child_canon(1, d, intercept, 1)
        return abs(hit_unit(ell, c0[0], c0[1]) - hit_unit(ell, c1[0], c1[1]))

    got: list[int] = []
    for ell in range(1, 21):
        g = (1 << ell) - hit_unit(ell, 2, 2)
        if g <= (1 << ell) - math.comb(ell, ell // 2):
            return False
        if grad_unit(ell, 1, 1) != g:
            return False
        got.append(g)
    if tuple(got) != expected_20:
        return False

    # Carry conjugation c -> c*I across c in {+1, -1, +5}
    for c in (1, -1, 5):
        for d in range(12):
            for intercept in (-3, -1, 0, 1, 3):
                for q in (0, 1):
                    e, j_out = child_canon(1, d, intercept, q)
                    if child_canon(c, d, c * intercept, q) != (e, c * j_out):
                        return False

    # Large-d coupling family I = c(3^d - 1)/2
    for c in (1, -1):
        for d in range(1, 12):
            i_val = c * ((3**d) - 1) // 2
            p_bit = i_val & 1
            num = c * (1 - 2 * p_bit) * (3**d) - (c + 2 * i_val) * (3**p_bit)
            den = 2 * (3**d)
            if num % den != 0:
                return False
            j_val = num // den
            if d % 2 == 0:
                if j_val != 0 or child_canon(c, d, i_val, 0) != child_canon(
                    c, d, i_val, 1
                ):
                    return False
            elif j_val != -2 * c:
                return False

    # TV = 1 local wall for j = 1..5: P^(j-1)(F_0(2j, 0), .) and P^(j-1)(F_1(2j, 0), .) disjoint
    for c in (1, -1, 5):
        for j in range(1, 6):
            d = 2 * j
            mod = 3**j
            c_inv = pow(c, -1, mod)
            seen: list[set[tuple[int, int]]] = [set(), set()]
            for bits in range(1 << j):
                q0 = bits & 1
                sd, si = d, 0
                for step in range(j):
                    sd, si = child_canon(c, sd, si, (bits >> step) & 1)
                e_rec = (c_inv * ((1 << j) * si)) % mod
                if (e_rec & 1) != q0:
                    return False
                seen[q0].add((sd, si))
            if not seen[0].isdisjoint(seen[1]):
                return False
    return True


def assign_tilted_head(n: int, c: int) -> tuple[int, int]:
    """Exact Clause (d) first tilted-minimizer assignment at theta = 1/16."""
    z = n
    while (z & 1) == 0:
        z >>= 1
    r = (n // z).bit_length() - 1
    if z % 3 == 0:
        v = 3 * z + c
        e = (v & -v).bit_length() - 1
        z = v >> e
        r += e
    v = z
    best = z**16
    at = 0
    for j in range(1, best.bit_length()):
        v = step_t(v, c)
        score = (v**16) << j
        if score < best:
            best, z, at = score, v, j
    return z, r + at


def tau1_gt_h(x: int, c: int, h: int) -> bool:
    """Return True iff actual tau_1(x) > h (does not reach 1 within h steps)."""
    for _ in range(h + 1):
        if x == 1:
            return False
        x = step_t(x, c)
    return True


def check_fertile_heads_and_arrival_kernel() -> bool:
    """Verify 3 genuine theta=1/16 fertile heads & exact marginal kernel identity on actual tau_1."""
    expected_heads = {
        1: (8400511, 1, 429, 79712307440),
        -1: (24473, 17, 180, 40219750),
        5: (71099, 23, 232, 29225362),
    }
    for c, (z0, exp_f, exp_tau, exp_peak) in expected_heads.items():
        if (z0 & 1) != 1 or z0 % 3 == 0:
            return False
        z = z0
        seen: dict[int, int] = {}
        while z not in seen:
            j = len(seen)
            seen[z] = j
            if ((z**16) << j) < (z0**16):
                return False
            z = step_t(z, c)
        f_min = min(seen)
        tau_f = seen[f_min]
        peak = max(v for v, idx in seen.items() if idx <= tau_f)
        if (f_min, tau_f, peak) != (exp_f, exp_tau, exp_peak):
            return False

        for k_val, h_cap in ((3, 8), (5, 20), (7, 40)):
            lo, hi = 1 << k_val, 2 << k_val
            a_counts: dict[tuple[int, int], int] = defaultdict(int)
            direct_late = 0
            for n in range(lo, hi):
                if tau1_gt_h(n, c, h_cap):
                    direct_late += 1
                zh, r_lag = assign_tilted_head(n, c)
                if (zh & 1) != 1 or zh % 3 == 0 or r_lag >= 17 * (k_val + 4):
                    return False
                a_counts[(zh, r_lag)] += 1

            # Group by head z in R and verify exact rational identity Pr_{I_k}(tau_1 > h) = sum_z Phi_k(z)/z
            lhs = Fraction(direct_late, 1 << k_val)
            rhs = Fraction(0)
            heads: dict[int, list[tuple[int, int]]] = defaultdict(list)
            for (zh, r_lag), cnt in a_counts.items():
                heads[zh].append((r_lag, cnt))
            for zh, pairs in heads.items():
                # Compute phi contribution for this single shell k_val
                phi_z = Fraction(0)
                for r_lag, cnt in pairs:
                    if r_lag > h_cap or tau1_gt_h(zh, c, h_cap - r_lag):
                        phi_z += Fraction(zh * cnt, 1 << k_val)
                rhs += phi_z / zh
            if lhs != rhs:
                return False
    return True


def main(argv: list[str] | None = None) -> int:
    """Run the L13734 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13734: full-range pair cancellation, postcritical survival, fair gradient, and kernel.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13734 checks [{"quick" if quick else "full"}, iv dps={iv.dps}]')

    # 1. Clauses (a) & (c): K_* - 1, C_*, P_{1/16}, delta_{1/16}, reverse-gap max-atom, recentering
    k_star = 1 / (1 - SIGMA / 2)
    c_star = SIGMA * iv.sqrt(k_star) / (2 - SIGMA)
    p_16 = (iv.mpf(15) / 16) / SIGMA
    delta_16 = 1 - h2_iv(p_16)
    chk.check(
        'Clauses (a)-(c): K_* - 1, C_*, delta_{1/16}, reverse-gap <= (2/3)^r (r=1..3), 4440 recenterings',
        bool(iv.mpf('3.818841679306') < k_star - 1 < iv.mpf('3.818841679307'))
        and bool(iv.mpf('8.383067881709') < c_star < iv.mpf('8.383067881710'))
        and bool(iv.mpf('0.591496') < p_16 < iv.mpf('0.591497'))
        and bool(iv.mpf('0.024292') < delta_16 < iv.mpf('0.024293'))
        and check_reverse_gap_max_atom()
        and check_recentering_congruences(),
    )

    # 2. Clause (c2): exact fair gradient maxima ell=1..20, conjugation, large-d, TV=1 local wall (j=1..5)
    chk.check(
        'Clause (c2): global fair gradient maxima (ell=1..20), conjugation, large-d, TV=1 local wall (j=1..5)',
        check_gradient_and_local_walls(),
    )

    # 3. Clause (d): 3 genuine theta=1/16 fertile heads & exact marginal arrival-time kernel on actual tau_1
    chk.check(
        'Clause (d): 3 genuine theta=1/16 heads & exact marginal kernel identity on actual tau_1 (+1, -1, +5)',
        check_fertile_heads_and_arrival_kernel(),
    )

    elapsed = time.time() - t0
    print(f'L13734 elapsed: {elapsed:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
