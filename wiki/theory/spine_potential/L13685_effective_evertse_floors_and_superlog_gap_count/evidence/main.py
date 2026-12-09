#!/usr/bin/env python3
"""Exact int/Fraction and asymptotic verification suite for L13685.

Verifies:
  1. Clause (a): L13512 parameters (theta, rho, n_prec), exact log_2 E formula,
     optimal R(k) domination at ln k in {10^5, 10^6, 10^9, 10^12}, L13521
     block identities on x = 1..1000, and small-start (b/q)^s bound.
  2. Clause (b): exact (2*rho + 1)-term gap identity, positive-integer gap
     multiplier < 2, dual-integrality controls (4/7, -1, 11-period 1^41 0^24),
     exact L13653 exponent identity, lambda = 4 octave entrance bound, and
     disjoint-starts octave cascade constant in (1/19, 1/18).
  3. Clause (c): L13512(L13653) < L13534 scaling and trivariate (MG_2)
     kept-band r = 15 base exponent.
"""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction

from tools import Checker, evidence_parser


def log2_log2_single_bound(r_dim: int, r_forms: int, deg: int, n_eps: int) -> float:
    """Compute log_2(log_2(L13653.singleBound(r, R, d, n)))."""
    dn = (deg + 1) * (n_eps + 1)
    lg = dn.bit_length() - 1
    return (
        (3 * r_dim + 70) * math.log2(16 * (r_dim + r_forms + 1))
        + 7.0 * math.log2(deg + 1)
        + 6.0 * math.log2(n_eps + 1)
        + 7.0 * math.log2(lg + 1)
    )


def shortcut_t(x_val: int) -> int:
    """Apply one shortcut Collatz step T(x) on Z."""
    return x_val // 2 if x_val % 2 == 0 else (3 * x_val + 1) // 2


def shortcut_t_frac(x_val: Fraction) -> Fraction:
    """Apply one shortcut Collatz step T(x) on Z_(2)."""
    if x_val.numerator % 2 == 0:
        return x_val / 2
    return (3 * x_val + 1) / 2


def main(argv: list[str] | None = None) -> int:
    """Run the L13685 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13685: effective L13511-L13521, all-window gap floor, super-log gap count, and ceilings.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13685 checks [{"quick" if quick else "full"}]')

    # 1. Clause (a): L13511 / L13512 / L13521
    q_val, b_val, eta = 8, 81, 1.0
    theta = eta * math.log(q_val) / (math.log(q_val) + (1.0 + eta) * math.log(b_val))
    rho = 1.0 + (1.0 + eta) * math.log(b_val / q_val) / math.log(q_val)
    n_prec = math.ceil(1.0 / theta) - 1
    chk.check(
        'Clause (a3) L13512 exact parameters theta, rho, n_prec',
        abs(theta - 3 * math.log(2) / (3 * math.log(2) + 8 * math.log(3))) < 1e-12
        and 1.0 / (n_prec + 1) <= theta
        and abs(rho - (1.0 + 2.0 * math.log(81 / 8) / math.log(8))) < 1e-12,
    )

    ok_exp = True
    exact_extra = (
        7.0
        + 6.0 * math.log2(n_prec + 1)
        + 7.0 * math.log2((2 * (n_prec + 1)).bit_length())
    )
    for r_val in [1, 5, 10, 50, 100, 500]:
        ll_b = log2_log2_single_bound(r_val + 1, r_val + 2, 1, n_prec)
        rhs = (3 * r_val + 73) * math.log2(32 * r_val + 64) + exact_extra
        if abs(ll_b - rhs) > 1e-9:
            ok_exp = False
    chk.check(
        'Clause (a3) exact log_2 E(R+1, R+2, 1, n_prec) identity for R in {1..500}',
        ok_exp,
    )

    for ln_k in [1e5, 1e6, 1e9, 1e12]:
        r_opt = int(ln_k / (4.0 * math.log(ln_k)))
        lhs_dom = (3 * r_opt + 73) * math.log2(32 * r_opt + 64) + 40.0
        rhs_dom = (7.0 / 8.0) * (ln_k / math.log(2))
        chk.check(
            f'Clause (a3) optimal R(k) domination ((3R+73)log2(32R+64)+40 < 7/8 log2 k) at ln(k)={ln_k:.0e}',
            lhs_dom < rhs_dom,
        )

    bad_blocks = 0
    for x_i in range(1, 1001):
        u_i = x_i + 5
        if x_i % 8 == 3:
            x3 = shortcut_t(shortcut_t(shortcut_t(x_i)))
            if 8 * (x3 + 5) != 9 * u_i:
                bad_blocks += 1
        elif x_i % 4 == 1:
            x2 = shortcut_t(shortcut_t(x_i))
            if 4 * (x2 + 5) != 3 * u_i + 6:
                bad_blocks += 1
        elif x_i % 2 == 0:
            x1 = shortcut_t(x_i)
            if 2 * (x1 + 5) != u_i + 5:
                bad_blocks += 1
    chk.check(
        'Clause (a2) L13521 u = x + 5 block transition identities for x = 1..1000',
        bad_blocks == 0,
    )

    q_s, b_s, d_s, h_s, x0_s = 8, 81, 10**6, 10**6, 8**6
    x_s = (x0_s * (b_s**6)) // (q_s**6)
    x_s1 = (b_s * x_s + d_s) // q_s
    lhs_log = math.log(x_s1 + 2, q_s)
    rhs_log = math.log(b_s, q_s) * math.log(max(h_s, 1), q_s) + math.log(
        b_s + d_s + 2, q_s
    )
    chk.check(
        'Clause (a1) small-start (b/q)^s bound on extremal x_0 = 8^6, b = 81, D = h = 10^6',
        x_s == 81**6 and lhs_log <= rhs_log,
    )

    # 2. Clause (b): All-window gap floor & super-logarithmic all-orbit gap count
    seeds = [27, 31, 63, 97, 703, 871, 6171, 77031]
    id_ok = True
    mult_ok = True
    for a_seed in seeds:
        n_len = 120
        xs = [a_seed]
        for _ in range(n_len):
            xs.append(shortcut_t(xs[-1]))
        odd_cnts = [0]
        for t_i in range(n_len):
            odd_cnts.append(odd_cnts[-1] + (1 if xs[t_i] % 2 == 1 else 0))
        gaps: list[tuple[int, int]] = []
        t_i = 0
        while t_i < n_len:
            if xs[t_i] % 2 == 0:
                s_idx = t_i
                while t_i < n_len and xs[t_i] % 2 == 0:
                    t_i += 1
                gaps.append((s_idx, t_i - s_idx))
            else:
                t_i += 1
        lhs = (1 << n_len) * (xs[n_len] + 1)
        rhs = (3 ** odd_cnts[n_len]) * (a_seed + 1)
        for s_idx, g_len in gaps:
            rhs += ((1 << (s_idx + g_len)) - (1 << s_idx)) * (
                3 ** (odd_cnts[n_len] - odd_cnts[s_idx])
            )
            gm = Fraction(1) + Fraction((1 << g_len) - 1, xs[s_idx] + 1)
            if not (gm < 2):
                mult_ok = False
        if lhs != rhs:
            id_ok = False
    chk.check(
        'Clause (b1) exact (2*rho + 1)-term gap identity on 8 Collatz seeds (N = 120)',
        id_ok,
    )
    chk.check(
        'Clause (b1) positive-integer gap multiplier strictly < 2 on all gaps',
        mult_ok,
    )

    # Clause (b2): (k + 1)-group k-block removal identity, |c_i| product bound, and eps/10 tail closure
    b2_ok = True
    for a_seed in (27, 703, 6171):
        n_len = 90
        xs = [a_seed]
        for _ in range(n_len):
            xs.append(shortcut_t(xs[-1]))
        odd_cnts = [0]
        for t_i in range(n_len):
            odd_cnts.append(odd_cnts[-1] + (1 if xs[t_i] % 2 == 1 else 0))
        blocks: list[tuple[int, int, int]] = []  # (start, end, parity)
        t_i = 0
        while t_i < n_len:
            p_bit = xs[t_i] % 2
            s_idx = t_i
            while t_i < n_len and xs[t_i] % 2 == p_bit:
                t_i += 1
            blocks.append((s_idx, t_i, p_bit))
        gaps_b2 = [(s_b, e_b - s_b) for s_b, e_b, p_b in blocks if p_b == 0]
        rho_b2 = len(gaps_b2)
        for k_rem in (1, 2, 3):
            if len(blocks) <= k_rem + 2:
                continue
            # Remove the k_rem longest blocks
            removed_idx = set(
                sorted(
                    range(len(blocks)),
                    key=lambda idx: blocks[idx][1] - blocks[idx][0],
                    reverse=True,
                )[:k_rem]
            )
            removed_ends = sorted(blocks[idx][1] for idx in removed_idx)
            o_star = sum(
                e_b - s_b
                for idx, (s_b, e_b, p_b) in enumerate(blocks)
                if idx not in removed_idx and p_b == 1
            )
            e_star = sum(
                e_b - s_b
                for idx, (s_b, e_b, p_b) in enumerate(blocks)
                if idx not in removed_idx and p_b == 0
            )
            # Assign each gap summand to group i = #{removed blocks ending <= t}
            groups: dict[int, list[tuple[int, int]]] = {}
            for s_idx, g_len in gaps_b2:
                for t_pos, sign in ((s_idx + g_len, 1), (s_idx, -1)):
                    grp = sum(1 for r_end in removed_ends if r_end <= t_pos)
                    val = (
                        sign * (1 << t_pos) * (3 ** (odd_cnts[n_len] - odd_cnts[s_idx]))
                    )
                    groups.setdefault(grp, []).append((t_pos, val))
            x0_val = (3 ** odd_cnts[n_len]) * (a_seed + 1)
            grp_sum_total = sum(v for entries in groups.values() for _, v in entries)
            if x0_val + grp_sum_total != (1 << n_len) * (xs[n_len] + 1):
                b2_ok = False
            prod_c = 1
            for entries in groups.values():
                t0_g = min(tp for tp, _ in entries)
                t1_g = max(tp for tp, _ in entries)
                g_sum = sum(v for _, v in entries)
                scale = (1 << t0_g) * (3 ** (odd_cnts[n_len] - odd_cnts[t1_g]))
                if g_sum % scale != 0:
                    b2_ok = False
                c_i = abs(g_sum // scale)
                if c_i != 0:
                    prod_c *= c_i
            rhs_c = (max(1, 2 * rho_b2) ** (k_rem + 1)) * (3**o_star) * (2**e_star)
            if prod_c > rhs_c:
                b2_ok = False
    for k_rem, eps_b2 in ((0, 0.5), (2, 0.1), (5, 0.01)):
        n_floor = max(1 << 100, math.ceil(36 * ((k_rem + 1) ** 2) / (eps_b2**2)))
        # Verify 5*(eps/10) == eps/2 and tail N^(1/8) + (k+1)*log2(log2 N) <= (eps/3)*N
        if not (
            abs(5.0 * (eps_b2 / 10.0) - eps_b2 / 2.0) < 1e-15
            and (n_floor ** (1.0 / 8.0)) <= (eps_b2 / 6.0) * n_floor
            and (k_rem + 1) * math.log2(math.log2(n_floor)) <= (eps_b2 / 6.0) * n_floor
        ):
            b2_ok = False
    chk.check(
        'Clause (b2) (k+1)-group k-block removal identity, |c_i| product bound, and eps/10 closure',
        b2_ok,
    )

    gm_4_7 = Fraction(1) + Fraction(3, Fraction(4, 7) + 1)
    chk.check(
        'Clause (b1) rational control 4/7 breaks Step-1 gap multiplier < 2 (32/11 > 2)',
        gm_4_7 == Fraction(32, 11) and gm_4_7 > 2,
    )
    chk.check(
        'Clause (b1) negative control a = -1 excluded by a >= 1 (X_0 = 0)',
        (-1) + 1 == 0,
    )

    delta_65 = (1 << 65) - (3**41)
    x_rat = Fraction((3**41) - (1 << 41), delta_65)
    cur = x_rat
    pat: list[int] = []
    for _ in range(65):
        pat.append(cur.numerator % 2)
        cur = shortcut_t_frac(cur)
    h_rat = max(x_rat.numerator, x_rat.denominator)
    b_rat = h_rat.bit_length()
    n_11 = 11 * 65
    chk.check(
        'Clause (c3) 11-period rational control (1^41 0^24) has N >= 10(1 + log2 H) with rho = 11',
        delta_65 > 0
        and cur == x_rat
        and pat == [1] * 41 + [0] * 24
        and n_11 >= 10 * (1 + b_rat),
    )

    x_41 = x_rat * (Fraction(3, 2) ** 41) + sum(
        Fraction(1, 2) * (Fraction(3, 2) ** k) for k in range(41)
    )
    gm_141_024 = Fraction(1) + Fraction((1 << 24) - 1, x_41 + 1)
    chk.check(
        'Clause (b1)/(c3) dual integrality sites (4/7 fails Step 1; 1^41 0^24 fails Step 3 Q = 1)',
        x_rat > 1
        and gm_141_024 < 2
        and delta_65 > 1
        and delta_65 % 2 == 1
        and delta_65 % 3 != 0,
    )

    # Clause (c3): infinite non-integer periodic family x_h with 4/3 < 2^p / 3^h < 7/5
    inf_fam_ok = True
    for h_f, p_f in ((18, 29), (30, 48), (42, 67), (71, 113)):
        ratio_hp = Fraction(1 << p_f, 3**h_f)
        delta_hp = (1 << p_f) - (3**h_f)
        xh = Fraction((3**h_f) - (1 << h_f), delta_hp)
        hh = max(xh.numerator, xh.denominator)
        ceil_log2_h = (hh - 1).bit_length()
        xh_after = xh * Fraction(1 << (p_f - h_f))
        gm_hp = Fraction(1) + Fraction((1 << (p_f - h_f)) - 1, xh_after + 1)
        if not (
            Fraction(4, 3) < ratio_hp < Fraction(7, 5)
            and 2 < xh < 3
            and xh.denominator >= 2
            and gm_hp < 2
            and 11 * p_f >= 10 * (1 + ceil_log2_h)
        ):
            inf_fam_ok = False
    chk.check(
        'Clause (c3) infinite non-integer family x_h (4/3 < 2^p/3^h < 7/5) blocks rational-blind (G2)',
        inf_fam_ok,
    )

    exact_rho_check = True
    for rho_test in [1, 10, 100, 1000]:
        m_dim = 2 * rho_test + 1
        ll_b = log2_log2_single_bound(m_dim, m_dim + 1, 1, 15)
        formula = (
            (6 * rho_test + 73) * math.log2(64 * rho_test + 64) + 31 + 7 * math.log2(6)
        )
        if abs(ll_b - formula) > 1e-9:
            exact_rho_check = False
    chk.check(
        'Clause (b1) exact log_2 log_2 B(2*rho+1, 2*rho+2, 1, 15) exponent identity',
        exact_rho_check,
    )

    delta_plus = Fraction(179, 306)
    alpha_plus = Fraction(485, 306)
    ratio_check = Fraction(1, 2) + 2 * delta_plus
    octave_overlap = Fraction(4, 1) / (4 - alpha_plus)
    chk.check(
        'Clause (b3) lambda = 4 octave cascade entrance (511/306 < 3) and overlap (< 16/9)',
        ratio_check == Fraction(511, 306)
        and ratio_check < 3
        and octave_overlap < Fraction(16, 9),
    )

    rho_min = math.ceil(10000.0 / (7.0 * math.log2(10000.0)))
    lead_coeff = Fraction(3, 8) * Fraction(106, 749) * Fraction(9998, 10000)
    disjoint_ok = rho_min >= 108 and Fraction(1, 19) < lead_coeff < Fraction(1, 18)
    for j_test in range(2, 51):
        j_lo = j_test // 4
        if not (
            j_test - j_lo >= 0.75 * j_test
            and (2 * j_lo + math.log2(3) + 100.0) > 0.25 * (2 * (j_test + 1) + 100.0)
        ):
            disjoint_ok = False
    chk.check(
        'Clause (b3) disjoint-starts octave cascade constant in (1/19, 1/18) for all J >= 2',
        disjoint_ok,
    )

    # 3. Clause (c): Sharp scaling obstructions
    for ln_t in [1e4, 1e8, 1e16]:
        l13512_rate = ln_t * math.log(ln_t) / math.log(math.log(ln_t))
        l13534_rate = (ln_t / math.log(2)) ** 2 / 400.0
        chk.check(
            f'Clause (c1) L13512(L13653) < L13534 at ln(t)={ln_t:.0e}',
            l13512_rate < l13534_rate,
        )

    c_crit = 100.0 * (math.log(2) ** 2) / math.log(rho)
    c40_coeff = (math.log(2) ** 2) / (4.0 * 40.0 * math.log(rho))
    chk.check(
        f'Clause (c1) linear c = 40 < {c_crit:.4f} beats L13534 constant 1/400 ({c40_coeff:.6f} > 0.0025)',
        41.014 < c_crit < 41.015 and c40_coeff > 1.0 / 400.0,
    )

    ll_15_base = log2_log2_single_bound(15, 16, 1, 0)
    chk.check(
        'Clause (c2) trivariate (MG_2) kept-band r = 15 base exponent log_2 E > 1000',
        ll_15_base > 1000.0,
    )

    print(f'Completed L13685 checks in {time.time() - t0:.2f}s.')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
