#!/usr/bin/env python3
"""Verification suite for L13677: Master Effective Subspace & Evertse Engine.

Verifies:
  1. Clause (a): primitive-scaling hyperplane bound 4^r (r+1)^2 < B(r, R, 1, 0)
     and r = 2 contradiction 144 < B(2, 3, 1, 0).
  2. Clause (b): Effective Evertse Theorem 2 / Corollary 1 top-node monotonicity,
     Case-2 overhead domination uniformly across |S_0| in {0, 1, 2, 5, 20},
     Subcases 2a & 2b inductive closure, and concrete dual-prime (K, J') test.
  3. Clause (c): Weighted Effective Evertse E_wt(r, A) monotonicity and
     {2, 3}-unit height bound U(M) recursion checks.
  4. Clause (d): exact L13653 vs L13637 crossover on L4770 at n_eps = 40
     (C_abc < C_Sub for 0 <= n_eps <= 39; C_Sub < C_abc for n_eps >= 40),
     exact E(2, 3, 1, 0) and E(2, 3, 1, 1), L4771 (Z) slack <= 11 for eps <= 1/10,
     and Z_a = 7*(3^(3a+2)-1)/22 integral Dset non-vacuity.
"""

from __future__ import annotations

import math
import sys

import mpmath as mp

from tools import Checker, evidence_parser


def log2_add(lx: mp.mpf, ly: mp.mpf) -> mp.mpf:
    """Return log2(2^lx + 2^ly) accurately in high-precision arithmetic."""
    hi = lx if lx >= ly else ly
    lo = ly if lx >= ly else lx
    diff = hi - lo
    if diff > 1000:
        return hi
    return hi + mp.log(1 + mp.power(2, -diff), 2)


def log2_e_wt(r: int, ln_a: mp.mpf) -> mp.mpf:
    """Return log2(E_wt(r, A)) given r >= 2 and ln(A) >= 0."""
    b_log2 = mp.mpf(log2_single_bound(r, r + 1, 1, 1))
    ln2 = mp.log(2)
    if r == 2:
        branch1 = mp.log(3 * (ln2 + ln_a), 2)
        term_b = b_log2 + mp.log(1 + ln_a, 2)
        term_extra = mp.log(ln2 + 2 * ln_a, 2)
        branch2 = log2_add(term_b, term_extra)
        return branch1 if branch1 >= branch2 else branch2
    ln_ap = ln2 + ln_a + mp.mpf((4**r) * ((r + 1) ** 2)) * (1 + ln_a)
    term_b = b_log2 + mp.log(1 + ln_a, 2)
    term_extra = mp.log(mp.log(r) + 4 * ln_a, 2)
    branch1 = log2_add(term_b, term_extra)
    branch2 = mp.log(2 * r, 2) + log2_e_wt(r - 1, ln_ap)
    return branch1 if branch1 >= branch2 else branch2


def log2_u_bound(m_val: int) -> mp.mpf:
    """Return log2(U(M)) recursively for M >= 2."""
    if m_val == 2:
        return mp.mpf(0)
    b_log2 = mp.mpf(log2_single_bound(m_val - 1, m_val, 1, 1))
    branch1 = log2_add(
        mp.log(2 * m_val + 3 + mp.log(m_val), 2),
        b_log2 + mp.log(1 + mp.log(6), 2),
    )
    prev = log2_u_bound(m_val - 1)
    inner = log2_add(
        mp.log(1 + mp.log(m_val), 2),
        mp.log(2 * (m_val**2) * (2 + (4 ** (m_val - 1)) * (m_val**2)), 2) + prev,
    )
    branch2 = prev + inner
    return branch1 if branch1 >= branch2 else branch2


def log2_single_bound(r: int, r_forms: int, deg: int, n_prec: int) -> int:
    """Return exact integer log2(L13653.singleBound(r, r_forms, deg, n_prec))."""
    dn = (deg + 1) * (n_prec + 1)
    lg = dn.bit_length() - 1
    return (
        ((16 * (r + r_forms + 1)) ** (3 * r + 70))
        * ((deg + 1) ** 7)
        * ((n_prec + 1) ** 6)
        * ((lg + 1) ** 7)
    )


def log2_log2_single_bound(r: int, r_forms: int, deg: int, n_prec: int) -> float:
    """Return float log2(log2(singleBound(r, r_forms, deg, n_prec)))."""
    dn = (deg + 1) * (n_prec + 1)
    lg = dn.bit_length() - 1
    return (
        (3 * r + 70) * math.log2(16 * (r + r_forms + 1))
        + 7.0 * math.log2(deg + 1)
        + 6.0 * math.log2(n_prec + 1)
        + 7.0 * math.log2(lg + 1)
    )


def v2(val: int) -> int:
    """Return 2-adic valuation of nonzero integer val."""
    return (val & -val).bit_length() - 1


def main(argv: list[str] | None = None) -> int:
    """Run the L13677 verification suite and return process exit code."""
    parser = evidence_parser('Check L13677: Effective Subspace & Evertse engine.')
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    print(f'L13677 checks [{"quick" if quick else "full"}]')

    # 1. Clause (a): hyperplane height bound << B(r, R, 1, 0) and r = 2 exclusion
    r_lim = 12 if quick else 31
    dropin_ok = True
    for r_val in range(2, r_lim):
        hyp_log2 = math.log2((4**r_val) * ((r_val + 1) ** 2))
        b_ll = log2_log2_single_bound(r_val, r_val + 1, 1, 0)
        if not (math.log2(hyp_log2) + 400.0 < b_ll):
            dropin_ok = False
    chk.check(
        'Clause (a): 4^r (r+1)^2 << B(r, r+1, 1, 0) and r=2 exclusion 144 < B(2,3,1,0)',
        dropin_ok and log2_log2_single_bound(2, 3, 1, 0) > 514.457,
    )

    # 2. Clause (b): Effective Evertse Theorem 2 top-node dominance
    n_list = [1, 2, 3, 5, 10] if quick else [1, 2, 3, 5, 10, 20, 40]
    t0_list = [1, 2, 10, 100] if quick else [1, 2, 10, 100, 1000]
    all_monotone = True
    worst_gap = float('inf')
    for n_val in n_list:
        for t0 in t0_list:
            top = log2_log2_single_bound(n_val + 1, n_val + 2, 1, max(0, t0 - 1))
            for m_prime in range(2, n_val + 1):
                depth = n_val + 1 - m_prime
                t_node = (1 << depth) * t0 - 1
                sub = log2_log2_single_bound(m_prime, m_prime + 1, 1, t_node)
                gap = top - sub
                if gap < worst_gap:
                    worst_gap = gap
                if not (sub < top):
                    all_monotone = False
    chk.check(
        f'Clause (b): top-node dominance across all depths (min gap {worst_gap:.2f} bits)',
        all_monotone and worst_gap > 27.0,
    )

    # 3. Clause (b): Case-2 overhead << |S|*B_0 uniformly across |S_0| in {0, 1, 2, 5, 20}
    m_lim = 20 if quick else 50
    ovh_ok = True
    for s0_size in (0, 1, 2, 5, 20):
        s_size = s0_size + 1
        for m_val in range(2, m_lim):
            ovh_per_s = (
                math.log(2 * m_val)
                + (m_val - 1 + 2 * s0_size + 3)
                * (math.log(2) + (4**m_val) * ((m_val + 1) ** 2))
            ) / s_size
            ll_b0 = log2_log2_single_bound(m_val, m_val + 1, 1, 0)
            if not (
                (m_val - 1 + 2 * s0_size + 3) <= (m_val + 2) * s_size
                and ll_b0 > math.log2(max(math.log2(ovh_per_s), 1.0)) + 400.0
            ):
                ovh_ok = False
    chk.check(
        'Clause (b): Case-2 overhead << |S|*B_0 uniformly for |S_0| in {0, 1, 2, 5, 20}',
        ovh_ok,
    )

    # 4. Clause (b): Inductive closure of L_eff = 2*n*|S|*B_0 (Subcases 2a & 2b)
    n_ind_lim = 15 if quick else 41
    ind_ok = True
    for s0_size in (0, 2, 10):
        s_size = s0_size + 1
        for t_p in (0, 1, 5, 15, 100):
            t_sub = 2 * t_p + 1
            for n_val in range(1, n_ind_lim):
                m_val = n_val + 1
                ll_top = log2_log2_single_bound(m_val, m_val + 1, 1, t_p)
                if not (math.log2(max(math.log(m_val), 1.0)) < ll_top):
                    ind_ok = False
                if n_val >= 2:
                    ll_child = log2_log2_single_bound(n_val, n_val + 1, 1, t_sub)
                    if not (ll_child < ll_top):
                        ind_ok = False
                ovh_per_s = (
                    math.log(2 * m_val)
                    + (n_val + 2 * s0_size + 3)
                    * (math.log(2) + (4**m_val) * ((m_val + 1) ** 2))
                ) / s_size
                if not (math.log2(math.log2(ovh_per_s)) + 400.0 < ll_top):
                    ind_ok = False
    chk.check(
        'Clause (b): inductive closure of L_eff = 2*n*|S|*B_0 (Subcases 2a & 2b)',
        ind_ok,
    )

    # 5. Clause (b): Concrete dual-prime (K, J') disjoint partition test
    n_exp, m_exp = 7, 5
    x_vec = [
        3**m_exp,
        (3**m_exp) * ((1 << (n_exp + 2)) - 1),
        1 << n_exp,
        (1 << n_exp) * (3**m_exp - 1),
    ]
    c_vec = [1, 1, -4, -4]
    s_val = sum(x_vec)
    rel_val = sum(ci * xi for ci, xi in zip(c_vec, x_vec, strict=True))
    y_j = [(c_vec[0] - c_vec[k]) * x_vec[k] for k in (2, 3)]
    k_sum = x_vec[0] + x_vec[1]
    chk.check(
        'Clause (b): concrete dual-prime (K, J_prime) partition identity & 2-adic recovery',
        rel_val == 0
        and sum(y_j) == c_vec[0] * s_val
        and v2(k_sum) >= min(v2(y_j[0]), v2(y_j[1])),
    )

    # 6. Clause (c): Weighted Effective Evertse E_wt(r, A) & {2, 3}-unit U(M) checks
    # Evaluate log2(E_wt(r, A)) and log2(U(M)) recursively in 250-digit arithmetic,
    # verifying strict monotonicity and exact base/step inequalities for r = 2..4, M = 2..5.
    c_ok = True
    ll_b231 = log2_log2_single_bound(2, 3, 1, 1)
    if not (524.55 < ll_b231 < 524.56):
        c_ok = False
    with mp.workdps(250):
        a_grid = (mp.mpf(1), mp.mpf('2.5'), mp.mpf(100))
        e_wt_vals: dict[tuple[int, int], mp.mpf] = {}
        for r_val in (2, 3, 4):
            for idx, a_val in enumerate(a_grid):
                ln_a = mp.log(a_val)
                val = log2_e_wt(r_val, ln_a)
                e_wt_vals[(r_val, idx)] = val
                # Base/step inequality: E_wt(r, A) >= B(r, r+1, 1, 1)*(1 + ln A) + ln(r A^2)
                b_log2 = mp.mpf(log2_single_bound(r_val, r_val + 1, 1, 1))
                lhs_min = log2_add(
                    b_log2 + mp.log(1 + ln_a, 2),
                    mp.log(mp.log(r_val) + 2 * ln_a, 2),
                )
                if not (val >= lhs_min):
                    c_ok = False
                if r_val == 2:
                    # r = 2 base: 144*(1 + ln A) < B(2, 3, 1, 1)*(1 + ln A) < E_wt(2, A)
                    if not (mp.log(144 * (1 + ln_a), 2) < val):
                        c_ok = False
                else:
                    # r >= 3 step: E_wt(r, A) >= 2 r E_wt(r - 1, A'(r, A))
                    ln_ap = (
                        mp.log(2)
                        + ln_a
                        + mp.mpf((4**r_val) * ((r_val + 1) ** 2)) * (1 + ln_a)
                    )
                    step_rhs = mp.log(2 * r_val, 2) + log2_e_wt(r_val - 1, ln_ap)
                    if not (val >= step_rhs and val > e_wt_vals[(r_val - 1, idx)]):
                        c_ok = False
                if idx > 0 and not (val > e_wt_vals[(r_val, idx - 1)]):
                    c_ok = False

        u_vals = {m_val: log2_u_bound(m_val) for m_val in (2, 3, 4, 5)}
        if u_vals[2] != 0:
            c_ok = False
        for m_val in (3, 4, 5):
            # Strict monotonicity U(M) > U(M - 1) and both recursive branches satisfied
            b_log2 = mp.mpf(log2_single_bound(m_val - 1, m_val, 1, 1))
            br1 = log2_add(
                mp.log(2 * m_val + 3 + mp.log(m_val), 2),
                b_log2 + mp.log(1 + mp.log(6), 2),
            )
            prev = u_vals[m_val - 1]
            br2 = prev + log2_add(
                mp.log(1 + mp.log(m_val), 2),
                mp.log(2 * (m_val**2) * (2 + (4 ** (m_val - 1)) * (m_val**2)), 2)
                + prev,
            )
            if not (
                u_vals[m_val] > prev and u_vals[m_val] >= br1 and u_vals[m_val] >= br2
            ):
                c_ok = False
    chk.check(
        'Clause (c): weighted E_wt(r, A) and {2, 3}-unit U(M) monotonicity & base/step bounds',
        c_ok,
    )

    # 7. Clause (d): exact L13653 vs L13637 crossover on L4770 at n_eps = 40
    ll_sub_0 = log2_log2_single_bound(2, 3, 1, 0)
    ll_sub_9 = log2_log2_single_bound(2, 3, 1, 9)
    ll_sub_39 = log2_log2_single_bound(2, 3, 1, 39)
    ll_sub_40 = log2_log2_single_bound(2, 3, 1, 40)
    crossover_ok = True
    n_max = 46 if quick else 80
    for n_eps in range(0, n_max):
        ll_sub = log2_log2_single_bound(2, 3, 1, n_eps)
        ll_abc = float(12 * n_eps + 90)
        if n_eps <= 39:
            if not (ll_abc + 0.5 < ll_sub):
                crossover_ok = False
        else:
            if not (ll_sub + 0.5 < ll_abc):
                crossover_ok = False
    e0 = log2_single_bound(2, 3, 1, 0)
    e1 = log2_single_bound(2, 3, 1, 1)
    chk.check(
        'Clause (d): L13637 < L13653 for 0 <= n_eps <= 39 and L13653 < L13637 for n_eps >= 40 (exact E0, E1)',
        crossover_ok
        and 514.457 < ll_sub_0 < 514.458
        and 543.642 < ll_sub_9 < 543.643
        and 559.040 < ll_sub_39 < 559.041
        and 559.253 < ll_sub_40 < 559.254
        and e0 == (96**76) * (2**7) * (1**6) * (2**7)
        and e1 == (96**76) * (2**7) * (2**6) * (3**7),
    )

    # 8. Clause (d): L4771 (Z) slack and Z_a integral Dset non-vacuity
    slack_z_01 = -1.0 + math.log2(7 * 183) + 0.1 * math.log2(183)
    dset_hits: list[tuple[int, int]] = []
    for a_val in range(1, 30):
        num = 7 * (3 ** (3 * a_val + 2) - 1)
        if num % 22 == 0:
            za = num // 22
            v2_za = v2(za)
            if v2_za in (2, 3):
                dset_hits.append((a_val, v2_za))
    chk.check(
        f'Clause (d): L4771 (Z) slack <= 11 at eps=0.1 ({slack_z_01:.3f}) and Z_a Dset non-vacuous ({len(dset_hits)} hits)',
        slack_z_01 < 11.0 and len(dset_hits) > 0,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
