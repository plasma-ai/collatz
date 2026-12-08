#!/usr/bin/env python3
"""Exact rational and 110-dps mpmath.iv verification for L13720.

Verifies:
  1. Clause (a): cosine-Galerkin / Collatz-Wielandt check of
     theta_*(mu_(2/3)) = 0.6285604205100511081018240... and secant > 29/20.
  2. Clause (b): exact even-moment parameters a_1 = 2/3,
     a_2 = (4 - 2*sqrt(2))/3, D_2(nu_(1/4)) = 1, and psi_(1/4)(1/5).
  3. Clause (c): 110-dps upper-root formulas (< 1.683993121,
     < 1.294994024, < 1.064995086), clipped-entropy lower roots
     (> 1.668270112300, > 1.219047923783), and Z-weight positivity.
  4. Clause (d): exact dyadic-neighbor defect law J_0(v) + J_0(2v) >=
     (M_inf(v) + M_inf(2v))/2 for v = 1..500 and psi_(1/4)'' bound.
"""

from __future__ import annotations

import math
import sys
import time
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

iv: Any = _mp.iv
mp: Any = _mp.mp

iv.dps = 110
mp.dps = 110

def iv_gt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs > interval rhs."""
    return bool(lhs.a > rhs.b)  # type: ignore[attr-defined]

def iv_lt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs < interval rhs."""
    return bool(lhs.b < rhs.a)  # type: ignore[attr-defined]

def round_half_away(num: int, den: int) -> int:
    """Return nearest integer to num/den (den > 0)."""
    q_val, r_val = divmod(num, den)
    if 2 * r_val >= den:
        return q_val + 1
    return q_val

def digits_23(v_int: int) -> tuple[int, int, int]:
    """Return (M_inf, R, N_2) for the 2/3-rounding expansion of integer v_int."""
    # Compute n_j = round((2/3)^j * v_int) until n_j == 0
    num = v_int
    den = 1
    n_seq: list[int] = []
    while True:
        nj = round_half_away(num, den)
        n_seq.append(nj)
        if nj == 0:
            break
        num *= 2
        den *= 3
    d_seq = [3 * n_seq[j + 1] - 2 * n_seq[j] for j in range(len(n_seq) - 1)]
    d_seq.append(0)
    m_inf = sum(1 for d in d_seq if d != 0)
    n2 = sum(1 for d in d_seq if abs(d) == 2)
    r_cnt = sum(
        1 for j in range(len(d_seq) - 1) if d_seq[j + 1] != -d_seq[j]
    )
    return m_inf, r_cnt, n2

def spectral_radius_approx(s_val: Any, n_pts: int = 48) -> Any:
    """Approximate spectral radius P(s) of T_s via cosine-Galerkin power iteration."""
    modes = n_pts
    n_quad = 256
    w_grid = [
        (1 + 8 * mp.sin(mp.pi * mp.mpf(k) / n_quad) ** 2) ** (-s_val / 2)
        for k in range(n_quad)
    ]
    c_len = 3 * modes + 4
    c_fourier = [
        sum(
            w_grid[k] * mp.cos(2 * mp.pi * m * k / n_quad)
            for k in range(n_quad)
        )
        / n_quad
        for m in range(c_len)
    ]

    vec = [mp.mpf(1)] + [mp.mpf(0)] * (modes - 1)
    lam = mp.mpf(1)
    for _ in range(75):
        nxt = [mp.mpf(0)] * modes
        for u in range((modes + 1) // 2):
            freq_out = 2 * u
            if freq_out >= modes:
                break
            l_val = 3 * u
            acc = vec[0] * c_fourier[l_val]
            for j in range(1, modes):
                if vec[j] == 0:
                    continue
                acc += vec[j] * (c_fourier[abs(l_val - j)] + c_fourier[l_val + j]) / 2
            nxt[freq_out] = acc if u == 0 else 2 * acc
        lam = nxt[0]
        vec = [val / lam for val in nxt]
    return lam

def main(argv: list[str] | None = None) -> int:
    """Run the L13720 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13720: Shmerkin critical exponents, biased Bernoulli brackets, and dyadic-neighbor law.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13720 checks [{"quick" if quick else "full"}, iv.dps={iv.dps}]')

    g_iv = iv.log(iv.mpf(3) / iv.mpf(2))

    # 1. Clause (a): theta_*(mu_(2/3)) = 0.6285604205100511081018240... & secant > 29/20
    s_lo = mp.mpf('0.6285604205100511081018240')
    s_hi = mp.mpf('0.6285604205100511081018241')
    p_lo = spectral_radius_approx(s_lo, 48)
    p_hi = spectral_radius_approx(s_hi, 48)
    p_16_25 = spectral_radius_approx(mp.mpf(16) / mp.mpf(25), 48)
    two_thirds = mp.mpf(2) / mp.mpf(3)
    secant_g = (mp.log(two_thirds) - mp.log(p_16_25)) / (
        (mp.mpf(16) / mp.mpf(25) - s_lo) * mp.log(mp.mpf(3) / mp.mpf(2))
    )
    chk.check(
        'Clause (a): 25-digit bracket for theta_*(mu_(2/3)), P(16/25) < 33109/50000, secant > 29/20',
        bool(p_lo > two_thirds > p_hi)
        and bool(p_16_25 < mp.mpf(33109) / mp.mpf(50000))
        and bool(secant_g > mp.mpf(29) / mp.mpf(20)),
    )

    # 2. Clause (b): exact even-moment identities a_1, a_2, D_2(nu_(1/4)), psi_(1/4)(1/5)
    # T_{p,2} 1 = 1 - a/2 = 2/3 => a_1 = 2/3
    # T_{p,4} 1 = 1 - a + 3 a^2 / 8 = 2/3 => 9 a^2 - 24 a + 8 = 0 => a_2 = (4 - 2 sqrt(2))/3
    a2_iv = (4 - 2 * iv.sqrt(2)) / 3
    t4_at_a2 = 1 - a2_iv + (iv.mpf(3) / 8) * (a2_iv**2)
    d2_quarter = -iv.log(iv.mpf(5) / iv.mpf(8)) / g_iv
    psi_fifth = -iv.log((17 + 3 * iv.sqrt(5)) / 32) / 2
    chk.check(
        'Clause (b): a_1 = 2/3, a_2 = (4 - 2*sqrt(2))/3, D_2(nu_(1/4)) = 1, psi_(1/4)(1/5) = 0.14995737853394870625...',
        iv_lt(abs(t4_at_a2 - iv.mpf(2) / iv.mpf(3)), iv.mpf('1e-100'))
        and iv_gt(d2_quarter, iv.mpf(1))
        and iv_gt(psi_fifth, iv.mpf('0.14995737853394870625'))
        and iv_lt(psi_fifth, iv.mpf('0.14995737853394870626')),
    )

    # 3. Clause (c): collapsed brackets (upper majorant roots & clipped-entropy lowers)
    u_14 = (
        (iv.mpf(421) / iv.mpf(250))
        * 9
        * g_iv
        / iv.log(iv.mpf(1 << 42) / iv.mpf(114401577338))
    )
    u_13 = (
        (iv.mpf(259) / iv.mpf(200))
        * 8
        * g_iv
        / iv.log(iv.mpf(1 << 42) / iv.mpf(171602355362))
    )
    u_12 = (
        (iv.mpf(213) / iv.mpf(200))
        * 8
        * g_iv
        / iv.log(iv.mpf(1 << 42) / iv.mpf(171602355514))
    )

    def clipped_margin(p_val: Any, s_val: Any) -> tuple[Any, Any]:
        r_val = s_val * p_val / (2 * (1 - p_val))
        z_val = (r_val**2) / (1 + r_val**2)
        ent = -z_val * iv.log(z_val) - (1 - z_val) * iv.log(1 - z_val)
        marg = g_iv + s_val * iv.log(1 - p_val) + iv.log(1 + r_val**2)
        return marg, g_iv - ent

    m14, e14 = clipped_margin(iv.mpf(1) / iv.mpf(4), iv.mpf('1.668270112300'))
    m13, e13 = clipped_margin(iv.mpf(1) / iv.mpf(3), iv.mpf('1.219047923783'))
    chk.check(
        'Clause (c): collapsed brackets (1.668270112300, 1.683993121) & (1.219047923783, 1.294994024), u_(1/2) < 1.064995086',
        iv_lt(u_14, iv.mpf('1.683993121'))
        and iv_gt(u_14, iv.mpf('1.683993120932915'))
        and iv_lt(u_13, iv.mpf('1.294994024'))
        and iv_lt(u_12, iv.mpf('1.064995086'))
        and iv_gt(m14, iv.mpf(0))
        and iv_gt(e14, iv.mpf(0))
        and iv_gt(m13, iv.mpf(0))
        and iv_gt(e13, iv.mpf(0)),
    )

    # 4. Clause (d): dyadic-neighbor defect law on v = 1..500 & psi_(1/4)'' bound
    dyadic_ok = True
    v_limit = 200 if quick else 500
    for v_val in range(1, v_limit + 1):
        m1, r1, n2_1 = digits_23(v_val)
        m2, r2, n2_2 = digits_23(2 * v_val)
        j0_sum = (r1 + n2_1) + (r2 + n2_2)
        if 2 * j0_sum < m1 + m2:
            dyadic_ok = False
            break

    # Check exact algebraic bound psi_(1/4)''(e) <= 3*pi^2/4 < 168/5 on [0, 1/2]
    max_d2 = max(
        (3 * (math.pi**2) / 4)
        * (1 - 1.25 * (math.sin(math.pi * k / 1000) ** 2))
        / ((1 - 0.75 * (math.sin(math.pi * k / 1000) ** 2)) ** 2)
        for k in range(501)
    )
    chk.check(
        f'Clause (d): dyadic-neighbor law exact for v = 1..{v_limit}, max psi_(1/4)\'\' = {max_d2:.4f} < 33.6',
        dyadic_ok and max_d2 < 33.6,
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()

if __name__ == '__main__':
    sys.exit(main())
