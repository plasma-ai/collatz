#!/usr/bin/env python3
"""Verification suite for L13683: H1 Single-Window Collapse & Zero Exp Growth.

Verifies:
  1. Sharp constants lambda_* = 1/(1 - 3*alpha/5) = 20.398796... and height
     ratio alpha + (alpha - 1)*lambda_* = 13.517493... < 14.
  2. Real-orbit L13493 prefix sums P_i, v_2(P_i) = S_i, summation by parts,
     and exact 2-adic hop collapse K_{i*} <= v_2(y_{i*} - y_{i*+1}).
  3. Sharp margins eta(100) > 1/100 and eta(21) > 1/1500 (ceil(1/eta(21)) = 1426).
  4. 3x - 1 cycle {5, 7, 10} negative control and k = 10 dimension barrier.
"""

from __future__ import annotations

import math
import sys

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256


def single_bound_log2_exponent(r: int, r_forms: int, deg: int, n_prec: int) -> float:
    """Return float log2(log2(B(r, r_forms, deg, n_prec)))."""
    base = 16 * (r + r_forms + 1)
    pwr = 3 * r + 70
    prod = (deg + 1) * (n_prec + 1)
    lg = (prod.bit_length() - 1) + 1
    return (
        pwr * math.log2(base)
        + 7.0 * math.log2(deg + 1)
        + 6.0 * math.log2(n_prec + 1)
        + 7.0 * math.log2(lg)
    )


def v2(val: int) -> int:
    """Return 2-adic valuation of nonzero integer val."""
    x_val = abs(val)
    return (x_val & -x_val).bit_length() - 1


def shortcut_t(x_val: int) -> int:
    """Apply one shortcut Collatz step."""
    return x_val // 2 if x_val % 2 == 0 else (3 * x_val + 1) // 2


def harvest_anchors(seed: int, steps: int) -> list[tuple[int, int, int, int]]:
    """Return (time, x_c, depth d, odd bank m) for anchors on T-orbit."""
    orbit = [seed]
    for _ in range(steps):
        orbit.append(shortcut_t(orbit[-1]))
    anchors: list[tuple[int, int, int, int]] = []
    for t_idx in range(steps):
        if orbit[t_idx] % 2 == 1 and (t_idx == 0 or orbit[t_idx - 1] % 2 == 0):
            y_val = orbit[t_idx] + 1
            d_val = v2(y_val)
            anchors.append((t_idx, orbit[t_idx], d_val, y_val >> d_val))
    return anchors


def main(argv: list[str] | None = None) -> int:
    """Run the L13683 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13683: H1 single-window hop collapse and zero exponential growth.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    print(f'L13683 checks [{"quick" if quick else "full"}]')

    # 1. Sharp constants lambda_* and height ratio in 256-bit flint.arb
    alpha_arb = arb(3).log() / arb(2).log()
    lambda_star = arb(1) / (1 - (3 * alpha_arb) / 5)
    height_ratio_star = alpha_arb + (alpha_arb - 1) * lambda_star
    chk.check(
        f'Sharp constants (256-bit arb) lambda_*={float(lambda_star):.6f}, height_ratio*={float(height_ratio_star):.6f} < 14',
        bool(arb('20.398796') < lambda_star)
        and bool(lambda_star < arb('20.398797'))
        and bool(arb('13.517493') < height_ratio_star)
        and bool(height_ratio_star < arb('13.517494')),
    )

    # 2. Real-orbit L13493 prefix sums, summation by parts, and 2-adic collapse
    seeds = (27, 703) if quick else (27, 703, 26623, (1 << 25) - 1)
    sbp_ok = True
    windows_checked = 0
    for seed in seeds:
        anc = harvest_anchors(seed, 300)
        for k_val in (2, 3, 4):
            if len(anc) <= k_val:
                continue
            c_arr = [anc[i][0] for i in range(k_val + 1)]
            d_arr = [anc[i][2] for i in range(k_val + 1)]
            m_arr = [anc[i][3] for i in range(k_val + 1)]
            g_arr = [c_arr[i + 1] - (c_arr[i] + d_arr[i]) for i in range(k_val)]
            k_arr = [g_arr[i] + d_arr[i + 1] for i in range(k_val)]
            d_hop = [d_arr[i] for i in range(k_val)]
            s_pref = [0]
            for val in k_arr:
                s_pref.append(s_pref[-1] + val)
            d_ge = [sum(d_hop[i:]) for i in range(k_val + 1)]
            d_gt = [sum(d_hop[i + 1 :]) for i in range(k_val)]
            a_toll = [
                (1 << k_arr[i]) * m_arr[i + 1] - (3 ** d_hop[i]) * m_arr[i]
                for i in range(k_val)
            ]
            if any(a_val <= 0 or a_val % 2 == 0 for a_val in a_toll):
                sbp_ok = False
                continue
            z_vec = [(3 ** d_ge[0]) * m_arr[0]] + [
                (1 << s_pref[i]) * (3 ** d_gt[i]) * a_toll[i] for i in range(k_val)
            ]
            p_vec = [sum(z_vec[: i + 1]) for i in range(k_val + 1)]
            for i in range(k_val + 1):
                if (
                    p_vec[i] != (1 << s_pref[i]) * (3 ** d_ge[i]) * m_arr[i]
                    or v2(p_vec[i]) != s_pref[i]
                ):
                    sbp_ok = False
            for y_vec in (
                [1, -2, 3, -5, 7][: k_val + 1],
                [4, 4, -1, 2, 0][: k_val + 1],
            ):
                dot = sum(y_vec[j] * z_vec[j] for j in range(k_val + 1))
                sbp = (
                    sum((y_vec[i] - y_vec[i + 1]) * p_vec[i] for i in range(k_val))
                    + y_vec[k_val] * p_vec[k_val]
                )
                if dot != sbp:
                    sbp_ok = False
            for y_raw, want_istar in (
                ([z_vec[1], -z_vec[0]] + [0] * (k_val - 1), 0),
                ([z_vec[2], z_vec[2], -(z_vec[0] + z_vec[1])] + [0] * (k_val - 2), 1),
            ):
                g_y = math.gcd(*y_raw)
                y_orth = [val // g_y for val in y_raw]
                if sum(y_orth[j] * z_vec[j] for j in range(k_val + 1)) != 0:
                    sbp_ok = False
                i_star = min(i for i in range(k_val) if y_orth[i] != y_orth[i + 1])
                if (
                    i_star != want_istar
                    or v2(y_orth[i_star] - y_orth[i_star + 1]) < k_arr[i_star]
                ):
                    sbp_ok = False
            windows_checked += 1
    chk.check(
        f'Exact L13493 prefix sums, summation by parts, and K_{{i*}} <= v_2(y_{{i*}} - y_{{i*+1}}) at i*=0,1 ({windows_checked} windows)',
        sbp_ok and windows_checked >= 6,
    )

    # 3. Margins at lambda = 100 and lambda = 21 in 256-bit flint.arb
    eta_100 = (1 - (3 * alpha_arb) / 5 - arb(1) / 100) / 2
    eta_21 = (1 - (3 * alpha_arb) / 5 - arb(1) / 21) / 2
    inv_eta_21 = arb(1) / eta_21
    chk.check(
        f'Margins (256-bit arb) eta(100)={float(eta_100):.6f} > 1/100 and eta(21)={float(eta_21):.7f} > 1/1500 (ceil=1426)',
        bool(eta_100 > arb(1) / 100)
        and bool(eta_21 > arb(1) / 1500)
        and bool(arb(1425) < inv_eta_21)
        and bool(inv_eta_21 < arb(1426)),
    )

    # 4. 3x - 1 negative control & k = 10 double-exponential dimension barrier
    def t_minus(val: int) -> int:
        return val // 2 if val % 2 == 0 else (3 * val - 1) // 2

    cyc = [5, t_minus(5), t_minus(t_minus(5))]
    log2_e_k10 = single_bound_log2_exponent(11, 12, 1, 99)
    chk.check(
        f'Negative control 3x - 1 cycle {{5,7,10}} & k=10 dimension barrier (lgB={log2_e_k10:.2f} > 950)',
        cyc == [5, 7, 10]
        and t_minus(10) == 5
        and max(v2(val - 1) for val in (5, 7)) <= 2
        and log2_e_k10 > 950.0,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
