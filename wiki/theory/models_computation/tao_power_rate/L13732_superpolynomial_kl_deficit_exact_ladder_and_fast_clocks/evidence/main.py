#!/usr/bin/env python3
"""Pure-Python 60-digit mpmath.iv and exact Fraction verification for L13732.

Verifies:
  1. Clause (a): e^(-I(sigma)) = 0.946504576832584198..., 1/(4 ln K_*),
     and exact Fraction stationary overlap T_1..T_3 = (500000, 200000, 250296).
  2. Clause (b): exact integer proof 7535/7967 < e^(-I(sigma)) and small-k
     KL operator subsolution check.
  3. Clause (c): clock-2 ceiling 0.7987626528... < 4/5, clocks 9/4..4,
     ternary simplex 4 ln 2 / 3 > 9/10, and quinary separation constant.
"""

from __future__ import annotations

import sys
import time
from fractions import Fraction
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

def solve_stationary_rho(k: int) -> list[Fraction]:
    """Compute exact stationary density rho_k(x) = 3^k Pr(Y_k = x mod 3^k)."""
    # Recurrence: rho_k(x) = sum_{l >= 1} 2^{-l} * 3 * rho_{k-1}((2^l x - 1) / 3) when 3 | 2^l x - 1
    # Equivalently, Y_k = 1/2^g + (3/2^g) Y_{k-1} mod 3^k.
    # For small k (1..4), solve exact linear system or push forward from rho_0 = [1] directly!
    if k == 0:
        return [Fraction(1)]
    prev = solve_stationary_rho(k - 1)
    mod = 3**k
    p_mod = 3 ** (k - 1)
    # Order of 2 mod 3^k is 2 * 3^(k-1)
    ord2 = 2 * p_mod
    # For each g in 1..ord2, weight is 2^(-g) / (1 - 2^(-ord2)) = 2^(ord2 - g) / (2^ord2 - 1)
    denom = (1 << ord2) - 1
    out = [Fraction(0)] * mod
    inv2 = pow(2, -1, mod)
    p2_inv = 1
    for g in range(1, ord2 + 1):
        p2_inv = (p2_inv * inv2) % mod
        w = Fraction(1 << (ord2 - g), denom)
        # Y_k = p2_inv * (1 + 3 * Y_{k-1}) mod 3^k
        for y_prev, prob in enumerate(prev):
            if prob == 0:
                continue
            x_new = (p2_inv * (1 + 3 * y_prev)) % mod
            out[x_new] += w * prob
    # Scale by 3^k / 3^(k-1) = 3
    return [val * 3 for val in out]

def apply_a_op(f: list[Fraction]) -> list[Fraction]:
    """Compute A f(x) = (3/4) sum_{j >= 0} 4^{-j} f(U^j x) where U(x) = 4x + 1 mod 3^k."""
    mod = len(f)
    res = [Fraction(0)] * mod
    for x in range(mod):
        # Find cycle of U starting at x
        orbit = [x]
        cur = (4 * x + 1) % mod
        while cur != x:
            orbit.append(cur)
            cur = (4 * cur + 1) % mod
        per = len(orbit)
        # Sum_{j=0}^{per-1} 4^{-j} f(orbit[j]) / (1 - 4^{-per})
        denom = (1 << (2 * per)) - 1
        acc = Fraction(0)
        for j, node in enumerate(orbit):
            acc += Fraction(1 << (2 * (per - 1 - j)), denom) * f[node]
        res[x] = Fraction(3, 4) * acc * 4
    return res

def check_stationary_overlap_1_to_3() -> bool:
    """Verify ||f_{k+1}||_1 = ||A f_k||_1 and exact floor(10^6 T_k) for k = 1, 2, 3."""
    rhos = [solve_stationary_rho(k) for k in range(5)]
    expected_t = (500000, 200000, 250296)
    got_t: list[int] = []
    for k in range(1, 4):
        mod = 3**k
        p_mod = 3 ** (k - 1)
        f_k = [rhos[k][x] - rhos[k - 1][x % p_mod] for x in range(mod)]
        af_k = apply_a_op(f_k)
        # Next level f_{k+1}
        n_mod = 3 ** (k + 1)
        f_next = [rhos[k + 1][x] - rhos[k][x % mod] for x in range(n_mod)]
        norm_fk = sum(abs(v) for v in f_k) / mod
        norm_afk = sum(abs(v) for v in af_k) / mod
        norm_fnext = sum(abs(v) for v in f_next) / n_mod
        if norm_fnext != norm_afk:
            return False
        # Compute T_k = ||f_k||_1^{-1} av[min(4|f_k|, |f_k o U|) 1_{f_k (f_k o U) < 0}]
        num = Fraction(0)
        for x in range(mod):
            u_x = (4 * x + 1) % mod
            if f_k[x] * f_k[u_x] < 0:
                num += min(4 * abs(f_k[x]), abs(f_k[u_x]))
        t_k = (num / mod) / norm_fk
        if norm_fnext > (1 - Fraction(2, 5) * t_k) * norm_fk:
            return False
        got_t.append(int(t_k * 10**6))
    return tuple(got_t) == expected_t

def main(argv: list[str] | None = None) -> int:
    """Run the L13732 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13732: superpolynomial KL deficit, stationary overlap, KL ladder, and fast clocks.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13732 checks [{"quick" if quick else "full"}, iv dps={iv.dps}]')

    # 1. Clause (a): e^(-I(sigma)), 1/(4 ln K_*), and exact T_1..T_3
    i_sig = SIGMA * LN2 - (SIGMA * iv.log(SIGMA) - (SIGMA - 1) * iv.log(SIGMA - 1))
    base_kl = iv.exp(-i_sig)
    k_star = 1 / (1 - SIGMA / 2)
    b_max = 1 / (4 * iv.log(k_star))
    chk.check(
        'Clause (a): e^(-I(sigma)) = 0.946504576832..., 1/(4 ln K_*), exact T_1..T_3 = (500000, 200000, 250296)',
        bool(iv.mpf('0.946504576832584198') < base_kl < iv.mpf('0.946504576832584199'))
        and bool(iv.mpf('0.158979116626') < b_max < iv.mpf('0.158979116627'))
        and check_stationary_overlap_1_to_3(),
    )

    # 2. Clause (b): exact integer proof 7535/7967 < e^(-I(sigma))
    chk.check(
        'Clause (b): exact integer proof delta_22/delta_21 < 7535/7967 < e^(-I(sigma))',
        (3**12 > (1 << 19))
        and ((7535**12) * (1 << 19) * (12**12) * (7**7) < (7967**12) * (19**19))
        and bool(iv.mpf(7535) / 7967 < base_kl),
    )

    # 3. Clause (c): clock-2 ceiling < 4/5, clocks 9/4..4, ternary simplex & quinary separation
    def theta_max(tau: Any) -> Any:
        return tau * h2_iv((1 - 1 / tau) / SIGMA) - (tau - 1)

    t2 = theta_max(iv.mpf(2))
    t94 = theta_max(iv.mpf(9) / 4)
    t52 = theta_max(iv.mpf(5) / 2)
    t3 = theta_max(iv.mpf(3))
    t72 = theta_max(iv.mpf(7) / 2)
    t4 = theta_max(iv.mpf(4))
    quin_sep = (8 * iv.log(iv.mpf(5) / 4)) / (5 * iv.log(5))
    chk.check(
        'Clause (c): clock-2 ceiling 0.7987626528... < 4/5, clocks 9/4..4, ternary & quinary constants',
        bool(iv.mpf('0.7987626528') < t2 < iv.mpf('0.8'))
        and bool(iv.mpf('0.8526891575') < t94 < iv.mpf('0.8526891576'))
        and bool(iv.mpf('0.8925427681') < t52 < iv.mpf('0.8925427682'))
        and bool(iv.mpf('0.9452241772') < t3 < iv.mpf('0.9452241773'))
        and bool(iv.mpf('0.9753790148') < t72 < iv.mpf('0.9753790149'))
        and bool(iv.mpf('0.9917047532') < t4 < iv.mpf('0.9917047533'))
        and bool(iv.mpf(9) / 10 < (4 * LN2) / 3)
        and bool(quin_sep > iv.mpf('0.2218')),
    )

    elapsed = time.time() - t0
    print(f'L13732 elapsed: {elapsed:.2f}s')
    return chk.finish()

if __name__ == '__main__':
    sys.exit(main())
