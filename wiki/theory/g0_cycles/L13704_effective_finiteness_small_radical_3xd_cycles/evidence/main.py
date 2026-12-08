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

from tools import Checker, evidence_parser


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

    b_val = math.log2(1.5)
    alpha_val = math.log2(3.0)
    q_val = 1.0 + 2.0 * b_val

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
    k_crit = 14.3 / (0.25 * math.log(2.0))
    mx_analytic = 14.3 * math.log2(k_crit) - 0.25 * k_crit
    peak_samples_ok = all(
        14.3 * math.log2(k_v) - 0.25 * k_v <= 70.42
        for k_v in (1, 2, 10, 82, 83, 100, 1000, 10**6)
    )
    c_m1_slope = (1.0 + alpha_val) * (4.0 / 3.0)
    c_m1_const = (1.0 + alpha_val) * (77.87 * 4.0 / 3.0)
    n1_ok = True
    for theta in (0.0, 0.25, 0.5, 0.75, 0.9, 0.99):
        n_abc = math.ceil(7.0 / (1.0 - theta))
        eps = 1.0 / (n_abc + 1)
        if (eps / (1.0 + eps)) * 3.45 >= (1.0 - theta) / 2.0:
            n1_ok = False
    chk.check(
        'Clause (a): 70.4134... < 70.42, slope < 3.45, const < 269, n_1(theta) clearance, n_1(1/2) = 14',
        70.4134 < mx_analytic < 70.4135
        and peak_samples_ok
        and 3.446 < c_m1_slope < 3.45
        and 268.3 < c_m1_const < 269.0
        and n1_ok
        and math.ceil(7.0 / 0.5) == 14
        and 12 * 14 + 90 == 258,
    )

    # 3. Clause (b): general fixed-m slope & eps_{2m, 2} identities
    c_k_d = 2.0 * (q_val**1.5) / b_val
    gen_ok = 14.3 + b_val < 15.0 and 10.92 < c_k_d < 10.94
    for m_val in (1, 2, 5, 10, 50):
        alpha_m = (1.0 + 15.0 * m_val) * c_k_d + m_val
        inv_eps = 2 * m_val + 2 + 2 * (2 * m_val + 1) * b_val
        eps_r2 = 1.0 / inv_eps
        lhs_ratio = (1.0 + 2 * m_val * eps_r2) / (
            1.0 - (1.0 + (2 * m_val + 1) * b_val) * eps_r2
        )
        if not (alpha_m < 166.0 * m_val + 11.0 and abs(lhs_ratio - 2.0) < 1e-12):
            gen_ok = False
        for theta in (0.0, 0.5, 0.9):
            s_lin = alpha_m + theta * 100.0
            n_abc = math.ceil(2.0 * s_lin / (1.0 - theta))
            eps_abc = 1.0 / (n_abc + 1)
            if (eps_abc / (1.0 + eps_abc)) * s_lin >= (1.0 - theta) / 2.0:
                gen_ok = False
    chk.check(
        'Clause (b): general fixed-m slope bounds, eps_{2m, 2} identity, and n_m(theta) clearance',
        gen_ok,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
