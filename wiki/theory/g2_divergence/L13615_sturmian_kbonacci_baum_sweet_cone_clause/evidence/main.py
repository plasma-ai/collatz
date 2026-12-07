#!/usr/bin/env python3
"""Exact int and Fraction verification for L13615.

Checks:

1. Sturmian almost-commutation s_n s_(n-1) vs s_(n-1) s_n and characteristic
   prefix match across 7 continued-fraction families.
2. Exact Fraction certification of characteristic Sturmian Branch 1/2
   dominance, floors 0.0234 / 0.0390 / 0.0675 / 0.1238, finite-shift floor
   0.0113, and unequal-weight stress test across 7 slopes x 5 weight ratios.
3. All-Sturmian overlap lemma check across 7 slopes x 19 intercepts x
   L in [30, 220] (all >= 7/29) and exact kappa = 1 floor 0.0347.
4. Synthetic unequal-stride Fibonacci cone-clause candidate exact divisibility.
5. k-bonacci (k = 3, 4, 5, 6) index-0 overlap and w_(n+1) < 2 w_n checks,
   Baum-Sweet [5*2^m, 6*2^m) zero-run and 0.0158 floor checks, and
   Rudin-Shapiro bounded-overlap control (= 11).

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13615_sturmian_kbonacci_baum_sweet_cone_clause/evidence/main.py
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction

from tools import Checker, evidence_parser

ALPHA_HI = Fraction(485, 306)
DELTA_HI = ALPHA_HI - 1
BP_OVER_P = Fraction(11, 10000)


def cf_to_fraction(cf: list[int]) -> Fraction:
    """Evaluate a finite continued fraction [0; a_1, ..., a_k] as a Fraction."""
    num, den = 0, 1
    for a_val in reversed(cf):
        num, den = den, a_val * den + num
    return Fraction(num, den)


def standard_sturmian_words(cf: list[int]) -> list[str]:
    """Build standard words s_0, s_1, ..., s_k for [0; a_1, ...] with a_1 >= 2."""
    s_prev1 = '0'
    s_cur = '0' * (cf[0] - 1) + '1'
    words = [s_prev1, s_cur]
    for a_val in cf[1:]:
        nxt = s_cur * a_val + s_prev1
        words.append(nxt)
        s_prev1, s_cur = s_cur, nxt
    return words


def baum_sweet(num: int) -> int:
    """Return the n-th Baum-Sweet bit (1 iff no odd-length maximal 0-run)."""
    if num == 0:
        return 1
    return 0 if any(len(run) % 2 == 1 for run in bin(num)[2:].split('1')) else 1


def check_characteristic_sturmian(chk: Checker, quick: bool) -> None:
    """Verify almost-commutation, certified floors, shifts, and unequal weights."""
    cf_tests: list[tuple[str, list[int]]] = [
        ('Fib', [2] + [1] * 12),
        ('Silver', [2] * 8),
        ('Large a1', [7] + [1] * 10),
        ('Huge a1', [15, 1, 2, 1, 1, 1, 1]),
        ('Edge n=2', [2, 4, 1, 1, 1, 1, 1]),
        ('Big jump', [3, 1, 12, 1, 2, 1]),
        ('Mixed', [4, 2, 1, 3, 1, 5, 1]),
    ]

    comm_ok = True
    for _, cf in cf_tests:
        words = standard_sturmian_words(cf)
        theta = cf_to_fraction([*cf, 1, 1, 1, 1, 1])
        for idx in range(1, min(len(words), 9)):
            sn, snm1 = words[idx], words[idx - 1]
            u1, u2 = sn + snm1, snm1 + sn
            l_comm = len(sn) + len(snm1) - 2
            if not (
                u1[:l_comm] == u2[:l_comm]
                and u1[l_comm:] == u2[l_comm:][::-1]
                and u1[l_comm] != u1[l_comm + 1]
                and sn.startswith(snm1)
            ):
                comm_ok = False
                break
            if len(sn) <= (120 if quick else 400):
                c_pref = ''.join(
                    str(math.floor((m + 2) * theta) - math.floor((m + 1) * theta))
                    for m in range(len(sn))
                )
                if c_pref != sn:
                    comm_ok = False
                    break
        if not comm_ok:
            break
    chk.check(
        'Sturmian almost-commutation and c_theta prefix across 7 CF families', comm_ok
    )

    # Certified exact Fraction constants for Branch 1/2 dominance, floors, and shifts.
    c0_3 = 1 + ALPHA_HI * 3 / (2 - ALPHA_HI)
    c1_3 = 1 + ALPHA_HI + (ALPHA_HI**2) * 3 / (2 - ALPHA_HI)
    c0_3c = Fraction(4, 1)
    c1_3c = 1 + 4 * ALPHA_HI
    c0_9 = 1 + ALPHA_HI * 9 / (8 - ALPHA_HI)
    c1_9 = 1 + ALPHA_HI + (ALPHA_HI**2) * 9 / (8 - ALPHA_HI)
    c0_9c = Fraction(16, 7)
    c1_9c = 1 + ALPHA_HI + Fraction(9, 7) * ALPHA_HI

    chk.check(
        'Branch 2 (r >= 9, 0.405 P) strictly dominated by Branch 1 (r = 3, 0.5 P)',
        c0_9 / Fraction(405, 1000) < 2 * c0_3
        and c1_9 / Fraction(405, 1000) < 2 * c1_3
        and c0_9c / Fraction(405, 1000) < 2 * c0_3c
        and c1_9c / Fraction(405, 1000) < 2 * c1_3c,
    )

    sturm_all_gen = (1 - 2 * c0_3 * BP_OVER_P) / (2 * c1_3)
    sturm_all_a0 = (1 - 2 * c0_3 * BP_OVER_P) / (2 * c0_3)
    sturm_crit_gen = (1 - 2 * c0_3c * BP_OVER_P) / (2 * c1_3c)
    sturm_crit_a0 = (1 - 2 * c0_3c * BP_OVER_P) / (2 * c0_3c)
    chk.check(
        'Characteristic Sturmian certified floors (0.0234 / 0.0390 / 0.0675 / 0.1238)',
        sturm_all_gen > Fraction(234, 10000)
        and sturm_all_a0 > Fraction(390, 10000)
        and sturm_crit_gen > Fraction(675, 10000)
        and sturm_crit_a0 > Fraction(1238, 10000),
    )

    shift_pre_coeff = 1 + 2 * c0_3 * DELTA_HI
    shift_z_coeff = 1 + 2 * c0_3 * ALPHA_HI
    shift_floor = (1 - shift_pre_coeff / 32 - 4 * c0_3 * BP_OVER_P) / shift_z_coeff
    chk.check(
        'Finite shift u_pre * c_theta (W_pre <= P/32) certified floor z/P > 0.0113',
        shift_pre_coeff < Fraction(1558, 100)
        and shift_z_coeff < Fraction(4049, 100)
        and shift_floor > Fraction(113, 10000),
    )

    # Direct unequal-weight branch stress test across 7 slopes x 5 weight ratios.
    weight_pairs = (
        [(1, 1), (1, 7), (13, 2)]
        if quick
        else [(1, 1), (1, 7), (13, 2), (25, 3), (3, 19)]
    )
    stress_ok = True
    for _, cf in cf_tests:
        words = standard_sturmian_words(cf)
        long_w = words[-1]
        for lam0, lam1 in weight_pairs:
            ws = [s.count('0') * lam0 + s.count('1') * lam1 for s in words]
            pref_w = [0]
            for ch in long_w:
                pref_w.append(pref_w[-1] + (lam0 if ch == '0' else lam1))
            w_max = pref_w[-1]
            w_lo = 20 * (lam0 + lam1) + 1
            if w_max <= w_lo + 10:
                continue
            step = max(1, (w_max - w_lo) // (15 if quick else 40))
            for w_avail in range(w_lo, w_max, step):
                idx = 0
                while idx + 1 < len(ws) and 2 * ws[idx + 1] < w_avail:
                    idx += 1
                if idx + 1 >= len(ws):
                    continue
                ok = False
                for k_cand in {idx} if idx == 0 else {idx, idx - 1}:
                    pat = words[k_cand]
                    p_len = len(pat)
                    p_wt = ws[k_cand]
                    if 2 * p_wt >= w_avail:
                        continue
                    m_idx = 0
                    while (
                        m_idx < len(long_w)
                        and long_w[m_idx] == pat[m_idx % p_len]
                        and pref_w[m_idx] < w_avail
                    ):
                        m_idx += 1
                    r_copies = (m_idx - 1) // p_len + 1
                    cov_wt = min(w_avail, pref_w[m_idx])
                    if (r_copies >= 3 and cov_wt * 2 >= w_avail) or (
                        r_copies >= 9 and cov_wt * 1000 >= 405 * w_avail
                    ):
                        ok = True
                        break
                if not ok:
                    stress_ok = False
                    break
            if not stress_ok:
                break
        if not stress_ok:
            break
    chk.check('Unequal-weight characteristic Sturmian branch stress test', stress_ok)


def check_all_sturmian_and_fibonacci(chk: Checker, quick: bool) -> None:
    """Verify all-Sturmian 7/29 overlap lemma, kappa=1 floor, and synthetic Fibonacci."""
    all_sturm_cfs: list[tuple[str, list[int]]] = [
        ('Fib', [2] + [1] * 15),
        ('Silver', [2] * 10),
        ('Edge n=0', [12] + [1] * 10),
        ('Edge n=1', [9, 1, 2, 1, 1, 1, 1, 1]),
        ('Edge n=2', [2, 5, 1, 2, 1, 1, 1, 1]),
        ('Liouville', [2, 1, 25, 1, 1, 1, 1]),
        ('Mixed', [3, 1, 1, 14, 1, 2, 1, 1]),
    ]
    gammas = (
        [Fraction(k, 7) for k in range(7)] + [Fraction(1, 1000), Fraction(999, 1000)]
        if quick
        else [Fraction(k, 17) for k in range(17)]
        + [Fraction(1, 1000), Fraction(999, 1000)]
    )
    l_max = 140 if quick else 220
    l_step = 15 if quick else 7

    ov_ok = True
    for _, cf in all_sturm_cfs:
        theta = cf_to_fraction(cf)
        qs = [1]
        q0, q1 = 0, 1
        for a_val in cf:
            q0, q1 = q1, a_val * q1 + q0
            qs.append(q1)
        for gamma in gammas:
            word = ''.join(
                str(math.floor((m + 1) * theta + gamma) - math.floor(m * theta + gamma))
                for m in range(l_max)
            )
            for l_len in range(30, l_max + 1, l_step):
                best_ov = 0
                for q_conv in qs:
                    if 2 * q_conv + 1 > l_len:
                        continue
                    cur = 0
                    best_run = 0
                    for m_idx in range(l_len - q_conv):
                        if word[m_idx] == word[m_idx + q_conv]:
                            cur += 1
                            if cur > best_run:
                                best_run = cur
                        else:
                            cur = 0
                    if best_run >= q_conv + 1:
                        best_ov = max(best_ov, best_run + q_conv)
                if Fraction(best_ov, l_len) < Fraction(7, 29):
                    ov_ok = False
                    break
            if not ov_ok:
                break
        if not ov_ok:
            break
    chk.check(
        'All-Sturmian overlap lemma >= 7/29 across slopes, intercepts, L >= 30', ov_ok
    )

    all_sturm_floor_k1 = (Fraction(7, 29) * Fraction(59, 60) - 8 * BP_OVER_P) / (
        4 * ALPHA_HI + Fraction(7, 29)
    )
    chk.check(
        'All-Sturmian kappa = 1 certified floor z/P > 0.0347',
        all_sturm_floor_k1 > Fraction(347, 10000),
    )

    # Synthetic unequal-stride Fibonacci cone candidate (B_0 stride (1,1), B_1 stride (2,2)).
    d_s, dp_s = 6, 3
    q_s = Fraction(2, 3)
    b0_terms = [(0, 0, 3)]
    b1_terms = [(0, 0, 5), (1, 1, 2)]
    f_map = {'0': 1, '1': 2}
    q_map = {'0': 1, '1': 2}
    b_map = {'0': b0_terms, '1': b1_terms}
    fib_words = standard_sturmian_words([2] + [1] * 8)
    fib_w = fib_words[7]

    terms_fib: list[tuple[int, int, int]] = []
    f_cur, q_cur = 0, 0
    block_starts: list[tuple[int, int, int]] = []
    for ch in fib_w:
        block_starts.append((f_cur, q_cur, d_s * f_cur + dp_s * q_cur))
        for dl, du, coeff in b_map[ch]:
            terms_fib.append((f_cur + dl, q_cur + du, coeff))
        f_cur += f_map[ch]
        q_cur += q_map[ch]

    f_v = sum(f_map[c] for c in fib_words[5])
    q_v = sum(q_map[c] for c in fib_words[5])
    k_v, t_v = d_s * f_v, dp_s * q_v
    w_ov = 2 * (k_v + t_v)
    p_fib = d_s * f_cur + dp_s * q_cur
    s_fib = sum(
        Fraction(c, 1) * (q_s ** (d_s * l_e)) * (Fraction(2, 1) ** (dp_s * u_e))
        for l_e, u_e, c in terms_fib
    )
    z_fib = (-s_fib.numerator * pow(s_fib.denominator, -1, 1 << p_fib)) % (1 << p_fib)
    if z_fib == 0:
        z_fib = 1 << p_fib
    u_v = sum(
        Fraction(c, 1) * (q_s ** (d_s * l_e)) * (Fraction(2, 1) ** (dp_s * u_e))
        for l_e, u_e, c in terms_fib
        if d_s * l_e + dp_s * u_e < k_v + t_v
    )
    v_rat = (Fraction(2, 1) ** t_v) * (q_s**k_v)
    l0_fib = (3**k_v) * (Fraction(z_fib, 1) * (1 - v_rat) + u_v)

    fib_ok = (
        fib_w.startswith(fib_words[5] * 2 + '0')
        and all(
            terms_fib[i][0] <= terms_fib[i + 1][0]
            and terms_fib[i][1] < terms_fib[i + 1][1]
            for i in range(len(terms_fib) - 1)
        )
        and block_starts[13][:2] == (f_v, q_v)
        and block_starts[26][:2] == (2 * f_v, 2 * q_v)
        and l0_fib.denominator == 1
        and int(l0_fib) % (1 << w_ov) == 0
    )
    chk.check('Synthetic unequal-stride Fibonacci candidate 2^W_ov | 3^k_V L_0', fib_ok)


def check_kbonacci_baum_sweet_and_rudin_shapiro(chk: Checker, quick: bool) -> None:
    """Verify k-bonacci overlaps/growth, Baum-Sweet runs/floor, and Rudin-Shapiro barrier."""
    kbon_ok = True
    for k_bon in (3, 4, 5, 6):
        rules = {str(i): '0' + str(i + 1) for i in range(k_bon - 1)}
        rules[str(k_bon - 1)] = '0'
        cur_s = '0'
        iterates = [cur_s]
        for _ in range(12 if quick else 13):
            cur_s = ''.join(rules[c] for c in cur_s)
            iterates.append(cur_s)
        n0 = k_bon + 1
        w_vec = [1 + 7 * i for i in range(k_bon)]
        ws = [sum(w_vec[int(ch)] for ch in word) for word in iterates]
        if not (
            (iterates[k_bon + 2] + iterates[k_bon + 1]).startswith(
                iterates[n0] * 2 + '0'
            )
            and iterates[-1].startswith(iterates[n0] * 2 + '0')
            and all(
                iterates[n] == ''.join(iterates[n - 1 - j] for j in range(k_bon))
                for n in range(k_bon, len(iterates) - 1)
            )
            and all(ws[n + 1] < 2 * ws[n] for n in range(n0, len(iterates) - 1))
        ):
            kbon_ok = False
            break
    chk.check(
        'k-bonacci (k = 3,4,5,6): T_(k+1)^2 * 0 prefix and w_(n+1) < 2 w_n', kbon_ok
    )

    bs_m_max = 9 if quick else 12
    bs_runs_ok = all(
        baum_sweet(x) == 0 for m in range(bs_m_max) for x in range(5 << m, 6 << m)
    )
    chk.check(f'Baum-Sweet all-zero runs [5*2^m, 6*2^m) for m < {bs_m_max}', bs_runs_ok)

    bs_floor_k1 = (Fraction(1, 12) - 6 * BP_OVER_P) / (3 * ALPHA_HI + Fraction(1, 12))
    chk.check(
        'Baum-Sweet kappa = 1 certified floor z/P > 0.0158',
        bs_floor_k1 > Fraction(158, 10000),
    )

    rs_len = 400 if quick else 1500
    rs = [0] * rs_len
    rs[0] = 1
    for idx in range(1, rs_len):
        rs[idx] = rs[idx // 2] if idx % 2 == 0 else ((-1) ** (idx // 2)) * rs[idx // 2]
    rs_word = ''.join('0' if val == 1 else '1' for val in rs)
    max_ov_rs = 0
    for i0 in range(len(rs_word)):
        for period in range(1, min(40, (len(rs_word) - i0) // 2 + 1)):
            if (
                rs_word[i0 : i0 + period] == rs_word[i0 + period : i0 + 2 * period]
                and i0 + 2 * period < len(rs_word)
                and rs_word[i0 + 2 * period] == rs_word[i0]
            ):
                ov = 2 * period + 1
                while (
                    i0 + ov < len(rs_word)
                    and rs_word[i0 + ov] == rs_word[i0 + (ov % period)]
                ):
                    ov += 1
                max_ov_rs = max(max_ov_rs, ov)
    chk.check(
        f'Rudin-Shapiro bounded-overlap control (max = 11 on {rs_len} symbols)',
        max_ov_rs == 11,
    )


def main() -> int:
    """Run all L13615 checks and return process exit code."""
    parser = evidence_parser(
        'L13615 Sturmian, k-bonacci, and Baum-Sweet cone-clause checks'
    )
    args = parser.parse_args()
    chk = Checker()

    check_characteristic_sturmian(chk, quick=args.quick)
    check_all_sturmian_and_fibonacci(chk, quick=args.quick)
    check_kbonacci_baum_sweet_and_rudin_shapiro(chk, quick=args.quick)

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
