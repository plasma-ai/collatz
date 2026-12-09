#!/usr/bin/env python3
"""Verification suite for L13704: Effective finiteness of small-radical 3x + d cycles.

Verifies:
  1. Clause (c) & prerequisites: gcd(d, 6) = 1, d | (2^n - 3^K), and exact
     T_d-cycle closure on d = 2^n - 3, reduced d = 2^(2K) - 3^K, and T_5 cycles.
  2. Clause (a): m = 1 L328-only peak 70.4134... < 70.42, slope 3.45, constant
     269, n_1(theta) clearance, and theta = 1/2 -> n_1 = 14 (tower(3, 258)).
  3. Clause (b): general fixed-m linear slope inequalities, exact eps_{2m, 2}
     identity, and n_m(theta) clearance across m and theta.
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256
LN2 = arb(2).log()


def log2_arb(val: arb) -> arb:
    """Return certified base-2 logarithm of positive ball val."""
    return val.log() / LN2


def ceil_arb(val: arb) -> int:
    """Return certified ceiling of ball val, raising if val straddles an integer."""
    res = val.ceil().unique_fmpz()
    if res is None:
        msg = f'ambiguous integer ceiling for {val}'
        raise ValueError(msg)
    return int(res)


def td_step(x_val: int, d_val: int) -> int:
    """Apply one shortcut 3x + d step."""
    return x_val // 2 if x_val % 2 == 0 else (3 * x_val + d_val) // 2


def main(argv: list[str] | None = None) -> int:
    """Run the L13704 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13704: Effective finiteness of primitive m-circuit 3x + d cycles over rad(d) <= d^theta.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    print(f'L13704 checks [{"quick" if quick else "full"}]')

    b_val = log2_arb(arb(3) / 2)
    alpha_val = log2_arb(arb(3))
    q_val = 1 + 2 * b_val

    # 1. Clause (c) sharpness family d = 2^n - 3 & primitive T_d-cycle divisibility
    n_upper = 15 if quick else 25
    fam1_ok = True
    for n_per in range(3, n_upper):
        d_val = (1 << n_per) - 3
        x_cur = 1
        for _ in range(n_per):
            x_cur = td_step(x_cur, d_val)
        if not (
            d_val % 2 == 1
            and d_val % 3 != 0
            and x_cur == 1
            and math.gcd(1, d_val) == 1
            and ((1 << n_per) - 3) % d_val == 0
        ):
            fam1_ok = False
    fam2_ks = (2, 3, 5, 7) if quick else (2, 3, 5, 7, 11, 13)
    fam2_ok = True
    for k_val in fam2_ks:
        d_raw = (1 << (2 * k_val)) - (3**k_val)
        y0_raw = (3**k_val) - (1 << k_val)
        g_val = math.gcd(y0_raw, d_raw)
        d_prim = d_raw // g_val
        y0_prim = y0_raw // g_val
        x_cur = y0_prim
        odd_cnt = 0
        for _ in range(2 * k_val):
            if x_cur % 2 == 1:
                odd_cnt += 1
            x_cur = td_step(x_cur, d_prim)
        if not (
            d_prim % 2 == 1
            and d_prim % 3 != 0
            and ((1 << (2 * k_val)) - (3**k_val)) % d_prim == 0
            and x_cur == y0_prim
            and odd_cnt == k_val
        ):
            fam2_ok = False
    t5_ok = True
    for y0_t5 in (19, 23):
        x_cur = y0_t5
        odd_cnt = 0
        for _ in range(5):
            if x_cur % 2 == 1:
                odd_cnt += 1
            x_cur = td_step(x_cur, 5)
        if not (
            x_cur == y0_t5
            and odd_cnt == 3
            and math.gcd(y0_t5, 5) == 1
            and ((1 << 5) - (3**3)) % 5 == 0
        ):
            t5_ok = False
    chk.check(
        f'Clause (c) & prerequisites: d=2^n-3 (n < {n_upper}), reduced 2^(2K)-3^K, and T_5 cycles',
        fam1_ok and fam2_ok and t5_ok,
    )

    # 2. Clause (a): m = 1 L328-only n-bound & n_1(theta) clearance
    k_crit = (arb(143) / 10) / ((arb(1) / 4) * LN2)
    mx_analytic = (arb(143) / 10) * log2_arb(k_crit) - k_crit / 4
    peak_samples_ok = all(
        bool((arb(143) / 10) * log2_arb(arb(k_v)) - arb(k_v) / 4 <= arb(7042) / 100)
        for k_v in (1, 2, 10, 82, 83, 100, 1000, 10**6)
    )
    c_m1_slope = (1 + alpha_val) * (arb(4) / 3)
    c_m1_const = (1 + alpha_val) * ((arb(7787) / 100) * (arb(4) / 3))
    n1_ok = True
    for theta in (
        Fraction(0),
        Fraction(1, 4),
        Fraction(1, 2),
        Fraction(3, 4),
        Fraction(9, 10),
        Fraction(99, 100),
    ):
        n_abc = math.ceil(7 / (1 - theta))
        eps = Fraction(1, n_abc + 1)
        if (eps / (1 + eps)) * Fraction(345, 100) >= (1 - theta) / 2:
            n1_ok = False
    chk.check(
        'Clause (a): 70.4134... < 70.42, slope < 3.45, const < 269, n_1(theta) clearance, n_1(1/2) = 14',
        bool(arb(704134) / 10**4 < mx_analytic)
        and bool(mx_analytic < arb(704135) / 10**4)
        and peak_samples_ok
        and bool(arb(3446) / 1000 < c_m1_slope)
        and bool(c_m1_slope < arb(345) / 100)
        and bool(arb(2683) / 10 < c_m1_const)
        and bool(c_m1_const < 269)
        and n1_ok
        and math.ceil(Fraction(7, 1) / Fraction(1, 2)) == 14
        and 12 * 14 + 90 == 258,
    )

    # 3. Clause (b): general fixed-m slope & eps_{2m, 2} identities
    c_k_d = 2 * (q_val ** (arb(3) / 2)) / b_val
    gen_ok = (
        bool(arb(143) / 10 + b_val < 15)
        and bool(arb(1092) / 100 < c_k_d)
        and bool(c_k_d < arb(1094) / 100)
    )
    tol_arb = arb(1) / 10**50
    for m_val in (1, 2, 5, 10, 50):
        alpha_m = (1 + 15 * m_val) * c_k_d + m_val
        inv_eps = 2 * m_val + 2 + 2 * (2 * m_val + 1) * b_val
        eps_r2 = 1 / inv_eps
        lhs_ratio = (1 + 2 * m_val * eps_r2) / (
            1 - (1 + (2 * m_val + 1) * b_val) * eps_r2
        )
        if not (
            bool(alpha_m < 166 * m_val + 11)
            and lhs_ratio.overlaps(arb(2))
            and bool(abs(lhs_ratio - 2) < tol_arb)
        ):
            gen_ok = False
        for theta_fr in (Fraction(0), Fraction(1, 2), Fraction(9, 10)):
            theta = arb(theta_fr.numerator) / theta_fr.denominator
            s_lin = alpha_m + theta * 100
            n_abc = ceil_arb(2 * s_lin / (1 - theta))
            eps_abc = arb(1) / (n_abc + 1)
            if not bool((eps_abc / (1 + eps_abc)) * s_lin < (1 - theta) / 2):
                gen_ok = False
    chk.check(
        'Clause (b): general fixed-m slope bounds, eps_{2m, 2} identity, and n_m(theta) clearance',
        gen_ok,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
