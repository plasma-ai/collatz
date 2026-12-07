#!/usr/bin/env python3
"""Exact int/Fraction and 256-bit flint.arb verification for L13594.

Verifies:
  1. 256-bit flint.arb exponential-gap thresholds and positive-entropy bounds
     for L1206 (B_0 and B_1), L9960, and L9400.
  2. Prefix-freeness of {B_0, B_1} and exact lifting-the-exponent order
     ord_(2^E)(3) = 2^(E - 2) for 3 <= E <= 25 (<= 16 in --quick).
  3. Exact growth-envelope induction and double-run congruences on genuine
     positive integer segments for L1206, L9960, and L9400.
"""

from __future__ import annotations

import sys
import time
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256


def log2_arb(x: arb) -> arb:
    """Return log_2(x) in 256-bit flint.arb ball arithmetic."""
    return x.log() / arb(2).log()


def v2_int(n: int) -> int:
    """Return the 2-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError('v2_int requires a nonzero integer')
    n = abs(n)
    return (n & -n).bit_length() - 1


def apply_word_affine(word: list[int]) -> tuple[int, int, int]:
    """Return (O, L, C) such that T^L(x) = (3^O x + C) / 2^L."""
    a, c, d = 1, 0, 1
    for bit in word:
        if bit == 1:
            a, c, d = 3 * a, 3 * c + d, 2 * d
        else:
            d *= 2
    odd_cnt = sum(word)
    length = len(word)
    if a != 3**odd_cnt or d != (1 << length):
        raise ValueError('affine invariant mismatch')
    return odd_cnt, length, c


def main(argv: list[str] | None = None) -> int:
    """Run the L13594 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13594: single-run, positive-entropy, and double-run two-block exclusions.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    checker = Checker()
    t0 = time.time()
    print(f'L13594 checks [{"quick" if quick else "full"}]')

    alpha_arb = log2_arb(arb(3))
    max_e = 16 if quick else 25
    lte_ok = all(
        pow(3, 1 << (e - 2), 1 << e) == 1 and pow(3, 1 << (e - 3), 1 << e) != 1
        for e in range(3, max_e + 1)
    )
    checker.check(f'ord_(2^E)(3) = 2^(E-2) for all 3 <= E <= {max_e}', lte_ok)

    langs: list[tuple[str, list[int], list[int]]] = [
        ('L1206', [1, 1, 0] * 5 + [1, 0], [1, 1, 0] * 6 + [1, 0]),
        ('L9960', [1, 1, 0], [1, 0, 1]),
        ('L9400', [1, 1, 1, 0, 1, 1, 0], [1, 1, 0, 1, 1, 1, 0]),
    ]

    for name, w0, w1 in langs:
        O0, L0, C0 = apply_word_affine(w0)
        O1, L1, C1 = apply_word_affine(w1)
        D0 = 3**O0 - (1 << L0)
        D1 = 3**O1 - (1 << L1)
        k_delta = D1 * C0 - D0 * C1
        v_star = v2_int(k_delta)

        m_len = min(L0, L1)
        checker.check(
            f'{name}: prefix-freeness on first {m_len} bits', w0[:m_len] != w1[:m_len]
        )

        g0 = O0 * alpha_arb - L0
        g1 = O1 * alpha_arb - L1
        g_max = g0 if bool(g0 >= g1) else g1
        liouv0 = O0 * alpha_arb / L0
        liouv1 = O1 * alpha_arb / L1
        ent0 = L0 / (L0 + g_max)
        ent1 = L1 / (L1 + g_max)

        if name == 'L1206':
            const_ok = (
                bool(arb('1.025563') < liouv0 < arb('1.02557'))
                and bool(arb('1.030225') < liouv1 < arb('1.03023'))
                and bool(arb('0.96566') < ent0 < arb('0.96567'))
                and bool(arb('0.97066') < ent1 < arb('0.97067'))
            )
        elif name == 'L9960':
            const_ok = bool(arb('1.056641') < liouv0 < arb('1.05665')) and bool(
                arb('0.94639') < ent0 < arb('0.94640')
            )
        else:
            const_ok = bool(arb('1.132116') < liouv0 < arb('1.13212')) and bool(
                arb('0.88330') < ent0 < arb('0.88331')
            )
        checker.check(
            f'{name}: 256-bit arb Liouville thresholds and entropy lower bounds',
            const_ok,
        )

        # Build a genuine positive integer following B_0^(k+1) B_1^(k'+1) for k = k' = 2
        k, kp = 2, 2
        total_bits = L0 * (k + 1) + L1 * (kp + 1)
        mod = 1 << total_bits
        seq = [0] * (k + 1) + [1] * (kp + 1)
        x_start = 12345
        for blk in reversed(seq):
            Ob, Lb, Cb = (O1, L1, C1) if blk == 1 else (O0, L0, C0)
            x_start = ((x_start << Lb) - Cb) * pow(3**Ob, -1, mod) % mod
        if x_start == 0:
            x_start += mod

        gamma = max(Fraction(C0, D0), Fraction(C1, D1))
        rho0 = Fraction(3**O0, 1 << L0)
        rho1 = Fraction(3**O1, 1 << L1)
        rho_min = min(rho0, rho1)
        c0 = gamma * (rho_min + 1) / (rho_min - 1)
        x = x_start
        g_prod = Fraction(1)
        x_mid = 0
        seg_ok = True
        for step_idx, blk in enumerate(seq):
            Ob, Lb, Cb = (O1, L1, C1) if blk == 1 else (O0, L0, C0)
            rhob = rho1 if blk == 1 else rho0
            num = (3**Ob) * x + Cb
            if (num & ((1 << Lb) - 1)) != 0:
                seg_ok = False
                break
            x_next = num >> Lb
            g_prod *= rhob
            if (
                abs(x_next) + c0 > rhob * (abs(x) + c0)
                or abs(x_next) + c0 > (abs(x_start) + c0) * g_prod
            ):
                seg_ok = False
            x = x_next
            if step_idx == k:
                x_mid = x

        m_div = (D0 * x_start + C0) % (1 << (L0 * (k + 1))) == 0
        m_val = (D0 * x_start + C0) // (1 << (L0 * (k + 1)))
        mid_div = (D1 * x_mid + C1) % (1 << (L1 * (kp + 1))) == 0
        lhs = D1 * (3 ** (O0 * (k + 1))) * m_val - k_delta
        cong_ok = (
            seg_ok
            and m_div
            and m_val > 0
            and mid_div
            and lhs % (1 << (L1 * (kp + 1))) == 0
            and v2_int(m_val) == v_star
            and (D1 * (3 ** (O0 * (k + 1))) * (m_val >> v_star) - (k_delta >> v_star))
            % (1 << (L1 * (kp + 1) - v_star))
            == 0
        )
        checker.check(
            f"{name}: exact growth envelope and double-run congruence (k=2, k'=2, v_*={v_star})",
            cong_ok,
        )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
