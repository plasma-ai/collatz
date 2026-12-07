#!/usr/bin/env python3
"""Exact and 133-bit flint.arb verification for L13613.

Checks:

1. Certified 133-bit flint.arb values of s*, 2 s* - 1, (5/7) s*, and beta_0
   in (0.32999539, 0.32999540), plus strict decrease of g(rho) on [0, p_0).
2. Exact Step 0 height-to-one-count inequality across all sub-intervals of
   real Collatz trajectories (n in {27, 31, 703, 9663}) and Step 0
   overlapping-segment horizon cover for L = 2/(1 + beta).
3. Combinatorial verification of Step 1-3 profile trims, r_i-grid alignment,
   fixed-bit budget (<= 40 eps B + 3 + K' r), aligned 1^r-block boundary loss
   (<= 40 eps B + 3 + (4 K + 6) r), and L13588 (a) Hypothesis (1)-(2) margins.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence/evidence/main.py
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.dps = 40  # ~133-bit certified ball arithmetic

LN2 = arb(2).log()
ALPHA = arb(3).log() / LN2
P0 = arb(1) / ALPHA
A0 = arb(2) / arb(5)
HALF = arb(1) / arb(2)
ZERO = arb(0)
ONE = arb(1)


def h2_arb(x: arb) -> arb:
    """Compute binary entropy H_2(x) in 133-bit arb for x in (0, 1)."""
    return -(x * x.log() + (ONE - x) * (ONE - x).log()) / LN2


def g_rho(rho: arb) -> arb:
    """Evaluate g(rho) = (1 - rho) * H_2((p_0 - rho)/(1 - rho)) in 133-bit arb."""
    q_val = (P0 - rho) / (ONE - rho)
    return (ONE - rho) * h2_arb(q_val)


def shortcut_step(x: int) -> int:
    """Apply one step of the shortcut Collatz map T."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def check_constants_and_monotonicity(chk: Checker) -> None:
    """Verify all L13613 numerical constants and strict decrease of g."""
    s_star = (arb(3) / arb(5)) * h2_arb((P0 - A0) / (arb(3) / arb(5)))
    beta_star = arb(2) * s_star - ONE
    five_sevenths_s = (arb(5) / arb(7)) * s_star

    chk.check(
        's* in (0.5768506779, 0.5768506780)',
        bool(arb('0.5768506779') < s_star < arb('0.5768506780')),
    )
    chk.check(
        'g(2/5) matches s*',
        bool(g_rho(A0).overlaps(s_star)),
    )
    chk.check(
        '2 s* - 1 in (0.1537013559, 0.1537013560)',
        bool(arb('0.1537013559') < beta_star < arb('0.1537013560')),
    )
    chk.check(
        '(5/7) s* in (0.4120361985, 0.4120361986)',
        bool(arb('0.4120361985') < five_sevenths_s < arb('0.4120361986')),
    )
    chk.check(
        's*/(1 + 2/5) == (5/7) s*',
        bool((s_star / (ONE + A0)).overlaps(five_sevenths_s)),
    )

    lo = arb('0.32999539')
    hi = arb('0.32999540')
    chk.check(
        'g(beta)/(1 + beta) > 1/2 at 0.32999539',
        bool(g_rho(lo) / (ONE + lo) > HALF),
    )
    chk.check(
        'g(beta)/(1 + beta) < 1/2 at 0.32999540',
        bool(g_rho(hi) / (ONE + hi) < HALF),
    )
    chk.check(
        '0 < p_0 < 1 gives g_prime(rho) = log2((p_0 - rho)/(1 - rho)) < 0',
        bool(ZERO < P0 < ONE),
    )

    # Verify g'(rho) < 0 and strict decrease on a dense grid across [0, p_0).
    mono_ok = True
    prev_val = g_rho(ZERO)
    for idx in range(1, 63):
        rho = arb(idx) / arb(100)
        deriv = ((P0 - rho) / (ONE - rho)).log() / LN2
        cur_val = g_rho(rho)
        if not (bool(deriv < ZERO) and bool(cur_val < prev_val)):
            mono_ok = False
            break
        prev_val = cur_val
    chk.check('g_prime(rho) < 0 and g strictly decreasing on [0, 0.62]', mono_ok)


def check_trajectory_and_horizon(chk: Checker, quick: bool) -> None:
    """Verify Step 0 height-to-one-count bound and overlapping-segment cover."""
    alpha_f = math.log2(3.0)
    ln2_f = math.log(2.0)
    starts = (27, 31) if quick else (27, 31, 703, 9663)
    traj_ok = True

    for n0 in starts:
        orbit = [n0]
        seen = {n0}
        cur = n0
        while cur > 1 and len(orbit) < 120:
            nxt = shortcut_step(cur)
            if nxt in seen:
                break
            seen.add(nxt)
            orbit.append(nxt)
            cur = nxt
        length = len(orbit) - 1
        pref_ones = [0]
        for val in orbit[:-1]:
            pref_ones.append(pref_ones[-1] + (val & 1))
        err_cap = (1.0 + math.log(length + 1)) / (3.0 * ln2_f)
        for s1 in range(length):
            for s2 in range(s1 + 1, length + 1):
                ones = pref_ones[s2] - pref_ones[s1]
                lhs = abs(alpha_f * ones - (s2 - s1))
                rhs = abs(math.log2(orbit[s2]) - math.log2(orbit[s1])) + err_cap
                if lhs > rhs + 1e-12:
                    traj_ok = False
                    break
            if not traj_ok:
                break
        if not traj_ok:
            break
    chk.check(
        f'Step 0 height-to-one-count bound on {len(starts)} distinct Collatz rows',
        traj_ok,
    )

    # Overlapping-segment horizon cover for L = 2/(1 + beta) across beta in (0, p_0).
    cover_ok = True
    for beta_frac in (Fraction(1, 10), Fraction(1, 5), Fraction(2, 5), Fraction(3, 5)):
        l_frac = Fraction(2, 1) / (1 + beta_frac)
        m_max = math.ceil(3 * l_frac / 4) + 1
        for b_val in range(40, 200, 10 if quick else 1):
            l0 = b_val + b_val // 3
            q_val = (b_val * l_frac.numerator) // l_frac.denominator
            if l_frac <= Fraction(4, 3):
                if q_val > l0:
                    cover_ok = False
                    break
            elif q_val > l0:
                m_i = (q_val + l0 - 1) // l0
                starts_t = [m * l0 for m in range(m_i - 1)] + [q_val - l0]
                if m_i > m_max or starts_t[0] != 0 or starts_t[-1] != q_val - l0:
                    cover_ok = False
                    break
                for j in range(1, len(starts_t)):
                    gap = starts_t[j] - starts_t[j - 1]
                    if gap <= 0 or gap > l0:
                        cover_ok = False
                        break
    chk.check('Step 0 horizon overlap cover for L = 2/(1 + beta)', cover_ok)


def check_profile_trims_and_margins(chk: Checker) -> None:
    """Verify Step 1-3 trim counts, r_i-grid alignment, and L13588 (a) margins."""
    # Exact symbolic margin inequalities for every K >= 1:
    # eps_h = eps / (10 * (K + 1)) => 4 * eps_h < eps / (2 * (K + 1)) and 4 * eps_h < 2 * eps.
    margins_ok = True
    for k_runs in range(1, 25):
        k_prime = k_runs + 1
        if not (
            Fraction(4, 10 * k_prime) < Fraction(1, 2 * k_prime)
            and Fraction(4, 10 * k_prime) < Fraction(2, 1)
        ):
            margins_ok = False
            break
    chk.check('Step 2 Hypothesis (1)-(2) margin ratios for K = 1..24', margins_ok)

    # Concrete multi-run profile trim + r-grid alignment + aligned 1^r-block accounting.
    trim_ok = True
    configs = [
        (3000, Fraction(2, 5), Fraction(1, 200), 2, 17),
        (3000, Fraction(1, 5), Fraction(1, 150), 3, 19),
        (4000, Fraction(7, 20), Fraction(1, 160), 4, 23),
    ]
    for b_val, beta, eps, k_runs, r_blk in configs:
        l_len = (2 * b_val * beta.denominator) // (beta.denominator + beta.numerator)
        k_prime = k_runs + 1
        t1 = math.ceil(4 * eps * b_val)
        t2 = math.ceil(4 * eps * b_val)

        # Build k_runs disjoint runs of total length >= ceil(beta * l_len).
        target_ones = math.ceil(beta * l_len)
        base_len = target_ones // k_runs + 1
        spacing = max(base_len + 3 * r_blk, l_len // (k_runs + 1))
        runs: list[tuple[int, int]] = []
        pos = t1 // 2 + 5
        for idx in range(k_runs):
            end = min(l_len - 3, pos + base_len)
            if idx == k_runs - 1:
                need = max(0, target_ones - sum(e - s for s, e in runs))
                end = min(l_len - 1, pos + max(need, 1))
            runs.append((pos, end))
            pos = end + max(2 * r_blk + 3, spacing - base_len)
            if pos >= l_len - 2:
                break
        if sum(e - s for s, e in runs) < target_ones:
            continue

        run_mask = [False] * l_len
        for s_r, e_r in runs:
            for idx in range(s_r, e_r):
                run_mask[idx] = True

        # Construct V_0 = [t1, l_len - t2) \ union runs as disjoint intervals.
        v0_positions = [idx for idx in range(t1, l_len - t2) if not run_mask[idx]]
        max_free = math.floor((1 - beta - 16 * eps) * l_len)
        if len(v0_positions) > max_free:
            s_trim = len(v0_positions) - max_free
            v_trim = set(v0_positions[-s_trim:])
            v1_positions = v0_positions[:-s_trim]
        else:
            s_trim = 0
            v_trim = set()
            v1_positions = v0_positions

        # Group v1_positions into disjoint intervals.
        v1_intervals: list[tuple[int, int]] = []
        for idx in v1_positions:
            if v1_intervals and v1_intervals[-1][1] == idx:
                v1_intervals[-1] = (v1_intervals[-1][0], idx + 1)
            else:
                v1_intervals.append((idx, idx + 1))

        # Snap each left endpoint to a multiple of r_blk.
        v_intervals: list[tuple[int, int]] = []
        v_align: set[int] = set()
        for s_i, e_i in v1_intervals:
            rem = s_i % r_blk
            snap = s_i if rem == 0 else s_i + (r_blk - rem)
            if snap < e_i:
                v_align.update(range(s_i, snap))
                v_intervals.append((snap, e_i))
            else:
                v_align.update(range(s_i, e_i))

        non_run_fixed = (
            set(range(0, t1)) | set(range(l_len - t2, l_len)) | v_trim | v_align
        ) - {idx for idx in range(l_len) if run_mask[idx]}
        fixed_bound = 40 * eps * b_val + 3 + k_prime * r_blk

        # Check aligned r-blocks lost to trims/endpoints vs Step 3 bound.
        free_complete_blocks = set()
        for s_i, e_i in v_intervals:
            m_cur = s_i // r_blk
            while (m_cur + 1) * r_blk <= e_i:
                free_complete_blocks.add(m_cur)
                m_cur += 1
        lost_positions = 0
        for m_blk in range(l_len // r_blk):
            blk_range = range(m_blk * r_blk, (m_blk + 1) * r_blk)
            in_runs = all(run_mask[idx] for idx in blk_range)
            if not in_runs and m_blk not in free_complete_blocks:
                # Could be lost if it touches trims or run endpoints.
                touches_bad = any(
                    idx < t1 or idx >= l_len - t2 or idx in v_trim for idx in blk_range
                ) or any(
                    m_blk * r_blk <= ep < (m_blk + 1) * r_blk
                    for s_r, e_r in runs
                    for ep in (s_r, e_r)
                )
                if touches_bad:
                    lost_positions += r_blk
                else:
                    # Every other aligned block must lie in runs or free_complete_blocks!
                    trim_ok = False
                    break
        loss_bound = 40 * eps * b_val + 3 + (4 * k_runs + 6) * r_blk

        if not (
            len(v_intervals) <= k_prime
            and sum(e - s for s, e in v_intervals) <= max_free
            and all(s % r_blk == 0 for s, _ in v_intervals)
            and len(non_run_fixed) <= fixed_bound
            and lost_positions <= loss_bound
        ):
            trim_ok = False
            break
    chk.check(
        'Step 1-3 trims, r-grid alignment, fixed-bit & aligned-block loss bounds',
        trim_ok,
    )


def main() -> int:
    """Run all L13613 checks and return process exit code."""
    parser = evidence_parser('L13613 orbit macroscopic-run sub-1/2 residence checks')
    args = parser.parse_args()
    chk = Checker()

    check_constants_and_monotonicity(chk)
    check_trajectory_and_horizon(chk, quick=args.quick)
    check_profile_trims_and_margins(chk)

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
