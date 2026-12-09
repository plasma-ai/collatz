#!/usr/bin/env python3
"""Exact integer and Fraction verification suite for L13697.

Verifies:
  1. Master Elimination Lemma constants, Condition (1) (sqrt(3) < 2), and
     4^m (m + 1)^2 < B(m, m + 1, 1, 1) domination.
  2. Double-exponential inversion for both 5 * Pi(rho) and 7 * Pi(rho) at
     R >= 2^(2^(10^4)).
  3. Separated t = 0 merge branches for even rational starts (P_0 + q and
     |I_0| = e).
  4. Exact gap, individual-even-step, and terminal-gap identities across 9
     diverse rational families including L13582(3) witness y_0 = 32768/5921.
  5. 1-circuit non-(V2) rational cycle periodicity and linear log_2 P_0 scaling.
"""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256
LN2 = arb(2).log()
ALPHA = arb(3).log() / LN2


def log2_arb(val: arb) -> arb:
    """Return certified base-2 logarithm of positive ball val."""
    return val.log() / LN2


def floor_arb(val: arb) -> int:
    """Return certified floor of ball val, raising if val straddles an integer."""
    res = val.floor().unique_fmpz()
    if res is None:
        msg = f'ambiguous integer floor for {val}'
        raise ValueError(msg)
    return int(res)


def log2_log2_b(r_v: int, big_r: int, d_v: int, n_v: int) -> arb:
    """Return certified log2(log2(B(r, R, d, n))) for L13653 singleBound."""
    fl_v = ((d_v + 1) * (n_v + 1)).bit_length()
    return (
        (3 * r_v + 70) * log2_arb(arb(16 * (r_v + big_r + 1)))
        + 7 * log2_arb(arb(d_v + 1))
        + 6 * log2_arb(arb(n_v + 1))
        + 7 * log2_arb(arb(fl_v))
    )


def shortcut_t_rational(x_val: Fraction) -> Fraction:
    """Shortcut Collatz map on positive rationals with odd denominator."""
    if x_val.numerator % 2 == 0:
        return Fraction(x_val.numerator // 2, x_val.denominator)
    return Fraction(3 * x_val.numerator + x_val.denominator, 2 * x_val.denominator)


def main(argv: list[str] | None = None) -> int:
    """Run the L13697 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13697: effective bounded-gap (RF_{c_0}) and all-rational gap floor.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13697 checks [{"quick" if quick else "full"}]')

    c0 = 1 - 1 / ALPHA

    # 1. Constants and Condition (1)
    k_u = (1 + arb(6).log()) / LN2
    k_rf = (1 + 1 / ALPHA) * k_u
    chk.check(
        'Clause (a) exact constants (1 + ln 6)/ln 2 = 4.027657... < 4.03 and k_rf = 6.568826... < 7',
        bool(arb(40276) / 10**4 < k_u)
        and bool(k_u < arb(40277) / 10**4)
        and bool(arb(65688) / 10**4 < k_rf)
        and bool(k_rf < arb(65689) / 10**4),
    )

    dom_ok = bool(arb(3).sqrt() < 2)
    for m_v in range(2, 20):
        ll_b = log2_log2_b(m_v, m_v + 1, 1, 1)
        lhs_ll = log2_arb(log2_arb(arb((4**m_v) * ((m_v + 1) ** 2))))
        if not bool(lhs_ll < ll_b):
            dom_ok = False
    chk.check(
        'Lemma 1 Condition (1) (sqrt(3) < 2) and 4^m (m + 1)^2 < B(m, m + 1, 1, 1) for m = 2..19',
        dom_ok,
    )

    sum_dom_ok = all(
        bool(log2_log2_b(2 * rho + 1, 2 * rho + 2, 1, 1) > 500) for rho in range(1, 20)
    )
    chk.check(
        'Clause (b) top-factor domination B(2*rho + 1, 2*rho + 2, 1, 1) > 2^(2^500) -> N <= 5 * Pi(rho) * (1 + log_2 P_0)',
        sum_dom_ok,
    )

    # 2. Double-exponential inversion for 5 * Pi(rho) and 7 * Pi(rho)
    inv_ok = True
    for l_val in (10**4, 2 * 10**4, 10**5, 10**6, 10**9, 10**15):
        l_arb = arb(l_val)
        rho = floor_arb(l_arb / (7 * log2_arb(l_arb)))
        if rho < 100:
            inv_ok = False
        ll_b_max = log2_log2_b(2 * rho + 1, 2 * rho + 2, 1, 1)
        if not bool(ll_b_max + log2_arb(arb(2 * rho + 2)) + 1 < l_arb):
            inv_ok = False
        if not bool(ll_b_max + log2_arb(arb(2 * rho + 3)) < l_arb):
            inv_ok = False
    chk.check(
        'Clauses (c)-(d) double-exponential inversion for both 5 * Pi(rho) and 7 * Pi(rho) at L >= 10^4',
        inv_ok,
    )

    # 3. Separated t = 0 merge regression checks for even starts
    even_cases = [
        (Fraction(2, 3), 1),
        (Fraction(2, 1001), 1),
        (Fraction(4, 7), 2),
        (Fraction(16, 15), 4),
        (Fraction(2, 3), 5),
    ]
    k_u2 = (1 + arb(12).log()) / LN2
    even_merge_ok = bool(arb(50276) / 10**4 < k_u2) and bool(k_u2 < arb(50277) / 10**4)
    even_rescue_ok = True
    for x0, n_ev in even_cases:
        q_v = x0.denominator
        a0 = x0.numerator
        p0 = a0 + q_v
        traj = [x0]
        for _ in range(n_ev):
            traj.append(shortcut_t_rational(traj[-1]))
        par = [traj[t_i].numerator % 2 for t_i in range(n_ev)]
        ev_times = [idx for idx, b_v in enumerate(par) if b_v == 0]
        e_cnt = len(ev_times)
        if a0 % 2 != 0 or e_cnt < 1 or ev_times[0] != 0:
            even_merge_ok = False
        ev_terms: dict[tuple[int, int], int] = {(0, n_ev - e_cnt): p0}
        for k_idx, tk in enumerate(ev_times):
            bk = (n_ev - e_cnt) - tk + k_idx
            ev_terms[(tk, bk)] = ev_terms.get((tk, bk), 0) + q_v
        if (
            ev_terms[(0, n_ev - e_cnt)] != p0 + q_v
            or not (p0 < p0 + q_v < 2 * p0)
            or len(ev_terms) != e_cnt
        ):
            even_merge_ok = False
        pn_v = int((traj[n_ev] + 1) * q_v)
        lhs_v = (2**n_ev) * pn_v
        rhs_v = sum(c_v * (2**a_v) * (3**b_v) for (a_v, b_v), c_v in ev_terms.items())
        if lhs_v != rhs_v:
            even_merge_ok = False
        if e_cnt == 1:
            if p0 + q_v >= 2 * p0:
                even_rescue_ok = False
        elif not bool(log2_log2_b(e_cnt + 1, e_cnt + 2, 1, 1) > 500):
            even_rescue_ok = False
    chk.check(
        'Clause (a) even-start (t_1 = 0) merge gives coeff P_0 + q in (P_0, 2 P_0) and |I_0| = e',
        even_merge_ok,
    )
    chk.check(
        'Clause (a) even-start rescue bound holds for both e = 1 and e >= 2 (drops top B factor)',
        even_rescue_ok,
    )

    # 4. Exact gap, individual-even-step, and terminal-gap identities across 9 rational families
    test_rationals = [
        Fraction(26847, 5921),
        Fraction(4, 7),
        Fraction(1, 5),
        Fraction(3**41 - 2**41, 2**65 - 3**41),
        Fraction(2**10, 2**30 + 1),
        Fraction(27, 1),
        Fraction(31, 1),
        Fraction(5, 3),
        Fraction(16, 15),
    ]
    horizons = [1, 5, 17, 98] if quick else [1, 5, 17, 45, 98, 120]
    max_h = max(horizons)
    gap_id_ok = True
    ev_id_ok = True
    witness_ok = False
    for x0 in test_rationals:
        q_v = x0.denominator
        a0 = x0.numerator
        p0 = a0 + q_v
        if q_v % 2 != 1 or math.gcd(a0, q_v) != 1:
            gap_id_ok = False
        traj = [x0]
        for _ in range(max_h):
            traj.append(shortcut_t_rational(traj[-1]))
        if x0 == Fraction(26847, 5921):
            e98 = sum(1 for t_i in range(98) if traj[t_i].numerator % 2 == 0)
            ratio = (98 * c0 - e98) / (1 + log2_arb(arb(p0)))
            witness_ok = e98 == 20 and bool(ratio > arb(10105) / 10**4)
        for n_h in horizons:
            par = [traj[t_i].numerator % 2 for t_i in range(n_h)]
            e_cnt = sum(1 for b_v in par if b_v == 0)
            gaps: list[tuple[int, int, int]] = []
            t_cur = 0
            ev_before = 0
            while t_cur < n_h:
                if par[t_cur] == 0:
                    sig = t_cur
                    while t_cur < n_h and par[t_cur] == 0:
                        t_cur += 1
                    g_len = t_cur - sig
                    gaps.append((sig, g_len, ev_before))
                    ev_before += g_len
                else:
                    t_cur += 1
            yn_v = traj[n_h] + 1
            pn_v = int(yn_v * q_v)
            lhs_v = (2**n_h) * pn_v
            rhs_v = (3 ** (n_h - e_cnt)) * p0
            terms: dict[tuple[int, int], int] = {(0, n_h - e_cnt): p0}
            for sig, g_len, j_ev in gaps:
                o_gam = (n_h - e_cnt) - (sig - j_ev)
                if o_gam < 0 or sig + g_len + o_gam > n_h:
                    gap_id_ok = False
                rhs_v += q_v * (2**sig) * (3**o_gam) * (2**g_len - 1)
                terms[(sig + g_len, o_gam)] = terms.get((sig + g_len, o_gam), 0) + q_v
                terms[(sig, o_gam)] = terms.get((sig, o_gam), 0) - q_v
            if (
                lhs_v != rhs_v
                or lhs_v < (3 ** (n_h - e_cnt)) * p0
                or any(abs(c_v) > p0 for c_v in terms.values())
            ):
                gap_id_ok = False

            ev_times = [idx for idx, b_v in enumerate(par) if b_v == 0]
            rhs_ev = (3 ** (n_h - e_cnt)) * p0
            for k_idx, tk in enumerate(ev_times):
                bk = (n_h - e_cnt) - tk + k_idx
                if bk < 0 or tk + bk >= n_h:
                    ev_id_ok = False
                rhs_ev += q_v * (2**tk) * (3**bk)
            if lhs_v != rhs_ev:
                ev_id_ok = False

            if gaps and gaps[-1][0] + gaps[-1][1] == n_h:
                s0, _g_end, e_star = gaps[-1]
                a_s0 = int(traj[s0] * q_v)
                lhs_term = (2**s0) * a_s0
                rhs_term = (3 ** (s0 - e_star)) * p0 - q_v * (2**s0)
                for sig, g_len, j_ev in gaps[:-1]:
                    o_star = (s0 - e_star) - (sig - j_ev)
                    rhs_term += q_v * (2**sig) * (3**o_star) * (2**g_len - 1)
                if (
                    a_s0 < 1
                    or lhs_term % (2**n_h) != 0
                    or lhs_term != rhs_term
                    or s0 - e_star != n_h - e_cnt
                ):
                    gap_id_ok = False
    chk.check(
        'Clauses (a)-(b) exact gap and terminal-gap identities with |c_i| <= P_0 across 9 rational families',
        gap_id_ok,
    )
    chk.check(
        'Clause (a) exact individual-even-step identity across 9 rational families',
        ev_id_ok,
    )
    chk.check(
        'Control L13582(3) witness y_0 = 32768/5921: E_98 = 20 and ratio = 1.0105... > 1',
        witness_ok,
    )

    # 5. 1-circuit rational cycle optimality (including reduced gcd > 1 case u=2, g=4)
    cyc_ok = True
    for u_v, g_v in [(1, 2), (1, 10), (2, 4), (3, 2), (5, 4), (41, 24)]:
        n_per = u_v + g_v
        num_unred = 3**u_v - 2**u_v
        den = 2**n_per - 3**u_v
        if den <= 0:
            continue
        g_red = math.gcd(num_unred, den)
        x_cyc = Fraction(num_unred, den)
        p0_cyc = x_cyc.numerator + x_cyc.denominator
        if p0_cyc != (2**u_v) * (2**g_v - 1) // g_red:
            cyc_ok = False
        cur = x_cyc
        for _ in range(n_per):
            cur = shortcut_t_rational(cur)
        if cur != x_cyc or not (
            p0_cyc < (1 << n_per)
            and bool(arb(n_per) < (1 + ALPHA) * log2_arb(arb(p0_cyc)) + 1)
        ):
            cyc_ok = False
    chk.check(
        'Clause (c) 1-circuit non-(V2) rational cycles verify reduced P_0 and log_2 P_0 < n < (1 + alpha) log_2 P_0 + 1',
        cyc_ok,
    )

    print(f'Completed L13697 checks in {time.time() - t0:.2f}s.')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
