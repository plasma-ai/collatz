#!/usr/bin/env python3
"""Exact integer, Fraction, and 100-dps mpmath.iv verification suite for L13717.

Verifies:
  1. Clause (a) opposite-sign-cone S(w) <= H(a/q), concatenation refutation
     witness for m = 3..20, 100-dps 2/alpha = 1.2618595071..., and L13582(3)
     witness 26847/5921.
  2. Clause (c) 100-dps golden-ratio constant 1.04596725..., 2-run cap
     0.92714362... for m = 3..60 (h = 1), and sharpness controls at m = 2, 3, 4.
  3. Clause (d) L13555(a) tube-margin inequalities for m = 100..10000.
  4. Clause (e) exact 3-row column-sum-1 positive-cone certificates on 20
     random nonperiodic {110, 101}^infty tapes through 135 bits.
"""

from __future__ import annotations

import math
import random
import time
from fractions import Fraction
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

mp: Any = _mp


def check_truncated(iv_val: Any, prefix_str: str) -> bool:
    """Return True iff iv_val lies strictly inside (prefix, prefix + 1 ULP)."""
    dot = prefix_str.index('.')
    digits = len(prefix_str) - dot - 1
    scaled = int(prefix_str.replace('.', ''))
    den = mp.iv.mpf(10**digits)
    lo = mp.iv.mpf(scaled) / den
    hi = mp.iv.mpf(scaled + 1) / den
    return bool(lo < iv_val < hi)


def shortcut_t_rat(x: Fraction) -> Fraction:
    """Shortcut Collatz map on odd-denominator rationals."""
    if x.numerator % 2 == 0:
        return Fraction(x.numerator // 2, x.denominator)
    return Fraction(3 * x.numerator + x.denominator, 2 * x.denominator)


def parity_prefix(x: Fraction, steps: int) -> str:
    """Return length-steps binary parity word (1=odd, 0=even) of x."""
    cur = x
    out: list[str] = []
    for _ in range(steps):
        if cur.numerator % 2 == 1:
            out.append('1')
            cur = Fraction(3 * cur.numerator + cur.denominator, 2 * cur.denominator)
        else:
            out.append('0')
            cur = Fraction(cur.numerator // 2, cur.denominator)
    return ''.join(out)


def run_lengths_and_gaps(x: Fraction) -> tuple[int, int, int, int, int]:
    """Return (d0, g, d1, h, d2) for an odd-starting rational x."""
    cur = x
    seq: list[int] = []
    # Collect 5 alternating runs: odd, even, odd, even, odd
    want_odd = True
    while len(seq) < 5:
        cnt = 0
        while (cur.numerator % 2 == 1) == want_odd:
            cnt += 1
            cur = shortcut_t_rat(cur)
        seq.append(cnt)
        want_odd = not want_odd
    return seq[0], seq[1], seq[2], seq[3], seq[4]


def main(argv: list[str] | None = None) -> int:
    """Run the L13717 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13717: opposite-sign-cone (RF_c) equivalence and optimal rational prefix floor.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13717 checks [{"quick" if quick else "full"}]')

    # 1. 100-dps constants
    mp.mp.dps = 100
    iv: Any = mp.iv
    iv.dps = 100
    ln2 = iv.log(2)
    alpha = iv.log(3) / ln2
    c0 = 1 - 1 / alpha
    peak_rat = 2 / alpha
    peak_int = 1 / alpha
    gr_slope = 2 - alpha + 1 / alpha
    cap_slope = alpha * (alpha - 1)
    l13582_ratio = (98 * c0 - 20) / (1 + iv.log(26847) / ln2)

    chk.check(
        '100-dps constants: 2/alpha = 1.2618595071..., 1/alpha = 0.6309297535..., L13582(3) ratio = 1.0290476794...',
        check_truncated(alpha, '1.5849625007')
        and check_truncated(c0, '0.3690702464')
        and check_truncated(peak_rat, '1.2618595071')
        and check_truncated(peak_int, '0.6309297535')
        and check_truncated(l13582_ratio, '1.0290476794'),
    )
    chk.check(
        '100-dps Clause (c) constants: 2 - alpha + 1/alpha = 1.04596725..., alpha(alpha - 1) = 0.92714362...',
        check_truncated(gr_slope, '1.04596725')
        and check_truncated(cap_slope, '0.92714362'),
    )

    # Verify L13582(3) witness 26847/5921 has E_98 = 20, plus S(w) <= H(a/q) checks
    w_13582 = parity_prefix(Fraction(26847, 5921), 98)
    s_le_h_ok = True
    for x_rat in (
        Fraction(3, 5),
        Fraction(7, 5),
        Fraction(11, 3),
        Fraction(27, 1),
        Fraction(26847, 5921),
    ):
        for t_len in (6, 9, 12):
            mod_m = 1 << t_len
            r_w = (x_rat.numerator * pow(x_rat.denominator, -1, mod_m)) % mod_m
            l_min = mod_m
            for d_c in range(mod_m):
                b_c = (-r_w * d_c) % mod_m
                if b_c + d_c > 0 and b_c + d_c < l_min:
                    l_min = b_c + d_c
            if Fraction(mod_m, l_min) > max(x_rat.numerator, x_rat.denominator):
                s_le_h_ok = False
    chk.check(
        'Clause (a1) opposite-sign-cone S(w) <= H(a/q) on sample rationals & L13582(3) witness E_98 == 20',
        w_13582.count('0') == 20 and s_le_h_ok,
    )

    # 2. Clause (a2): concatenation refutation witness for m = 3..20
    concat_ok = True
    for m_val in range(3, 21):
        p0 = 1 << m_val
        q_val = p0 - (pow(3, m_val, p0))
        a0 = p0 - q_val
        if q_val % 2 == 0 or math.gcd(a0, q_val) != 1 or a0 <= 0:
            concat_ok = False
            break
        w_uv = parity_prefix(Fraction(a0, q_val), 2 * m_val)
        expected_uv = ('1' * m_val) + '0' + ('1' * (m_val - 1))
        if w_uv != expected_uv:
            concat_ok = False
            break
    chk.check(
        'Clause (a2) concatenation refutation witness P_0 = 2^m, q = 2^m - (3^m mod 2^m) for m = 3..20',
        concat_ok,
    )

    # 3. Clause (c): 2-run cap for m = 3..60 (when h = 1) and sharpness controls at m = 2, 3, 4
    cap_ok = True
    h1_count = 0
    for m_val in range(3, 61):
        p0 = 1 << m_val
        q_val = p0 - (pow(3, m_val, p0))
        a0 = p0 - q_val
        d0, g_val, d1, h_val, d2 = run_lengths_and_gaps(Fraction(a0, q_val))
        if d0 != m_val or g_val != 1 or d1 < m_val - 1:
            cap_ok = False
        if h_val == 1:
            h1_count += 1
            if not bool(iv.mpf(d2 + 1) < cap_slope * m_val):
                cap_ok = False

    # Sharpness controls: m = 2 -> 1/3 (g=1, h=1, d2+1=2 > 1.854); m = 3 -> 3/5 (h=2); m = 4 -> 1/15 (h=2)
    ctrl_m2 = run_lengths_and_gaps(Fraction(1, 3))
    ctrl_m3 = run_lengths_and_gaps(Fraction(3, 5))
    ctrl_m4 = run_lengths_and_gaps(Fraction(1, 15))
    sharp_ok = (
        ctrl_m2[1] == 1
        and ctrl_m2[3] == 1
        and ctrl_m2[4] + 1 == 2
        and ctrl_m3[3] == 2
        and ctrl_m3[4] + 1 == 4
        and ctrl_m4[3] == 2
        and ctrl_m4[4] + 1 == 4
    )
    chk.check(
        f'Clause (c) 2-run cap verified across {h1_count} h = 1 cases (m = 3..60) + sharpness controls (m = 2, 3, 4)',
        cap_ok and h1_count > 10 and sharp_ok,
    )

    # 4. Clause (d): L13555(a) tube-margin inequalities
    tube_ok = True
    log2_6 = iv.log(6) / ln2
    for m_val in (100, 200, 1000, 10000):
        d_val = 65536 * m_val
        k_expr = iv.mpf(m_val) * (5 * m_val + iv.log(2 * m_val + 2) / ln2) + 1
        k_lo = int(mp.ceil(k_expr.a))
        k_hi = int(mp.ceil(k_expr.b))
        if k_lo != k_hi:
            tube_ok = False
        k_val = k_hi
        lhs_k = iv.mpf(k_val + 5 * m_val + 2) + iv.log(4 * (m_val + 1)) / ln2
        if not (
            bool(lhs_k <= iv.mpf(6 * m_val * m_val))
            and 6 * m_val * m_val * 10000 < m_val * d_val
        ):
            tube_ok = False
        if not bool(
            (iv.mpf(334) / 100000) * m_val * d_val + m_val * log2_6
            < (iv.mpf(1984) / 10000) * m_val * d_val
        ):
            tube_ok = False
        if not bool(
            (iv.mpf(1) / 5) * m_val * d_val + m_val * log2_6
            < (iv.mpf(2001) / 10000) * m_val * d_val
        ):
            tube_ok = False
    chk.check(
        'Clause (d) L13555(a) tube-margin inequalities verified for m in {100, 200, 1000, 10000}',
        tube_ok,
    )

    # 5. Clause (e): 3-row column-sum-1 positive-cone certificates on 20 random tapes (through D = 8, n = 45)
    rng = random.Random(20261208)
    cone_ok = True
    for _ in range(20):
        macros: list[int] = []
        for k_exp in range(4):  # D = 1, 2, 4, 8 -> total 3*(1+2+4+8) = 45 macros
            d_stage = 1 << k_exp
            cols: list[tuple[int, int, int]] = []
            for col_i in range(d_stage):
                if d_stage >= 2 and col_i < d_stage // 2:
                    cols.append((1, 0, 0))
                else:
                    perm = [1, 0, 0]
                    rng.shuffle(perm)
                    cols.append((perm[0], perm[1], perm[2]))
            for row_i in range(3):
                for col_i in range(d_stage):
                    macros.append(cols[col_i][row_i])

        # Compute exact R_i where 8^i x_i = 9^i x_0 + R_i, and r(w) mod 8^n
        r_seq = [0]
        for s_bit in macros:
            r_seq.append(9 * r_seq[-1] + (5 + 2 * s_bit) * (8 ** (len(r_seq) - 1)))

        # Test every prefix 3 <= n <= 45 using its last completed stage D in {1, 2, 4, 8}
        for n_mac in range(3, 46):
            d_stage = max(d_s for d_s in (1, 2, 4, 8) if 6 * d_s - 3 <= n_mac)
            i1, i2, i3 = 3 * d_stage - 3, 4 * d_stage - 3, 5 * d_stage - 3
            j_idx = i3
            a_coef = sum((8 ** (j_idx - ir)) * (9**ir) for ir in (i1, i2, i3))
            b_coef = 17 * (8**j_idx) + sum(
                (8 ** (j_idx - ir)) * r_seq[ir] for ir in (i1, i2, i3)
            )
            mod_n = 8**n_mac
            inv_9n = pow(9**n_mac, -1, mod_n)
            r_w = (-r_seq[n_mac] * inv_9n) % mod_n
            if (b_coef + r_w * a_coef) % (8 ** (j_idx + d_stage)) != 0:
                cone_ok = False
                break
            shift_pow = 8 ** (n_mac - j_idx - d_stage)
            b_full = shift_pow * b_coef
            d_full = shift_pow * a_coef
            if (b_full + r_w * d_full) % mod_n != 0:
                cone_ok = False
                break
            if not ((24 * mod_n) ** 6 > (1 << n_mac) * ((b_full + d_full) ** 6)):
                cone_ok = False
                break
    chk.check(
        'Clause (e) exact 3-row column-sum-1 positive-cone certificates on 20 random tapes (every prefix n = 3..45)',
        cone_ok,
    )

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
