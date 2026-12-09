#!/usr/bin/env python3
"""Verification suite for L13682: Radical-Mantissa Hop Floor & HEIGHT-CUTOFF.

Verifies:
  1. Clause (a): exact E(3, 4, 1, 0) == 2^567, r = 2 descent absorption,
     3^(2^420) << 2^(2^567), real-orbit 4-term hop identities, primitivity,
     radical equality, and gcd(m*3^d, m') | (2^g - 1).
  2. Clause (b): real-orbit W-hop L580(b) bridges (W = 1..5) with strict
     2-adic ladder and endpoint-only radical, plus hypergraph valuation bound.
  3. Clause (c): change-of-depth n_* = 81, log_2 log_2 B(2, 3, 1, 81) < 567,
     Display (4) rounding slope positive at d >= 435 (negative at 434), and
     universal M_0 guard across A in [1e-6, 1e100].
"""

from __future__ import annotations

import math
import sys

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256
LN2 = arb(2).log()


def single_bound_log2_exponent(r: int, r_forms: int, deg: int, n_prec: int) -> arb:
    """Return certified arb log2(log2(B(r, r_forms, deg, n_prec)))."""
    base = 16 * (r + r_forms + 1)
    pwr = 3 * r + 70
    prod = (deg + 1) * (n_prec + 1)
    lg = (prod.bit_length() - 1) + 1
    return (
        pwr * (arb(base).log() / LN2)
        + 7 * (arb(deg + 1).log() / LN2)
        + 6 * (arb(n_prec + 1).log() / LN2)
        + 7 * (arb(lg).log() / LN2)
    )


def single_bound_inner_exp_exact(r: int, r_forms: int, deg: int, n_prec: int) -> int:
    """Return exact integer E such that singleBound = 2^E."""
    base = 16 * (r + r_forms + 1)
    pwr = 3 * r + 70
    prod = (deg + 1) * (n_prec + 1)
    lg = (prod.bit_length() - 1) + 1
    return (base**pwr) * ((deg + 1) ** 7) * ((n_prec + 1) ** 6) * (lg**7)


def v2(val: int) -> int:
    """Return 2-adic valuation of nonzero integer val."""
    x_val = abs(val)
    return (x_val & -x_val).bit_length() - 1


def v_p(val: int, prime: int) -> int:
    """Return p-adic valuation of nonzero integer val."""
    x_val = abs(val)
    cnt = 0
    while x_val % prime == 0:
        x_val //= prime
        cnt += 1
    return cnt


def same_prime_support(num_a: int, num_b: int) -> bool:
    """Check rad(|num_a|) == rad(|num_b|) without factoring."""
    a_val, b_val = abs(num_a), abs(num_b)
    if a_val == 0 or b_val == 0:
        return False
    for cur, other in ((a_val, b_val), (b_val, a_val)):
        tmp = cur
        while tmp > 1:
            g_val = math.gcd(tmp, other)
            if g_val == 1:
                return False
            tmp //= g_val
    return True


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
    """Run the L13682 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13682: Radical-mantissa hop floor, HEIGHT-CUTOFF, and d_0 <= 2^567.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    print(f'L13682 checks [{"quick" if quick else "full"}]')

    # 1. Clause (a): exact E(3, 4, 1, 0) == 2^567, r = 2 descent, L13649 comparison
    e_3410 = single_bound_inner_exp_exact(3, 4, 1, 0)
    e_2311 = single_bound_inner_exp_exact(2, 3, 1, 1)
    log2_e_2311 = single_bound_log2_exponent(2, 3, 1, 1)
    chk.check(
        'Clause (a): exact E(3,4,1,0) == 2^567, r=2 descent absorbed, 3^(2^420) << 2^(2^567)',
        e_3410 == (1 << 567)
        and e_2311 + 20 < e_3410
        and bool(log2_e_2311 < 525)
        and bool(420 + (arb(3).log() / LN2).log() / LN2 < 567),
    )

    # 2. Clause (a): real-orbit 4-term hop identity, primitivity, radical, and gcd | (2^g - 1)
    seeds = (7, 27, 703) if quick else (7, 27, 31, 703, 26623, (1 << 20) - 1)
    hops_checked = 0
    hops_ok = True
    for seed in seeds:
        anc = harvest_anchors(seed, 250 if quick else 400)
        for idx in range(len(anc) - 1):
            c0, _, d0, m0 = anc[idx]
            c1, _, d1, m1 = anc[idx + 1]
            g_gap = c1 - (c0 + d0)
            if g_gap < 1:
                hops_ok = False
                continue
            x0 = m0 * (3**d0)
            x1 = 1 << g_gap
            x2 = -m1 * (1 << (g_gap + d1))
            g0 = math.gcd(x0, m1 * (1 << (g_gap + d1)))
            if (
                x0 + x1 + x2 != 1
                or math.gcd(x0, x1) != 1
                or not same_prime_support(abs(x0 * x1 * x2), 6 * m0 * m1)
                or 1 - x0 == 0
                or 1 - x1 == 0
                or 1 - x2 == 0
                or g0 != math.gcd(x0, m1)
                or ((1 << g_gap) - 1) % g0 != 0
            ):
                hops_ok = False
            hops_checked += 1
    chk.check(
        f'Clause (a): 4-term hop identity, primitivity, rad=rad(6 m m_p), gcd | (2^g - 1) ({hops_checked} hops)',
        hops_ok and hops_checked > 50,
    )

    # 3. Clause (b): W-hop L580(b) bridges (W = 1..5) and hypergraph bound
    bridges_checked = 0
    bridge_ok = True
    for seed in (27, 703, 26623):
        anc = harvest_anchors(seed, 200)
        for w_span in range(1, 6):
            if len(anc) <= w_span + 1:
                continue
            m0 = anc[0][3]
            m_w = anc[w_span][3]
            ds = [anc[i][2] for i in range(w_span + 1)]
            gs = [anc[i + 1][0] - (anc[i][0] + anc[i][2]) for i in range(w_span)]
            a_arr = [ds[i + 1] + gs[i] for i in range(w_span)]
            a_pref = [0]
            for val in a_arr:
                a_pref.append(a_pref[-1] + val)
            d_suf = [sum(ds[i:w_span]) for i in range(w_span + 1)]
            terms = [m0 * (3 ** d_suf[0])]
            for i in range(w_span):
                terms.append((1 << (a_pref[i] + gs[i])) * (3 ** d_suf[i + 1]))
                terms.append(-(1 << a_pref[i]) * (3 ** d_suf[i + 1]))
            terms.append(-m_w * (1 << a_pref[w_span]))
            v2_list = sorted(v2(t_val) for t_val in terms)
            prod_t = 1
            for t_val in terms:
                prod_t *= abs(t_val)
            if (
                sum(terms) != 0
                or len(terms) != 2 * w_span + 2
                or not (
                    v2_list[0] == 0
                    and v2_list[1] == 0
                    and all(
                        v2_list[j] < v2_list[j + 1] for j in range(1, len(v2_list) - 1)
                    )
                )
                or not same_prime_support(prod_t, 6 * m0 * m_w)
            ):
                bridge_ok = False
            bridges_checked += 1

    test_j = (2**5 * 3**2 * 5, 2**1 * 3**7 * 5**3, 2**9 * 5**2)
    g_j = math.gcd(*test_j)
    lhs_h_int = math.prod(
        p ** (max(v_p(x, p) for x in test_j) - min(v_p(x, p) for x in test_j))
        for p in (2, 3, 5)
    )
    rhs_h_int = (max(test_j) // g_j) ** len(test_j)
    chk.check(
        f'Clause (b): {bridges_checked} W-hop L580(b) bridges & hypergraph valuation bound',
        bridge_ok and bridges_checked == 15 and lhs_h_int <= rhs_h_int,
    )

    # 4. Clause (c): change-of-depth n_* = 81, d >= 435, Steps 1-4 in 256-bit flint.arb
    alpha_arb = arb(3).log() / arb(2).log()
    log2_6_arb = arb(6).log() / arb(2).log()

    # Step 1 & Step 3: exact v_2(K) = d, K != 0, 0 < C_f < 2 F_f, |K| < 2 b < 2^(4d+1),
    # and direct (4) => (5) residue inequality on d = 6, 7, 8.
    step13_ok = True
    for d_val in (6, 7, 8, 10, 31, 64):
        e_val = d_val + 1
        a_d = (3**d_val).bit_length() - 3
        a_e = (3**e_val).bit_length() - 3
        c_d_int = (3**d_val) - (1 << d_val)
        c_e_int = (3**e_val) - (1 << e_val)
        for cd_bit in (0, 1):
            for ce_bit in (0, 1):
                q_d = a_d + cd_bit
                q_e = a_e + ce_bit
                f_d = (3**d_val) - (1 << q_d)
                f_e = (3**e_val) - (1 << q_e)
                b_int = f_d * f_e
                k_int = f_e * c_d_int - f_d * c_e_int
                if not (
                    f_d > 0
                    and f_e > 0
                    and math.gcd(f_d, 6) == 1
                    and math.gcd(f_e, 6) == 1
                    and 0 < c_d_int < 2 * f_d
                    and 0 < c_e_int < 2 * f_e
                    and k_int != 0
                    and v2(k_int) == d_val
                    and abs(k_int) < 2 * b_int < (1 << (4 * d_val + 1))
                ):
                    step13_ok = False
                if d_val <= 8:
                    m_cur = 1 << (d_val - 6)
                    l_cur = (2 * m_cur + d_val - 1) // d_val
                    t_cur = 3 ** (d_val * l_cur)
                    s_cur = 1 << (q_e * l_cur)
                    w4 = (k_int * pow(t_cur, -1, s_cur)) % s_cur
                    s_red = s_cur >> d_val
                    w5 = ((k_int >> d_val) * pow(f_e * t_cur, -1, s_red)) % s_red
                    w4_prime = (1 << d_val) * f_e * w5
                    if not (w4_prime >= w4 and (w4_prime - w4) % s_cur == 0):
                        step13_ok = False

    ratios_ok = True
    for d_test in (31, 64, 128, 256, 435, 1024):
        m_test_val = 1 << (d_test - 6)
        l_test = (2 * m_test_val + d_test - 1) // d_test
        m_param = d_test * l_test
        a_e = (3 ** (d_test + 1)).bit_length() - 3
        for c_e in (0, 1):
            v_param = (a_e + c_e) * l_test
            if not (
                2 * m_test_val <= m_param <= 4 * m_test_val
                and 2 * m_test_val <= v_param <= 4 * m_test_val
                and 4 * d_test + 1 <= 5 * (d_test - 6)
            ):
                ratios_ok = False

    gap_coeff_arb = 4 * alpha_arb - 6
    slope_434 = (gap_coeff_arb - arb(1) / arb(3)) - 2 * (3 - alpha_arb) / arb(434)
    slope_435 = (gap_coeff_arb - arb(1) / arb(3)) - 2 * (3 - alpha_arb) / arb(435)
    absorb_435 = slope_435 * arb(1 << 429) > arb(5 * 435)

    n_iii = 81
    exact_ratio_81 = (5 * log2_6_arb + arb(1) / arb(2)) / arb(n_iii + 1)
    e_231_81 = single_bound_inner_exp_exact(2, 3, 1, n_iii)
    log2_e_iii = arb(e_231_81).log() / arb(2).log()
    d0_ratio = arb(e_231_81) / arb(1 << 567)
    d0_bound_ok = bool(
        (1 + arb(6).log()) / arb(3).log() < arb(4)
        and d0_ratio < arb('0.76')
        and e_231_81 + 9 < (1 << 567)
    )

    guard_ok = True
    for log10_a in (-6, -2, 0, 1, 2, 5, 20, 100):
        a_val = arb(10) ** log10_a
        m_val = arb(16).max(4 * a_val * ((8 * a_val + 4).log() / LN2))
        if not bool(m_val / (m_val.log() / LN2) > a_val):
            guard_ok = False
    chk.check(
        f'Clause (c): Steps 1-4 in arb (n_*=81, E/2^567={float(d0_ratio):.5f}, s(434)<0<s(435), (4)=>(5), M_0 guard)',
        step13_ok
        and ratios_ok
        and bool(slope_434 < 0)
        and bool(slope_435 > 0)
        and bool(absorb_435)
        and bool(exact_ratio_81 <= arb(1) / arb(6))
        and bool(log2_e_iii < arb(567))
        and d0_bound_ok
        and guard_ok,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
