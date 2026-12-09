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

import sys

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 1024
LN2 = arb(2).log()
TAIL_BALL = arb(arb(1) / (1 << 999), arb(1) / (1 << 999))


def log2_arb(val: arb) -> arb:
    """Return certified base-2 logarithm of positive ball val."""
    return val.log() / LN2


def log2_add(lx: arb, ly: arb) -> arb:
    """Return certified ball enclosing log2(2^lx + 2^ly)."""
    if bool(lx >= ly):
        hi, lo = lx, ly
    elif bool(ly >= lx):
        hi, lo = ly, lx
    else:
        hi = lx.max(ly)
        lo = lx.min(ly)
    diff = hi - lo
    if bool(diff > 1000):
        return hi + TAIL_BALL
    return hi + log2_arb(1 + arb(2) ** (-diff))


def log2_e_wt(r: int, ln_a: arb) -> arb:
    """Return certified ball enclosing log2(E_wt(r, A)) given r >= 2 and ln(A) >= 0."""
    b_log2 = arb(log2_single_bound(r, r + 1, 1, 1))
    if r == 2:
        branch1 = log2_arb(3 * (LN2 + ln_a))
        term_b = b_log2 + log2_arb(1 + ln_a)
        term_extra = log2_arb(LN2 + 2 * ln_a)
        branch2 = log2_add(term_b, term_extra)
        return branch1.max(branch2)
    ln_ap = LN2 + ln_a + arb((4**r) * ((r + 1) ** 2)) * (1 + ln_a)
    term_b = b_log2 + log2_arb(1 + ln_a)
    term_extra = log2_arb(arb(r).log() + 4 * ln_a)
    branch1 = log2_add(term_b, term_extra)
    branch2 = log2_arb(arb(2 * r)) + log2_e_wt(r - 1, ln_ap)
    return branch1.max(branch2)


def log2_u_bound(m_val: int) -> arb:
    """Return certified ball enclosing log2(U(M)) recursively for M >= 2."""
    if m_val == 2:
        return arb(0)
    b_log2 = arb(log2_single_bound(m_val - 1, m_val, 1, 1))
    branch1 = log2_add(
        log2_arb(2 * m_val + 3 + arb(m_val).log()),
        b_log2 + log2_arb(1 + arb(6).log()),
    )
    prev = log2_u_bound(m_val - 1)
    inner = log2_add(
        log2_arb(1 + arb(m_val).log()),
        log2_arb(arb(2 * (m_val**2) * (2 + (4 ** (m_val - 1)) * (m_val**2)))) + prev,
    )
    branch2 = prev + inner
    return branch1.max(branch2)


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


def log2_log2_single_bound(r: int, r_forms: int, deg: int, n_prec: int) -> arb:
    """Return certified arb log2(log2(singleBound(r, r_forms, deg, n_prec)))."""
    dn = (deg + 1) * (n_prec + 1)
    lg = dn.bit_length() - 1
    return (
        (3 * r + 70) * log2_arb(arb(16 * (r + r_forms + 1)))
        + 7 * log2_arb(arb(deg + 1))
        + 6 * log2_arb(arb(n_prec + 1))
        + 7 * log2_arb(arb(lg + 1))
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
        hyp_log2 = log2_arb(arb((4**r_val) * ((r_val + 1) ** 2)))
        b_ll = log2_log2_single_bound(r_val, r_val + 1, 1, 0)
        if not bool(log2_arb(hyp_log2) + 400 < b_ll):
            dropin_ok = False
    chk.check(
        'Clause (a): 4^r (r+1)^2 << B(r, r+1, 1, 0) and r=2 exclusion 144 < B(2,3,1,0)',
        dropin_ok and bool(log2_log2_single_bound(2, 3, 1, 0) > arb(514457) / 1000),
    )

    # 2. Clause (b): Effective Evertse Theorem 2 top-node dominance
    n_list = [1, 2, 3, 5, 10] if quick else [1, 2, 3, 5, 10, 20, 40]
    t0_list = [1, 2, 10, 100] if quick else [1, 2, 10, 100, 1000]
    all_monotone = True
    worst_gap: arb | None = None
    for n_val in n_list:
        for t0 in t0_list:
            top = log2_log2_single_bound(n_val + 1, n_val + 2, 1, max(0, t0 - 1))
            for m_prime in range(2, n_val + 1):
                depth = n_val + 1 - m_prime
                t_node = (1 << depth) * t0 - 1
                sub = log2_log2_single_bound(m_prime, m_prime + 1, 1, t_node)
                gap = top - sub
                if worst_gap is None or bool(gap < worst_gap):
                    worst_gap = gap
                if not bool(sub < top):
                    all_monotone = False
    chk.check(
        f'Clause (b): top-node dominance across all depths (min gap {float(worst_gap.mid()) if worst_gap is not None else 0.0:.2f} bits)',
        all_monotone and worst_gap is not None and bool(worst_gap > 27),
    )

    # 3. Clause (b): Case-2 overhead << |S|*B_0 uniformly across |S_0| in {0, 1, 2, 5, 20}
    m_lim = 20 if quick else 50
    ovh_ok = True
    for s0_size in (0, 1, 2, 5, 20):
        s_size = s0_size + 1
        for m_val in range(2, m_lim):
            ovh_per_s = (
                arb(2 * m_val).log()
                + (m_val - 1 + 2 * s0_size + 3)
                * (LN2 + arb((4**m_val) * ((m_val + 1) ** 2)))
            ) / s_size
            ll_b0 = log2_log2_single_bound(m_val, m_val + 1, 1, 0)
            if not (
                (m_val - 1 + 2 * s0_size + 3) <= (m_val + 2) * s_size
                and bool(ll_b0 > log2_arb(log2_arb(ovh_per_s).max(arb(1))) + 400)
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
                if not bool(log2_arb(arb(m_val).log().max(arb(1))) < ll_top):
                    ind_ok = False
                if n_val >= 2:
                    ll_child = log2_log2_single_bound(n_val, n_val + 1, 1, t_sub)
                    if not bool(ll_child < ll_top):
                        ind_ok = False
                ovh_per_s = (
                    arb(2 * m_val).log()
                    + (n_val + 2 * s0_size + 3)
                    * (LN2 + arb((4**m_val) * ((m_val + 1) ** 2)))
                ) / s_size
                if not bool(log2_arb(log2_arb(ovh_per_s)) + 400 < ll_top):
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
    # Evaluate log2(E_wt(r, A)) and log2(U(M)) recursively in 1024-bit flint.arb,
    # verifying strict monotonicity and exact base/step inequalities for r = 2..4, M = 2..5.
    c_ok = True
    ll_b231 = log2_log2_single_bound(2, 3, 1, 1)
    if not (bool(arb(52455) / 100 < ll_b231) and bool(ll_b231 < arb(52456) / 100)):
        c_ok = False
    tol_eq = arb(1) / 10**100
    a_grid = (arb(1), arb(5) / 2, arb(100))
    e_wt_vals: dict[tuple[int, int], arb] = {}
    for r_val in (2, 3, 4):
        for idx, a_val in enumerate(a_grid):
            ln_a = a_val.log()
            val = log2_e_wt(r_val, ln_a)
            e_wt_vals[(r_val, idx)] = val
            # Base/step inequality: E_wt(r, A) >= B(r, r+1, 1, 1)*(1 + ln A) + ln(r A^2)
            b_log2 = arb(log2_single_bound(r_val, r_val + 1, 1, 1))
            term_b = b_log2 + log2_arb(1 + ln_a)
            lhs_min = log2_add(
                term_b,
                log2_arb(arb(r_val).log() + 2 * ln_a),
            )
            if r_val == 2:
                # r = 2: branch2 == lhs_min dominates branch1 = 3 ln(2 A), and 144*(1+ln A) < E_wt(2, A)
                branch1 = log2_arb(3 * (LN2 + ln_a))
                if not (
                    bool(lhs_min > branch1)
                    and val.overlaps(lhs_min)
                    and bool(abs(val - lhs_min) < tol_eq)
                    and bool(log2_arb(144 * (1 + ln_a)) < val)
                ):
                    c_ok = False
            else:
                # r >= 3: branch1 = log2_add(term_b, log2(ln r + 4 ln A)) >= lhs_min by monotonicity
                # in the second summand, and E_wt(r, A) >= 2 r E_wt(r - 1, A'(r, A)).
                ln_ap = LN2 + ln_a + arb((4**r_val) * ((r_val + 1) ** 2)) * (1 + ln_a)
                step_rhs = log2_arb(arb(2 * r_val)) + log2_e_wt(r_val - 1, ln_ap)
                extra_ge = idx == 0 or bool(
                    arb(r_val).log() + 4 * ln_a > arb(r_val).log() + 2 * ln_a
                )
                if not (
                    extra_ge
                    and (bool(val >= lhs_min) or val.overlaps(lhs_min))
                    and bool(val > step_rhs)
                    and bool(val > e_wt_vals[(r_val - 1, idx)])
                ):
                    c_ok = False
            if idx > 0 and not bool(val > e_wt_vals[(r_val, idx - 1)]):
                c_ok = False

    u_vals = {m_val: log2_u_bound(m_val) for m_val in (2, 3, 4, 5)}
    if u_vals[2] != 0:
        c_ok = False
    for m_val in (3, 4, 5):
        # Strict monotonicity U(M) > U(M - 1) and both recursive branches satisfied
        b_log2 = arb(log2_single_bound(m_val - 1, m_val, 1, 1))
        br1 = log2_add(
            log2_arb(2 * m_val + 3 + arb(m_val).log()),
            b_log2 + log2_arb(1 + arb(6).log()),
        )
        prev = u_vals[m_val - 1]
        br2 = prev + log2_add(
            log2_arb(1 + arb(m_val).log()),
            log2_arb(arb(2 * (m_val**2) * (2 + (4 ** (m_val - 1)) * (m_val**2))))
            + prev,
        )
        if not (
            bool(u_vals[m_val] > prev)
            and bool(br1 > br2)
            and u_vals[m_val].overlaps(br1)
            and bool(abs(u_vals[m_val] - br1) < tol_eq)
            and bool(u_vals[m_val] > br2)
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
    for n_eps in range(n_max):
        ll_sub = log2_log2_single_bound(2, 3, 1, n_eps)
        ll_abc = arb(12 * n_eps + 90)
        if n_eps <= 39:
            if not bool(ll_abc + arb(1) / 2 < ll_sub):
                crossover_ok = False
        elif not bool(ll_sub + arb(1) / 2 < ll_abc):
            crossover_ok = False
    e0 = log2_single_bound(2, 3, 1, 0)
    e1 = log2_single_bound(2, 3, 1, 1)
    chk.check(
        'Clause (d): L13637 < L13653 for 0 <= n_eps <= 39 and L13653 < L13637 for n_eps >= 40 (exact E0, E1)',
        crossover_ok
        and bool(arb(514457) / 1000 < ll_sub_0)
        and bool(ll_sub_0 < arb(514458) / 1000)
        and bool(arb(543642) / 1000 < ll_sub_9)
        and bool(ll_sub_9 < arb(543643) / 1000)
        and bool(arb(559040) / 1000 < ll_sub_39)
        and bool(ll_sub_39 < arb(559041) / 1000)
        and bool(arb(559253) / 1000 < ll_sub_40)
        and bool(ll_sub_40 < arb(559254) / 1000)
        and e0 == (96**76) * (2**7) * (1**6) * (2**7)
        and e1 == (96**76) * (2**7) * (2**6) * (3**7),
    )

    # 8. Clause (d): L4771 (Z) slack and Z_a integral Dset non-vacuity
    slack_z_01 = -1 + log2_arb(arb(7 * 183)) + (arb(1) / 10) * log2_arb(arb(183))
    dset_hits: list[tuple[int, int]] = []
    for a_val in range(1, 30):
        num = 7 * (3 ** (3 * a_val + 2) - 1)
        if num % 22 == 0:
            za = num // 22
            v2_za = v2(za)
            if v2_za in (2, 3):
                dset_hits.append((a_val, v2_za))
    chk.check(
        f'Clause (d): L4771 (Z) slack <= 11 at eps=0.1 ({float(slack_z_01.mid()):.3f}) and Z_a Dset non-vacuous ({len(dset_hits)} hits)',
        bool(slack_z_01 < 11) and len(dset_hits) > 0,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
