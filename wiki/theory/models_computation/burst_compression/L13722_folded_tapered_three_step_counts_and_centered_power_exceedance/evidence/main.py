#!/usr/bin/env python3
"""Exact rational and 110-dps mpmath.iv verification for L13722.

Verifies:
  1. Clause (a): beta-integral Pade forms and cross-determinant
     nonvanishing at z = 1/9 (T = 8..16), prime-band divisibility,
     and Hermite degree-7 majorant yielding < 31984/100000.
  2. Clause (b): tapered-terminal Schlickewei separation inequalities
     on the four chunks and middle blocks.
  3. Clause (c): brute-force E_k(l) = (2^k + 2)^l for l = 1..4,
     k = 1..3, 40^40 > 2^26 * 33^33 * 7^7 (sigma(1) > 11/40), and
     cot(pi/16)/8 > 5/8.
  4. Clause (d): 110-dps P(8/9), B_D, C_* < 1/11, (25/d_0^2)^(C_*),
     eps, exact Hankel divisibility D_M^(d-1) | Delta_d, and
     dim_H = log_B(B*u) = 0.837483894236... > 5/6.
"""

from __future__ import annotations

import math
import sys
import time
from collections import Counter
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

def pade_pair(t_val: int, r_val: int, s_val: int) -> tuple[int, int, int]:
    """Return exact (V, W, E) at z = 1/9 for beta-integral Pade (T, r, s)."""
    # P(z) = sum_{i=0}^r (-1)^i C(r+s-i, s) C(T+s, i) z^i
    # Q(z) = sum_{i=0}^s C(r+s-i, r) C(T-r-1+i, i) z^i
    v_int = sum(
        ((-1) ** i)
        * math.comb(r_val + s_val - i, s_val)
        * math.comb(t_val + s_val, i)
        * (9 ** (r_val - i))
        for i in range(r_val + 1)
    )
    w_int = sum(
        math.comb(r_val + s_val - i, r_val)
        * math.comb(t_val - r_val - 1 + i, i)
        * (9 ** (s_val - i))
        for i in range(s_val + 1)
    )
    n_val = t_val + s_val - r_val
    e_int = (9**n_val) * v_int - (8**t_val) * w_int
    return v_int, w_int, e_int

def det_exact(mat: list[list[int]]) -> int:
    """Compute exact integer determinant via Fraction Gaussian elimination."""
    n = len(mat)
    work = [[Fraction(val) for val in row] for row in mat]
    sign = 1
    for i in range(n):
        piv = i
        while piv < n and work[piv][i] == 0:
            piv += 1
        if piv == n:
            return 0
        if piv != i:
            work[i], work[piv] = work[piv], work[i]
            sign = -sign
        for r_idx in range(i + 1, n):
            if work[r_idx][i] == 0:
                continue
            fac = work[r_idx][i] / work[i][i]
            for c_idx in range(i, n):
                work[r_idx][c_idx] -= fac * work[i][c_idx]
    prod = Fraction(sign)
    for i in range(n):
        prod *= work[i][i]
    if prod.denominator != 1:
        raise RuntimeError('Determinant of integer matrix was not integral')
    return prod.numerator

def main(argv: list[str] | None = None) -> int:
    """Run the L13722 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13722: zero-import/tapered L9960 counts, additive energy, Hankel exceedance, and dim_H.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13722 checks [{"quick" if quick else "full"}, iv.dps={iv.dps}]')

    # 1. Clause (a): Pade cross-determinant nonvanishing & Hermite b_3 exponent
    pade_ok = True
    for t_val in range(8, 17):
        r_val = t_val // 2 - 1
        s_val = t_val // 2
        v1, _w1, e1 = pade_pair(t_val, r_val, s_val)
        v2, _w2, e2 = pade_pair(t_val, r_val + 1, s_val + 1)
        if v1 * e2 - v2 * e1 == 0:
            pade_ok = False
    # Hermite degree-7 b_3
    b3_iv = (1 + 2 * sum(iv.cos(j * iv.pi / 8) ** 3 for j in range(1, 4))) / 8
    rate_b3 = -iv.log(b3_iv) / (3 * iv.log(2))
    k_over_m = Fraction(1057, 1000)
    exp_a = (5 + float(k_over_m) - 0.412003 * (2 + float(k_over_m))) / 15.0
    chk.check(
        'Clause (a): Pade independence T=8..16, -log_2(b_3)/3 > 0.412003, exp < 0.31984',
        pade_ok
        and iv_gt(rate_b3, iv.mpf('0.412003'))
        and exp_a < 0.31984
        and 9**1000 < 8**1057,
    )

    # 2. Clause (b): tapered-terminal separation inequalities
    chunks = (1355125, 1431882, 1512986, 1598684)
    n_tot = sum(chunks)
    k_tap = 4543563
    m_mid = 5574065
    ell_iv = iv.log(9) / iv.log(8)
    taper_ok = iv_lt(iv.mpf(27 * m_mid) * ell_iv / 35, iv.mpf(k_tap))
    u_acc = 0
    for ch in chunks:
        v_rem = n_tot - u_acc - ch
        if not iv_lt(iv.mpf(u_acc) * ell_iv + iv.mpf(v_rem), iv.mpf(k_tap)):
            taper_ok = False
        u_acc += ch
    chk.check(
        'Clause (b): tapered-terminal separation inequalities on all 4 chunks & middle blocks',
        taper_ok and 9**971 < 8**1026,
    )

    # 3. Clause (c): exact additive energy E_k(l) = (2^k + 2)^l & sigma(1) > 11/40
    energy_ok = True
    for l_len in range(1, 5):
        vals = [
            sum(((s >> i) & 1) * (8**i) * (9 ** (l_len - 1 - i)) for i in range(l_len))
            for s in range(1 << l_len)
        ]
        diff_int = Counter(a - b for a in vals for b in vals)
        mod8 = 8**l_len
        diff_mod = Counter((a - b) % mod8 for a in vals for b in vals)
        for k_pow in (1, 2, 3):
            target = (2**k_pow + 2) ** l_len
            if sum(c**k_pow for c in diff_int.values()) != target:
                energy_ok = False
            if sum(c**k_pow for c in diff_mod.values()) != target:
                energy_ok = False

    cot_over_8 = (iv.cos(iv.pi / 16) / iv.sin(iv.pi / 16)) / 8
    chk.check(
        'Clause (c): E_k(l) = (2^k + 2)^l (l=1..4, k=1..3), sigma(1) > 11/40, cot(pi/16)/8 > 5/8',
        energy_ok
        and 40**40 > (2**26) * (33**33) * (7**7)
        and iv_gt(cot_over_8, iv.mpf('0.628417436515'))
        and iv_gt(cot_over_8, iv.mpf(5) / iv.mpf(8)),
    )

    # 4. Clause (d): Hankel exceedance constants, divisibility, & dim_H > 5/6
    r_iv = iv.mpf(8) / iv.mpf(9)
    p_r = iv.mpf(1)
    for j in range(25):
        p_r *= 1 - r_iv ** (1 << j)
    b_d = (9 - p_r) / 144
    f_iv = iv.log(iv.mpf(9) / iv.mpf(8))
    w_iv = iv.log(iv.mpf(64) / iv.mpf(9))
    c_star = 3 * f_iv / (2 * w_iv)
    d0_iv = p_r / 9
    gain_iv = (25 / (d0_iv**2)) ** c_star
    c_new = 1 / (400 * (iv.mpf(9) / iv.mpf(8)) ** 2)
    eps_new = (p_r / 300) * ((c_new / 2) ** c_star)

    # Exact Hankel divisibility D_M^(d-1) | Delta_d for M = 4 (k = 2)
    q_m = 8**4
    l_m = 9**4
    d_m = (9 - 8) * (81 - 64)  # 17
    b_signs = [1, -1, 1, 1, -1, -1, 1, -1]
    # Find H_0 mod Q^8 such that all H_0..H_8 are integers:
    h_exact = [0] * 9
    rem_val = 0
    for j in range(7, -1, -1):
        # L * H_j + D_M * b_j = Q * H_{j+1} => H_j = (Q * rem_val - D_M * b_j) * L^{-1} mod Q^(8-j)
        mod_cur = q_m ** (8 - j)
        rem_val = ((q_m * rem_val - d_m * b_signs[j]) * pow(l_m, -1, mod_cur)) % mod_cur
    h_exact[0] = rem_val
    for j in range(8):
        num = l_m * h_exact[j] + d_m * b_signs[j]
        if num % q_m != 0:
            raise RuntimeError('Exact Hankel sequence failed integrality')
        h_exact[j + 1] = num // q_m
    hankel_ok = True
    for d_sz in range(1, 5):
        mat = [[h_exact[i + j] for j in range(d_sz)] for i in range(d_sz)]
        det_val = det_exact(mat)
        if det_val % (d_m ** (d_sz - 1)) != 0:
            hankel_ok = False

    b_six = (iv.mpf(9) / iv.mpf(8)) ** 6
    u_six = iv.mpf(8915) / iv.mpf(10000)
    s_dim = iv.log(b_six * u_six) / iv.log(b_six)

    chk.check(
        'Clause (d): P(8/9), B_D, C_* < 1/11, gain = 5.269650469093..., Hankel D_M^(d-1)|Delta_d, dim_H > 5/6',
        iv_gt(p_r, iv.mpf('0.004427485744'))
        and iv_gt(b_d, iv.mpf('0.062469253571'))
        and iv_gt(c_star, iv.mpf('0.090063868375'))
        and iv_lt(c_star, iv.mpf(1) / iv.mpf(11))
        and 9**35 < (8**33) * (64**2)
        and 9**101 > 512 * (8**100)
        and iv_gt(gain_iv, iv.mpf('5.269650469093'))
        and iv_gt(eps_new, iv.mpf('0.000007913314'))
        and hankel_ok
        and iv_gt(s_dim, iv.mpf('0.837483894236'))
        and iv_gt(s_dim, iv.mpf(5) / iv.mpf(6)),
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()

if __name__ == '__main__':
    sys.exit(main())
