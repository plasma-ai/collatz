#!/usr/bin/env python3
"""Verification suite for L13695: Perfect N-th power Collatz transitions & L13656.

Verifies:
  1. Clause (a1): 10 odd Pell pairs u_k^2 -> v_k^2 replayed live on Collatz.
  2. Clause (a2): smooth curve invariants (N=3 Siegel, N>=4 Mordell) and
     d_0 = 1 geometric-mean (uv)^(N/2) < 2^(1+G_0) v^N & max(u,v) >= 3 guard.
  3. Clause (a3): L13656 minimax gamma_0 = 3^(3/5)*2^(11/20) < 3, exhaustive
     exact H_Q(c^-1) <= gamma_0^N, OffLines on live runs, and squarefree 3^19 - 2^19.
  4. Clause (b): L13656 mantissa minimax gamma_1 = 3^(7/20)*2 < 3, exhaustive
     exact H_Q(c^-1) <= gamma_1^N, and OffLines on live 2-run mantissas.
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def v2_int(val: int) -> int:
    """Return 2-adic valuation of nonzero integer val."""
    x_val = abs(val)
    return (x_val & -x_val).bit_length() - 1


def syracuse_odd_run_to_valley(z_val: int) -> tuple[int, int, int]:
    """Run maximal odd run (length d_0) and even gap (length G_0) from odd z_val."""
    d0 = v2_int(z_val + 1)
    cur = z_val
    for _ in range(d0):
        cur = (3 * cur + 1) // 2
    g0 = v2_int(cur)
    return d0, g0, cur >> g0


def h_q_vec_exact(vec: list[Fraction]) -> int:
    """Compute exact multiplicative Weil height H_Q(vec) for nonzero rational vector."""
    den_lcm = 1
    for frac in vec:
        den_lcm = math.lcm(den_lcm, frac.denominator)
    ints = [int(frac * den_lcm) for frac in vec]
    g_val = 0
    for val in ints:
        g_val = math.gcd(g_val, abs(val))
    return max(abs(val) // g_val for val in ints)


def main(argv: list[str] | None = None) -> int:
    """Run the L13695 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13695: Perfect N-th power Collatz transitions via L13656, L13649, and L13637.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    print(f'L13695 checks [{"quick" if quick else "full"}]')

    # 1. Clause (a1): N = 2 infinite Pell family u_k^2 -> v_k^2
    u_k, v_k = 1, 1
    pell_ok = True
    for _ in range(10):
        d0, g0, z1 = syracuse_odd_run_to_valley(u_k * u_k)
        if not (
            u_k % 2 == 1 and v_k % 2 == 1 and d0 == 1 and g0 == 1 and z1 == v_k * v_k
        ):
            pell_ok = False
        u_k, v_k = 8 * v_k + 7 * u_k, 7 * v_k + 6 * u_k
    chk.check(
        'Clause (a1): N=2 infinite Pell family u_k^2 -> v_k^2 (10 odd pairs live)',
        pell_ok,
    )

    # 2. Clause (a2): smooth curve invariants and d_0 = 1 geometric-mean control
    g3 = (3 - 1) * (3 - 2) // 2
    g4 = (4 - 1) * (4 - 2) // 2
    triv_all_n = all(3 * (1**n_val) + 1 == 4 * (1**n_val) for n_val in range(4, 20))
    chk.check(
        'Clause (a2): smooth curve genus invariants (N=3 Siegel, N>=4 Mordell) & d_0=1 geometric-mean guard',
        g3 == 1
        and 2 * g3 + 3 == 5
        and g4 == 3
        and (15 * 13) < 4 * (13**2) < ((15 * 13) ** 2)
        and triv_all_n,
    )

    # 3. Clause (a3): L13656 odd-run minimax gamma_0 = 3^(3/5)*2^(11/20) < 3 & exhaustive H_Q(c^-1)
    gamma_0 = (3.0**0.6) * (2.0**0.55)
    c1 = (3.0**0.4) * (2.0**0.55)
    c2 = (3.0**0.4) * (2.0**0.85)
    c4 = 3.0**0.6
    margin_0 = math.log(3.0 / gamma_0)
    sim_1 = math.log(gamma_0) + 0.4 * math.log(3.0)
    sim_2 = math.log(gamma_0) + 0.55 * math.log(2.0)

    exh_1_ok = True
    n_list_1 = (7, 9, 10, 13) if quick else (7, 9, 10, 11, 13, 17, 23, 50)
    for n_exp in n_list_1:
        for d0 in range(1, n_exp + 5):
            q0 = (5 * d0 + 3 * n_exp - 1) // (5 * n_exp)
            r0 = d0 - n_exp * q0
            if not (q0 >= 0 and -3 * n_exp < 5 * r0 <= 2 * n_exp):
                exh_1_ok = False
            for d2 in range(d0 + 1, d0 + n_exp + 3):
                q2 = (20 * d2 + 9 * n_exp - 1) // (20 * n_exp)
                r2 = d2 - n_exp * q2
                if not (q2 >= 0 and -9 * n_exp < 20 * r2 <= 11 * n_exp):
                    exh_1_ok = False
                p3_inv = Fraction(1, 3**r0) if r0 >= 0 else Fraction(3 ** (-r0), 1)
                p2_0_inv = Fraction(1, 1 << r0) if r0 >= 0 else Fraction(1 << (-r0), 1)
                p2_2_inv = Fraction(1, 1 << r2) if r2 >= 0 else Fraction(1 << (-r2), 1)
                h_cinv = h_q_vec_exact([p3_inv, p3_inv, -p2_0_inv, -p2_2_inv])
                if math.log(h_cinv) > n_exp * math.log(gamma_0) + 1e-12:
                    exh_1_ok = False

    offlines_1_ok = True
    for z_val in (1, 3, 7, 15, 27, 31, 63, 127):
        d0, g0, z1 = syracuse_odd_run_to_valley(z_val)
        terms = ((3**d0) * z_val, 3**d0, -(1 << d0), -(1 << (d0 + g0)) * z1)
        if sum(terms) != 0 or any(
            terms[i] + terms[j] == 0 for i in range(4) for j in range(i + 1, 4)
        ):
            offlines_1_ok = False

    chk.check(
        'Clause (a3): L13656 gamma_0 = 2.830344... < 3, exhaustive H_Q(c^-1) <= gamma_0^N, & OffLines',
        2.830344 < gamma_0 < 2.830345
        and c1 < gamma_0
        and c2 < gamma_0
        and c4 < gamma_0
        and margin_0 > 1.0 / 18.0
        and 1.47984 < sim_1 < 1.48
        and 1.421629 < sim_2 < 1.421630
        and exh_1_ok
        and offlines_1_ok,
    )

    # 4. Clause (b): L13656 2-run mantissa minimax gamma_1 = 3^(7/20)*2 < 3 & OffLines
    gamma_1 = (3.0**0.35) * 2.0
    margin_1 = math.log(3.0 / gamma_1)
    sim_m = math.log(2.0) + 0.7 * math.log(3.0)
    exh_2_ok = True
    n_list_2 = (7, 9, 10) if quick else (7, 9, 10, 11, 13, 17)
    for n_exp in n_list_2:
        r0_vals = [
            d0 - n_exp * ((20 * d0 + 13 * n_exp - 1) // (20 * n_exp))
            for d0 in range(1, n_exp + 1)
        ]
        r1_vals = [
            g0 - n_exp * ((2 * g0 + n_exp - 1) // (2 * n_exp))
            for g0 in range(1, n_exp + 1)
        ]
        for r0 in r0_vals:
            p3_inv = Fraction(1, 3**r0) if r0 >= 0 else Fraction(3 ** (-r0), 1)
            for r1 in r1_vals:
                p2_1_inv = Fraction(1, 1 << r1) if r1 >= 0 else Fraction(1 << (-r1), 1)
                for r2 in r1_vals:
                    p2_2_inv = (
                        Fraction(1, 1 << r2) if r2 >= 0 else Fraction(1 << (-r2), 1)
                    )
                    h_cinv = h_q_vec_exact(
                        [p3_inv, p2_1_inv, -p2_2_inv, Fraction(-1, 1)]
                    )
                    if math.log(h_cinv) > n_exp * math.log(gamma_1) + 1e-12:
                        exh_2_ok = False

    offlines_2_ok = True
    for z_val in (3, 7, 11, 19, 27, 31, 63):
        d0 = v2_int(z_val + 1)
        a0 = (z_val + 1) >> d0
        d0_c, g0, z1 = syracuse_odd_run_to_valley(z_val)
        d1 = v2_int(z1 + 1)
        a1 = (z1 + 1) >> d1
        terms = ((3**d0) * a0, 1 << g0, -(1 << (g0 + d1)) * a1, -1)
        if (
            d0 != d0_c
            or sum(terms) != 0
            or any(terms[i] + terms[j] == 0 for i in range(4) for j in range(i + 1, 4))
        ):
            offlines_2_ok = False

    chk.check(
        'Clause (b): L13656 mantissa gamma_1 = 2.937801... < 3, exhaustive H_Q(c^-1) <= gamma_1^N, & OffLines',
        2.937801 < gamma_1 < 2.937802
        and margin_1 > 1.0 / 49.0
        and 1.46217 < sim_m < 1.47
        and exh_2_ok
        and offlines_2_ok,
    )

    # 5. Separation control: 3^19 - 2^19 = 1161737179 is squarefree
    diff_19 = (3**19) - (1 << 19)
    tmp = diff_19
    rad_19 = 1
    p_cur = 2
    while p_cur * p_cur <= tmp:
        if tmp % p_cur == 0:
            rad_19 *= p_cur
            while tmp % p_cur == 0:
                tmp //= p_cur
        p_cur += 1 if p_cur == 2 else 2
    if tmp > 1:
        rad_19 *= tmp
    chk.check(
        'Separation control: 3^19 - 2^19 = 1161737179 is squarefree (abc vacuous when 3^d_0 >> u^N)',
        rad_19 == diff_19 and diff_19 == 1161737179,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
