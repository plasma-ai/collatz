#!/usr/bin/env python3
"""Exact integer, Fraction, and 133-bit flint.arb verification for L13622.

Verifies:
  1. All 81 exact integer Lyapunov checks for f_81 mod 81 and eta_81 > 812/10000.
  2. Closed-form geometric sums W(6002/10000) < 1 and W_exit(8556/10000) < 1
     at u = 64, and exact Fraction 3-case balance for thin-set 9764/10000
     (< 42/43) and density error 9769/10000 (< 43/44).
  3. Finite-segment occupation induction coefficient 10.487060... < 12.
  4. Certified p_64 enclosure, exact (p=3, r=2, a=535) witness simulation
     all the way to 1, and (in full mode) exact x <= 131072 enumeration
     ([601, 33, 1] and literal signed sums B_(2,7), B_(3,7)).
"""

from __future__ import annotations

import sys
import time
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.dps = 40  # ~133-bit certified ball arithmetic

LN2 = arb(2).log()
ALPHA = arb(3).log() / LN2
P0 = arb(1) / ALPHA
ONE = arb(1)
TWO = arb(2)
HALF = ONE / TWO

F81: tuple[int, ...] = (
    1,
    56,
    168,
    1,
    51,
    150,
    1,
    18,
    153,
    1,
    445,
    69,
    1,
    446,
    52,
    1,
    8,
    157,
    1,
    52,
    1333,
    1,
    153,
    9,
    1,
    7,
    1336,
    1,
    151,
    55,
    1,
    23,
    24,
    1,
    3,
    25,
    1,
    155,
    156,
    1,
    1000,
    20,
    1,
    50,
    459,
    1,
    23,
    200,
    1,
    53,
    19,
    1,
    3,
    156,
    1,
    19,
    453,
    1,
    9,
    53,
    1,
    7,
    69,
    1,
    67,
    68,
    1,
    52,
    8,
    1,
    18,
    1335,
    1,
    23,
    463,
    1,
    445,
    9,
    1,
    3,
    3000,
)


def h2_arb(x: arb) -> arb:
    """Return binary entropy H_2(x) in certified flint.arb arithmetic."""
    return -(x * x.log() + (ONE - x) * (ONE - x).log()) / LN2


def v2_int(n: int) -> int:
    """Return the 2-adic valuation of a positive integer."""
    return (n & -n).bit_length() - 1


def w_piece_arb(lam: arb, u: int) -> arb:
    """Return the exact closed-form geometric piece sum W(lam) at clearance u."""
    ratio = TWO ** (arb(3) - arb(5) * lam)
    if not (ratio < ONE):
        raise ValueError('Divergent piece sum ratio')
    tot = arb(0)
    for g0 in (1, 2, 3):
        d0 = (2 * g0 + u + 2) // 3
        tot += HALF * (TWO ** ((ONE - lam) * arb(g0) - lam * arb(d0))) / (ONE - ratio)
    return tot / (ONE - TWO ** (-lam))


def w_exit_arb(gam: arb, u: int) -> arb:
    """Return the exact closed-form exit-weighted sum W_exit(gam) at clearance u."""
    if not (gam > ALPHA - ONE):
        raise ValueError('Divergent initial-run sum')
    ratio = TWO ** (arb(3) + TWO * (ALPHA - ONE) - arb(5) * gam)
    if not (ratio < ONE):
        raise ValueError('Divergent exit sum ratio')
    tot = arb(0)
    for g0 in (1, 2, 3):
        d0 = (2 * g0 + u + 2) // 3
        tot += (
            (ONE / arb(4))
            * (TWO ** ((ONE - gam) * arb(g0) + (ALPHA - ONE - gam) * arb(d0)))
            / (ONE - ratio)
        )
    return tot / (ONE - TWO ** (ALPHA - ONE - gam))


def s_bound_arb(v: int) -> arb:
    """Return the union-bound upper envelope S_v for fair-letter exit law p_v."""
    q_i, rem = divmod(v, 3)
    c_num = (arb(11) / arb(12), arb(5) / arb(6), arb(13) / arb(24))[rem]
    return c_num * (TWO ** (-q_i))


def main(argv: list[str] | None = None) -> int:
    """Run the L13622 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13622: mod-81 Lyapunov vector, sharpened exponents, drift, and audit.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13622 checks [{"quick" if quick else "full"}, arb dps={ctx.dps}]')

    p_r, q_r = 3001, 1000
    lyap_ok = len(F81) == 81 and min(F81) == 1 and max(F81) == 3000
    for z in range(81):
        lhs = F81[(2 * z) % 81]
        if z % 3 == 2:
            base = ((2 * z - 1) // 3) % 27
            lhs += 3 * max(F81[base + 27 * j] for j in range(3))
        if q_r * lhs > p_r * F81[z]:
            lyap_ok = False
    eta_81 = arb(5) / arb(3) - (arb(p_r) / arb(q_r)).log() / LN2
    eta_lim = arb(5) / arb(3) - ALPHA
    chk.check(
        'All 81 integer Lyapunov checks mod 81 and eta_81 > 812/10000',
        lyap_ok
        and bool(arb('0.08122334') < eta_81 < arb('0.08122335'))
        and bool(arb('0.08170416') < eta_lim < arb('0.08170417'))
        and bool(arb(812) / arb(10000) < eta_81),
    )

    wp = w_piece_arb(arb(6002) / arb(10000), 64)
    we = w_exit_arb(arb(8556) / arb(10000), 64)
    c1 = Fraction(593, 10000)
    c2 = Fraction(9169, 10000)
    s1 = (1 - Fraction(6002, 10000)) * c1
    s2 = 1 - c1 - c2
    s3 = Fraction(812, 10000) * c2 - Fraction(8556, 10000) * c1
    delta_exact = min(s1, s2, s3)
    thin_target = Fraction(9764, 10000)
    dens_target = Fraction(9769, 10000)
    chk.check(
        'Exact geometric sums W(6002/10000) < 1, W_exit(8556/10000) < 1, and 3-case balance',
        bool(arb('0.77875379') < wp < arb('0.77875380'))
        and bool(arb('0.99493775') < we < arb('0.99493776'))
        and bool(wp < ONE)
        and bool(we < ONE)
        and delta_exact > Fraction(237, 10000)
        and 1 - delta_exact < thin_target < Fraction(42, 43)
        and 1 - delta_exact * dens_target < dens_target < Fraction(43, 44),
    )

    hp0 = h2_arb(P0)
    z_opt = P0 / (ONE - P0)
    coef_ind = (
        arb(12) * (arb(3) ** (-hp0)) + TWO * (z_opt**2) + arb(3) / (arb(8) ** hp0)
    )
    chk.check(
        'Finite-segment occupation A(U) <= 12 U^(H_2(p_0)) <= 12 U^(19/20)',
        bool(arb('0.9499555271') < hp0 < arb('0.9499555272'))
        and bool(hp0 < arb(19) / arb(20))
        and bool(z_opt * z_opt < arb(3))
        and bool(arb('10.487060') < coef_ind < arb('10.487061'))
        and bool(coef_ind < arb(12)),
    )

    vmax = 420
    p_lo = [arb(0)] * (vmax + 1)
    p_hi = [s_bound_arb(v) for v in range(vmax + 1)]
    for v in range(vmax - 10, 0, -1):
        rmax = (v + 1) // 3
        tail = TWO ** (-(rmax + 1))
        lo = HALF * p_lo[v + 2] + tail
        hi = HALF * p_hi[v + 2] + tail
        for r in range(1, rmax + 1):
            idx = v + 2 * (r + 1)
            wt = TWO ** (-(r + 1))
            lo += wt * (p_lo[idx] if idx <= vmax else arb(0))
            hi += wt * (p_hi[idx] if idx <= vmax else s_bound_arb(idx))
        p_lo[v] = lo
        p_hi[v] = hi
    scale15 = arb(10) ** 15
    tight_ok = all(bool(p_hi[v] - p_lo[v] < arb('1e-35')) for v in range(1, 81))
    chk.check(
        'Certified 10^15 p_64 in (397364298, 397364299) and width < 1e-35 on v = 1..80',
        tight_ok
        and bool(arb(397364298) < scale15 * p_lo[64])
        and bool(scale15 * p_hi[64] < arb(397364299)),
    )

    p_par, a_par = 3, 535
    g_par = 3 * a_par - 2 * p_par
    n_wit = (p_par + 1) + g_par + (2 * a_par - 1)
    rhs1 = (1 << g_par) * ((1 << (2 * a_par - 1)) - 1) + 1
    m1 = rhs1 // (3**p_par)
    rhs0 = (1 << (p_par + 1)) * m1 - 1
    m0 = rhs0 // (3**p_par)
    wit_ok = (
        n_wit == 2672
        and rhs1 % (3**p_par) == 0
        and m1 % 2 == 1
        and rhs0 % (3**p_par) == 0
        and m0 % 2 == 1
        and m0.bit_length() == 2663
    )
    v = (1 << p_par) * m0 - 1
    wit_ok = wit_ok and v2_int(v + 1) == 3
    for _ in range(3):
        v = (3 * v + 1) >> 1
    wit_ok = wit_ok and (v & 1) == 0
    v >>= 1
    wit_ok = wit_ok and v == (1 << p_par) * m1 - 1 and v2_int(v + 1) == 3
    for _ in range(3):
        v = (3 * v + 1) >> 1
    for _ in range(g_par):
        if (v & 1) != 0:
            wit_ok = False
        v >>= 1
    wit_ok = wit_ok and v == (1 << (2 * a_par - 1)) - 1
    for _ in range(2 * a_par - 1):
        if (v & 1) == 0:
            wit_ok = False
        v = (3 * v + 1) >> 1
    v_exit = 3 ** (2 * a_par - 1) - 1
    wit_ok = wit_ok and v == v_exit
    if (v & 1) != 0:
        wit_ok = False
    v >>= 1
    if (v & 1) == 0:
        wit_ok = False
    v = (3 * v + 1) >> 1
    if (v & 1) != 0:
        wit_ok = False
    v >>= 1
    wit_ok = wit_ok and v == (9**a_par - 1) // 8 and v2_int(v + 1) == 6

    cur = v_exit
    step = 0
    max_clr = -(10**9)
    arg_clr = -1
    while cur != 1:
        cur = (3 * cur + 1) >> 1 if (cur & 1) else (cur >> 1)
        step += 1
        sc = 3 * v2_int(cur + 1) - 2 * step
        if sc > max_clr:
            max_clr = sc
            arg_clr = step
    chk.check(
        f'Exact (p=3, r=2, a=535) witness: N=2672, m0=2663b, max next clr=12 at +3 (to 1 in {step} steps)',
        wit_ok and max_clr == 12 and arg_clr == 3,
    )

    if not quick:
        c13 = [0, 0, 0]
        b_lit = [arb(0), arb(0), arb(0)]
        s_exp = arb(101) / arb(100)
        p_ball = [p_lo[idx].union(p_hi[idx]) for idx in range(vmax + 1)]
        for x in range(1, 131072, 2):
            xs = [x]
            cur_x = x
            while cur_x != 1:
                cur_x = (3 * cur_x + 1) >> 1 if (cur_x & 1) else (cur_x >> 1)
                xs.append(cur_x)
            xs.extend([2, 1])
            length = len(xs)
            a_arr = [v2_int(val + 1) for val in xs]
            b_arr = [3 * a_arr[i] - 2 * i for i in range(length)]
            suf = [0] * length
            suf[-1] = b_arr[-1]
            for i in range(length - 2, -1, -1):
                suf[i] = max(b_arr[i], suf[i + 1])
            if b_arr[0] < suf[0]:
                continue
            anchors = [0]
            clrs: list[int] = []
            depths = [a_arr[0]]
            while True:
                c_idx = anchors[-1]
                e_idx = c_idx + a_arr[c_idx]
                if e_idx + 1 >= length:
                    break
                mx = suf[e_idx + 1]
                q_val = mx - b_arr[e_idx]
                if q_val <= 0:
                    break
                u_idx = e_idx + 1
                while b_arr[u_idx] != mx:
                    u_idx += 1
                anchors.append(u_idx)
                clrs.append(q_val)
                depths.append(a_arr[u_idx])
            for r in (1, 2, 3):
                if len(clrs) >= r and min(clrs[:r]) >= 13:
                    c13[r - 1] += 1
            if len(clrs) >= 1 and clrs[0] >= 7:
                wt = arb(x + 1) ** (-s_exp)
                for r in (1, 2):
                    in_r = len(clrs) >= r and min(clrs[:r]) >= 7
                    in_r1 = len(clrs) >= r + 1 and min(clrs[: r + 1]) >= 7
                    if in_r:
                        dr = depths[r]
                        pi_dr = (p_ball[7] - p_ball[5 * dr + 1]) / (
                            ONE - p_ball[5 * dr + 1]
                        )
                        b_lit[r] += wt * ((ONE if in_r1 else arb(0)) - pi_dr)

        b2_7 = b_lit[1] * (arb(10) ** 9)
        b3_7 = b_lit[2] * (arb(10) ** 9)
        chk.check(
            'Exact x <= 131072 audit: u = 13 counts [601, 33, 1] and literal B_(2,7), B_(3,7) signs',
            c13 == [601, 33, 1]
            and bool(arb('20287158.93') < b2_7 < arb('20287158.94'))
            and bool(arb('-6917603.26') < b3_7 < arb('-6917603.25')),
        )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
