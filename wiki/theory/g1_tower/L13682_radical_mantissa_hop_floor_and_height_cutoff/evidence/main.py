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

from tools import Checker, evidence_parser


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
        and log2_e_2311 < 525.0
        and 420.0 + math.log2(math.log2(3.0)) < 567.0,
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
    lhs_h = sum(
        (max(v_p(x, p) for x in test_j) - min(v_p(x, p) for x in test_j)) * math.log(p)
        for p in (2, 3, 5)
    )
    rhs_h = len(test_j) * math.log(max(test_j) / g_j)
    chk.check(
        f'Clause (b): {bridges_checked} W-hop L580(b) bridges & hypergraph valuation bound',
        bridge_ok and bridges_checked == 15 and lhs_h <= rhs_h + 1e-12,
    )

    # 4. Clause (c): change-of-depth n_* = 81, d >= 435, and universal M_0 guard
    alpha = math.log2(3.0)
    ratios_ok = True
    for d_test in (64, 128, 256, 1024):
        m_test_val = 1 << (d_test - 6)
        l_test = (2 * m_test_val + d_test - 1) // d_test
        m_param = d_test * l_test
        a_e = math.floor(alpha * (d_test + 1)) - 2
        for c_e in (0, 1):
            v_param = (a_e + c_e) * l_test
            if not (
                2 * m_test_val <= m_param <= 4 * m_test_val
                and 2 * m_test_val <= v_param <= 4 * m_test_val
                and 4 * d_test + 1 <= 5 * (d_test - 6)
            ):
                ratios_ok = False
    gap_coeff = 4.0 * alpha - 6.0
    slope_434 = (gap_coeff - 1.0 / 3.0) - 2.0 * (3.0 - alpha) / 434.0
    slope_435 = (gap_coeff - 1.0 / 3.0) - 2.0 * (3.0 - alpha) / 435.0
    n_iii = math.ceil((2.0 * 5.0 * math.log2(6.0) + 1.0) / (1.0 / 3.0))
    exact_ratio_81 = (5.0 * math.log2(6.0) + 0.5) / (n_iii + 1)
    log2_e_iii = single_bound_log2_exponent(2, 3, 1, n_iii)
    guard_ok = True
    for log10_a in (-6, -2, 0, 1, 2, 5, 20, 100):
        a_val = 10.0**log10_a
        m_val = max(16.0, 4.0 * a_val * math.log2(8.0 * a_val + 4.0))
        if not (m_val / math.log2(m_val) > a_val):
            guard_ok = False
    chk.check(
        f'Clause (c): n_*=81 (lgB={log2_e_iii:.4f} < 567), slope(434)<0<slope(435), universal M_0 guard',
        ratios_ok
        and slope_434 < 0.0 < slope_435
        and n_iii == 81
        and exact_ratio_81 <= 1.0 / 6.0
        and log2_e_iii < 567.0
        and guard_ok,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
