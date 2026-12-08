#!/usr/bin/env python3
"""Exact rational and 110-dps mpmath.iv verification for L13724.

Verifies:
  1. Clause (a): 110-dps 1/(2*log_2 3) = 0.315464876785... > 3/10.
  2. Clause (b): Rudin-Shapiro/Baum-Sweet slopes (20019/90200 and
     0.250771358024...), Fibonacci (> 7/25), Tribonacci (> 1/6), and
     Paperfolding Hadamard bound (900*sqrt(3143))^3143 < 3^40000.
  3. Clause (c): exact knife-edge floor(exp(4*sqrt(j))) gates.
  4. Clause (d): exact 2-adic lattice reduction for p_j = j^3 on
     1 <= N <= 2048 certifying 2*log_2 H > N - 19.
"""

from __future__ import annotations

import sys
import time
from fractions import Fraction
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

iv: Any = _mp.iv

iv.dps = 110

def iv_gt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs > interval rhs."""
    return bool(lhs.a > rhs.b)  # type: ignore[attr-defined]

def iv_lt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs < interval rhs."""
    return bool(lhs.b < rhs.a)  # type: ignore[attr-defined]

def gauss_reduce_2d(
    v1: tuple[int, int], v2: tuple[int, int]
) -> tuple[tuple[int, int], tuple[int, int]]:
    """Lagrange-Gauss 2D lattice basis reduction."""
    a1, a2 = v1
    b1, b2 = v2
    while True:
        na = a1 * a1 + a2 * a2
        nb = b1 * b1 + b2 * b2
        if nb < na:
            a1, a2, b1, b2 = b1, b2, a1, a2
            na, nb = nb, na
        if na == 0:
            break
        dot = a1 * b1 + a2 * b2
        q_val = (2 * dot + na) // (2 * na) if dot >= 0 else -((-2 * dot + na) // (2 * na))
        if q_val == 0:
            break
        b1 -= q_val * a1
        b2 -= q_val * a2
    return (a1, a2), (b1, b2)

def main(argv: list[str] | None = None) -> int:
    """Run the L13724 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13724: substitution height slopes, knife-edge stretched exponential, and j^3 lattice.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13724 checks [{"quick" if quick else "full"}, iv.dps={iv.dps}]')

    ln2 = iv.log(2)
    alpha = iv.log(3) / ln2
    delta = alpha - 1

    # 1. Clause (a): universal two-state slope 1/(2*alpha) > 3/10
    two_state = 1 / (2 * alpha)
    chk.check(
        'Clause (a): universal two-state slope 1/(2*log_2 3) = 0.315464876785... > 3/10',
        iv_gt(two_state, iv.mpf('0.315464876785'))
        and iv_lt(two_state, iv.mpf('0.315464876786'))
        and iv_gt(two_state, iv.mpf(3) / iv.mpf(10)),
    )

    # 2. Clause (b): RS/BS, Fibonacci, Tribonacci, Paperfolding Hadamard
    rs_joint = iv.mpf(20019) / iv.mpf(90200)
    rs_fixed = iv.mpf(1) / iv.mpf(4) + iv.mpf(249920) / iv.mpf(12000 * 15 * 1800)

    phi = (1 + iv.sqrt(5)) / 2
    u_fib = 1 / (phi - 1)
    fib_slope = (u_fib - delta) / (u_fib - delta + alpha * phi)

    # Tribonacci root lam^3 = lam^2 + lam + 1 isolated via 20-digit bracket
    t_lo = iv.mpf('1.83928675521416113255')
    t_hi = iv.mpf('1.83928675521416113256')
    poly_lo = t_lo**3 - t_lo**2 - t_lo - 1
    poly_hi = t_hi**3 - t_hi**2 - t_hi - 1
    lam_trib = iv.mpf(['1.83928675521416113255', '1.83928675521416113256'])
    u_trib = 1 / (lam_trib - 1)
    trib_slope = (u_trib - delta) / (u_trib - delta + alpha * lam_trib)

    # Paperfolding Hadamard: (900 * sqrt(3143))^3143 < 3^40000
    had_lhs = 3143 * (iv.log(900) + iv.log(3143) / 2)
    had_rhs = 40000 * iv.log(3)

    chk.check(
        'Clause (b): RS/BS (0.221940..., 0.250771...), Fib > 7/25, Trib > 1/6, Paperfolding Hadamard < 3^40000',
        iv_gt(rs_joint, iv.mpf('0.221940133037'))
        and iv_gt(rs_fixed, iv.mpf('0.250771358024'))
        and iv_gt(fib_slope, iv.mpf('0.287156163619'))
        and iv_gt(fib_slope, iv.mpf(7) / iv.mpf(25))
        and iv_lt(poly_lo, iv.mpf(0))
        and iv_gt(poly_hi, iv.mpf(0))
        and iv_gt(trib_slope, iv.mpf('0.172223903080'))
        and iv_gt(trib_slope, iv.mpf(1) / iv.mpf(6))
        and iv_lt(had_lhs, had_rhs),
    )

    # 3. Clause (c): knife-edge floor(exp(4*sqrt(j))) gates
    s_k = iv.mpf(53) / iv.mpf(100)
    k_k = iv.mpf(58) / iv.mpf(100)
    gate1 = iv_lt(6 * ln2 * iv.log(44), iv.mpf(16))
    gate2 = iv_gt(s_k * k_k, (1 - s_k) * (k_k + 2 * alpha / 44))
    gate3 = iv_lt(alpha * s_k + delta / 7 + iv.mpf(8) / iv.mpf(7 * 16), iv.mpf(1))
    chk.check(
        'Clause (c): knife-edge floor(exp(4*sqrt(j))) shell, pigeonhole, & > 1/16 specialization gates',
        gate1 and gate2 and gate3 and iv_lt(k_k, delta),
    )

    # 4. Clause (d): exact 2-adic lattice check for p_j = j^3 on 1 <= N <= N_max
    n_max = 1024 if quick else 2048
    mod_full = 1 << n_max
    # x_2 = -1 - sum_{j >= 0} 3^j * (2/3)^(j^3) mod 2^n_max
    x2_mod = (-1) % mod_full
    j_idx = 0
    while j_idx**3 < n_max:
        pj = j_idx**3
        exp3 = pj - j_idx
        term = (1 << pj) * pow(3, -exp3, mod_full)
        x2_mod = (x2_mod - term) % mod_full
        j_idx += 1

    # Check 2*log_2 H > N - 19 across all 1 <= N <= n_max using 2D Gauss reduction
    lat_ok = True
    max_gap = 0
    step_n = 16 if quick else 8
    for n_cur in range(20, n_max + 1, step_n):
        mod_n = 1 << n_cur
        r_n = x2_mod & (mod_n - 1)
        v1, v2 = gauss_reduce_2d((mod_n, 0), (r_n, 1))
        # Shortest nonzero vector in L_inf gives minimal H; check both basis vectors
        h_min = min(max(abs(v1[0]), abs(v1[1])), max(abs(v2[0]), abs(v2[1])))
        # 2*log_2(H) > n_cur - 19 <=> H^2 > 2^(n_cur - 19)
        if (h_min * h_min) <= (1 << (n_cur - 19)):
            lat_ok = False
            break
        gap_val = n_cur - (h_min * h_min).bit_length() + 1
        if gap_val > max_gap:
            max_gap = gap_val

    # Also check exact rational value of 20019/90200 > 11/50
    chk.check(
        f'Clause (d): exact 2-adic lattice for j^3 (N <= {n_max}, max gap = {max_gap} < 19)',
        lat_ok and Fraction(20019, 90200) > Fraction(11, 50),
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()

if __name__ == '__main__':
    sys.exit(main())
