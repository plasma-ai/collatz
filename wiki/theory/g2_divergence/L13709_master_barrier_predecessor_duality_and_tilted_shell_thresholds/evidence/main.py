#!/usr/bin/env python3
"""Exact Fraction and 100-dps mpmath.iv verification suite for L13709.

Verifies:
  1. 100-dps mpmath.iv downward-truncated thresholds: eta, Delta_(2,L),
     Delta_(20,L), bar_pi_L, p_c, 3x - 1 floor, and Cramer-Lundberg theta_* = 1.
  2. Basin-minimum congruence count 1 + floor((B_0 + 1) / 4), 3x + 5 witness
     m_Z = 3 < 19 = min(Z), and fertile odd parent existence in e in [2, 7].
  3. Exact Fraction j-averaged lift identity = 1 at L = 7.
  4. Exhaustive L = 14 dyadic-shell audit across 3x + 1, 3x - 1, and 3x + 5.
"""

from __future__ import annotations

import math
import time
from fractions import Fraction
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

mp: Any = _mp


def shortcut_step(x: int, c_val: int) -> int:
    """Shortcut map (3x + c_val)/2 for odd x and x/2 for even x."""
    if x % 2 == 0:
        return x // 2
    return (3 * x + c_val) // 2


def check_truncated(iv_val: Any, prefix_str: str) -> bool:
    """Return True iff iv_val lies strictly inside [prefix, prefix + 1 ULP]."""
    dot = prefix_str.index('.')
    digits = len(prefix_str) - dot - 1
    lo = mp.mpf(prefix_str)
    hi = lo + mp.mpf(10) ** (-digits)
    return bool(mp.mpf(iv_val.a) >= lo and mp.mpf(iv_val.b) <= hi)


def main(argv: list[str] | None = None) -> int:
    """Run the L13709 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13709: master barrier-predecessor duality and tilted shell thresholds.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13709 checks [{"quick" if quick else "full"}]')

    # 1. 100-dps mpmath.iv thresholds
    mp.mp.dps = 100
    iv: Any = mp.iv
    iv.dps = 100
    ln2 = iv.log(2)
    alpha = iv.log(3) / ln2
    p = iv.mpf(1) / alpha
    q = iv.mpf(1) - p
    h2_p = -(p * iv.log(p) + q * iv.log(q)) / ln2
    eta = iv.mpf(1) - h2_p

    nu_l13632 = iv.mpf(5761472256199) / iv.mpf(6250000000000)
    delta2_crit = 2 * eta - (1 - nu_l13632)
    delta20_crit = 20 * eta - 1
    bar_pi_crit = (iv.mpf(2) ** delta2_crit - 2 * q) / (4 * p - 2)
    p_c = -(iv.log(2 * q) / ln2) / (iv.log(p / q) / ln2)
    floor_3xm1 = iv.log(q) / ln2 + 19 * iv.log(2 * p) / ln2

    chk.check(
        '100-dps eta = 0.050044472811669... and Delta_(20,L) = 0.0008894562333...',
        check_truncated(eta, '0.050044472811669')
        and check_truncated(delta20_crit, '0.0008894562333'),
    )
    chk.check(
        '100-dps Delta_(2,L) = 0.0219245066151... and bar_pi_L = 0.5292389043...',
        check_truncated(delta2_crit, '0.0219245066151')
        and check_truncated(bar_pi_crit, '0.5292389043'),
    )
    chk.check(
        '100-dps p_c = 0.5662380382..., 1/log_2(10/3) > p_c, Zone-4 21/11 > (alpha-1)/(2-alpha), and 3x-1 floor',
        check_truncated(p_c, '0.5662380382')
        and check_truncated(ln2 / iv.log(iv.mpf(10) / 3), '0.5757166')
        and bool((ln2 / iv.log(iv.mpf(10) / 3)) > p_c)
        and bool(iv.mpf(21) / 11 > (alpha - 1) / (2 - alpha))
        and check_truncated(floor_3xm1, '4.93744189'),
    )
    chk.check(
        'Exact Cramer-Lundberg martingale identity at theta_* = 1',
        Fraction(1, 2) * Fraction(3, 2) + Fraction(1, 2) * Fraction(1, 2)
        == Fraction(1, 1)
        and Fraction(3, 2**2 - 1) == Fraction(1, 1),
    )

    # 2. Basin-minimum congruence, 3x + 5 witness, and fertile parents
    count_ok = True
    for b0 in range(1, 100):
        candidates = [1] + [m for m in range(2, b0 + 1) if m % 4 == 3]
        if len(candidates) != 1 + (b0 + 1) // 4:
            count_ok = False
    chk.check(
        'Exact basin-minimum count 1 + floor((B_0 + 1)/4) for B_0 = 1..99',
        count_ok,
    )

    # 3x + 5 witness: 3 enters cycle {19, 31, 49, 76, 38}
    x_cur = 3
    seen: list[int] = [x_cur]
    for _ in range(12):
        x_cur = x_cur // 2 if x_cur % 2 == 0 else 3 * x_cur + 5
        seen.append(x_cur)
    chk.check(
        '3x + 5 basin-min witness m_Z = 3 < 19 = min(Z) enters {19, 31, 49, 76, 38}',
        19 in seen and 38 in seen and min(seen) == 3,
    )

    parents_ok = True
    for a_val in range(1, 501):
        if a_val % 3 == 0:
            continue
        fp7 = []
        for e_val in range(2, 8):
            num = (1 << e_val) * a_val - 1
            if num % 3 == 0:
                par = num // 3
                if a_val <= par < 43 * a_val and par % 2 == 1 and par % 3 != 0:
                    fp7.append(par)
        fp13 = []
        for e_val in range(2, 14):
            num = (1 << e_val) * a_val - 1
            if num % 3 == 0:
                par = num // 3
                if a_val <= par < 2731 * a_val and par % 2 == 1 and par % 3 != 0:
                    fp13.append(par)
        if len(fp7) < 2 or len(fp13) < 4:
            parents_ok = False
    chk.check(
        'Fertile odd parents >= a: >= 2 in e in [2, 7] (< 43 a) and >= 4 in e in [2, 13] (< 2731 a) for all fertile a <= 500',
        parents_ok,
    )

    # 3. Exact Fraction j-averaged lift identity at L = 7
    l_exact = 7
    b_exact = 1 << l_exact
    p_rat = Fraction(631, 1000)
    two_p = 2 * p_rat
    two_q = 2 * (1 - p_rat)
    f_l: list[Fraction] = []
    t_l: list[int] = []
    s_l: list[int] = []
    for r in range(b_exact):
        x = r
        odds = 0
        for _ in range(l_exact):
            if x % 2 == 1:
                odds += 1
            x = shortcut_step(x, 1)
        t_l.append(x)
        s_l.append(odds)
        f_l.append((two_p**odds) * (two_q ** (l_exact - odds)))

    total_avg = Fraction(0, 1)
    for j in range(b_exact):
        shell_sum = Fraction(0, 1)
        for r in range(b_exact):
            y = (t_l[r] + j * pow(3, s_l[r], b_exact)) % b_exact
            shell_sum += f_l[r] * f_l[y]
        total_avg += shell_sum / b_exact
    total_avg /= b_exact
    chk.check(
        f'Exact Fraction j-averaged lift identity = 1 at L = {l_exact}',
        total_avg == Fraction(1, 1),
    )

    # 4. Exhaustive L = 14 dyadic-shell audit across 3x + 1, 3x - 1, 3x + 5
    l_shell = 14
    b_shell = 1 << l_shell
    p_f = 1.0 / math.log2(3.0)
    q_f = 1.0 - p_f
    eta_f = 1.0 + p_f * math.log2(p_f) + q_f * math.log2(q_f)
    w_odd = 2.0 * p_f
    w_even = 2.0 * q_f

    results: dict[int, tuple[float, float, int, bool]] = {}
    for c_val in (1, -1, 5):
        z_t = [0.0] * (2 * l_shell + 1)
        odd_t = [0.0] * (2 * l_shell)
        sum_f20 = 0.0
        n_2 = 0
        for n0 in range(b_shell, 2 * b_shell):
            x = n0
            w = 1.0
            stayed_2 = True
            for step in range(20 * l_shell):
                if step <= 2 * l_shell:
                    z_t[step] += w
                is_odd = (x & 1) == 1
                if step < 2 * l_shell and is_odd:
                    odd_t[step] += w
                w *= w_odd if is_odd else w_even
                x = (3 * x + c_val) >> 1 if is_odd else (x >> 1)
                if step < 2 * l_shell and x <= b_shell:
                    stayed_2 = False
            if stayed_2:
                n_2 += 1
            sum_f20 += w
        z_t = [v / b_shell for v in z_t]
        delta_2 = math.log2(z_t[2 * l_shell]) / l_shell
        delta_20 = math.log2(sum_f20 / b_shell) / l_shell
        bar_pi = (
            sum(odd_t[t] / (b_shell * z_t[t]) for t in range(l_shell, 2 * l_shell))
            / l_shell
        )
        jensen_rhs = math.log2(2.0 * q_f + (4.0 * p_f - 2.0) * bar_pi)
        c21_rhs = (
            (p_f / q_f)
            * math.exp((2 * l_shell / (3.0 * b_shell)) * math.log2(p_f / q_f))
            * (2.0 ** ((1.0 - 2.0 * eta_f + delta_2) * l_shell))
        )
        ok_map = (delta_2 <= jensen_rhs + 1e-12) and (n_2 <= c21_rhs + 1e-9)
        results[c_val] = (delta_2, delta_20, n_2, ok_map)

    chk.check(
        f'Exhaustive L = {l_shell} shell audit: (d1) survivor & (d3) Jensen bounds hold on 3x+1, 3x-1, 3x+5',
        all(results[c][3] for c in (1, -1, 5)),
    )
    chk.check(
        f'Exhaustive L = {l_shell} cycle separation: Delta_20(3x+1)={results[1][1]:.4f} < 0, '
        f'Delta_20(3x-1)={results[-1][1]:.4f} >= 4.9374, Delta_20(3x+5)={results[5][1]:.4f} > 0',
        results[1][1] < 0.0 and results[-1][1] >= 4.93744189 and results[5][1] > 0.0,
    )

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
