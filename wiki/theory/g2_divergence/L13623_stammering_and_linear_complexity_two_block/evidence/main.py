#!/usr/bin/env python3
"""Exact int/Fraction and 256-bit flint.arb verification for L13623.

Verifies:
  1. Backward convexity x(U V^inf) in [x_min, x_max], exact divisibility
     of M by 2^(L(U)+L(V)+L(V')), and effective height floors on L1206,
     L9960, and L9400.
  2. Certified 256-bit flint.arb complexity thresholds (28.12183...,
     17.65484..., 7.56910...) and upper-density floors (1.70951...,
     17.65484..., 5.29880...).
  3. Named word factor-complexity and stammering identities: Fibonacci,
     Thue-Morse, Regular Paperfolding, Period-Doubling, Rudin-Shapiro,
     and Baum-Sweet.
  4. Distinct-values harmonic product bound on shortcut-T orbits.
"""

from __future__ import annotations

import sys
import time
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256

LN2 = arb(2).log()
LOG2_3 = arb(3).log() / LN2


def v2_int(n: int) -> int:
    """Return the 2-adic valuation of a positive integer."""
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
        raise ValueError('Affine invariant mismatch')
    return odd_cnt, length, c


def factor_complexity(seq: list[int], n: int) -> int:
    """Return the number of distinct length-n contiguous factors in seq."""
    return len({tuple(seq[i : i + n]) for i in range(len(seq) - n + 1)})


def baum_sweet(n: int) -> int:
    """Return the n-th term of the Baum-Sweet binary sequence."""
    if n == 0:
        return 1
    for seg in bin(n)[2:].split('1'):
        if len(seg) & 1:
            return 0
    return 1


def main(argv: list[str] | None = None) -> int:
    """Run the L13623 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13623: stammering, linear complexity, and upper-density complexity floor.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    seq_len = 1500 if quick else 4000
    max_n = 20 if quick else 35
    print(f'L13623 checks [{"quick" if quick else "full"}, seq_len={seq_len}]')

    langs: list[tuple[str, list[int], list[int], str, str]] = [
        (
            'L1206',
            [1, 1, 0] * 5 + [1, 0],
            [1, 1, 0] * 6 + [1, 0],
            '28.12183',
            '28.12184',
        ),
        ('L9960', [1, 1, 0], [1, 0, 1], '17.65484', '17.65485'),
        ('L9400', [1, 1, 1, 0, 1, 1, 0], [1, 1, 0, 1, 1, 1, 0], '7.56910', '7.56911'),
    ]
    sample_uv: list[tuple[list[int], list[int]]] = [
        ([], [0]),
        ([], [1]),
        ([0], [1, 0]),
        ([1, 0], [0, 1, 1]),
        ([0, 1, 1], [1, 0, 1, 0]),
        ([1, 1], [0, 0, 1]),
    ]

    for name, w0, w1, lo_str, hi_str in langs:
        o0, l0, c0 = apply_word_affine(w0)
        o1, l1, c1 = apply_word_affine(w1)
        xstar0 = Fraction(-c0, 3**o0 - (1 << l0))
        xstar1 = Fraction(-c1, 3**o1 - (1 << l1))
        xmin, xmax = min(xstar0, xstar1), max(xstar0, xstar1)
        gamma = max(abs(xmin), abs(xmax))

        l_min = min(l0, l1)
        g0 = o0 * LOG2_3 - l0
        g1 = o1 * LOG2_3 - l1
        g_max = g0 if bool(g0 >= g1) else g1
        thresh = arb(l_min) / g_max
        thresh_ok = xmax < 0 and bool(arb(lo_str) < thresh < arb(hi_str))

        conv_ok = True
        for u_blk, v_blk in sample_uv:
            u_bits = [b for a in u_blk for b in (w1 if a else w0)]
            v_bits = [b for a in v_blk for b in (w1 if a else w0)]
            ou, lu, cu = apply_word_affine(u_bits)
            ov, lv, cv = apply_word_affine(v_bits)
            xv = Fraction(-cv, 3**ov - (1 << lv))
            xuv = ((1 << lu) * xv - cu) / (3**ou)
            if not (xmin <= xv <= xmax and xmin <= xuv <= xmax):
                conv_ok = False
            seq_bits = u_bits + v_bits + v_bits
            w_tot = len(seq_bits)
            o_tot, _l_tot, c_tot = apply_word_affine(seq_bits)
            mod = 1 << w_tot
            x0 = (-c_tot * pow(3**o_tot, -1, mod)) % mod
            if x0 == 0:
                x0 = mod
            m_frac = (3**ou) * (3**ov - (1 << lv)) * (x0 - xuv)
            if m_frac.denominator != 1 or m_frac.numerator <= 0:
                conv_ok = False
            m_int = m_frac.numerator
            if m_int % mod != 0 or m_int > (x0 + gamma) * (3 ** (ou + ov)):
                conv_ok = False
            lhs_h = (
                arb(x0) + arb(gamma.numerator) / arb(gamma.denominator)
            ).log() / LN2
            rhs_h = (
                arb(lv) - (arb(ou) * LOG2_3 - arb(lu)) - (arb(ov) * LOG2_3 - arb(lv))
            )
            if not bool(lhs_h >= rhs_h):
                conv_ok = False
        chk.check(
            f'{name}: threshold in ({lo_str}, {hi_str}), backward convexity, divisibility, height floor',
            thresh_ok and conv_ok,
        )

    t_univ = arb(1) / (LOG2_3 - arb(1))
    t_b2 = arb(3) / (arb(2) * LOG2_3 - arb(3))
    t_b3 = arb(4) / (arb(3) * LOG2_3 - arb(4))
    chk.check(
        'Upper-density complexity floors (universal, depth <= 2, depth <= 3) in 256-bit arb',
        bool(arb('1.70951') < t_univ < arb('1.70952'))
        and bool(arb('17.65484') < t_b2 < arb('17.65485'))
        and bool(arb('5.29880') < t_b3 < arb('5.29881')),
    )

    fib = '0'
    while len(fib) < seq_len:
        fib = ''.join('01' if ch == '0' else '0' for ch in fib)
    fib_seq = [int(ch) for ch in fib[:seq_len]]
    fib_ok = all(factor_complexity(fib_seq, n) == n + 1 for n in range(1, max_n))

    tm_seq = [bin(i).count('1') & 1 for i in range(seq_len)]
    tm_ok = all(
        3 * factor_complexity(tm_seq, n) <= 10 * n for n in range(1, max_n)
    ) and all(tm_seq[1 << k : 2 << k] == tm_seq[2 << k : 3 << k] for k in range(1, 9))

    pf_seq: list[int] = []
    for i in range(seq_len):
        m = i
        while m & 1:
            m >>= 1
        pf_seq.append(1 if ((m >> 1) & 1) == 0 else 0)
    pf_ok = all(factor_complexity(pf_seq, n) == 4 * n for n in range(7, max_n))

    pd_seq = [(v2_int(i + 1) + 1) & 1 for i in range(seq_len)]
    pd_ok = (
        all(3 * factor_complexity(pd_seq, n) <= 5 * n + 3 for n in range(1, max_n))
        and factor_complexity(pd_seq, 11) == 18
        and factor_complexity(pd_seq, 12) == 20
        and all(
            factor_complexity(pd_seq, 1 << r) == 3 * (1 << (r - 1)) for r in range(1, 5)
        )
    )
    if not quick:
        pd_ok = pd_ok and factor_complexity(pd_seq, 24) == 40

    morph = {'a': 'ab', 'b': 'ac', 'c': 'db', 'd': 'dc'}
    s_rs = 'a'
    for _ in range(9):
        s_rs = ''.join(morph[ch] for ch in s_rs)
    rs_morph = [0 if ch in 'ab' else 1 for ch in s_rs]
    rs_ok = True
    for n, val in enumerate(rs_morph):
        b = bin(n)[2:]
        cnt11 = sum(1 for i in range(len(b) - 1) if b[i] == '1' and b[i + 1] == '1')
        r_n = -1 if (cnt11 & 1) else 1
        if val != (1 - r_n) // 2:
            rs_ok = False
        if 2 * n < len(rs_morph) and rs_morph[2 * n] != val:
            rs_ok = False
        if 4 * n + 1 < len(rs_morph) and rs_morph[4 * n + 1] != val:
            rs_ok = False
        if 4 * n + 3 < len(rs_morph) and rs_morph[4 * n + 3] != 1 - rs_morph[2 * n + 1]:
            rs_ok = False
    rs_ok = rs_ok and all(
        rs_morph[1 << (k + 1) : (1 << (k + 1)) + (1 << k)] == rs_morph[: 1 << k]
        for k in range(1, 7)
    )

    bs_ok = all(
        all(baum_sweet(n) == 0 for n in range(5 << m, 6 << m))
        and baum_sweet((1 << (2 * m)) - 1) == 1
        for m in range(1, 9)
    )
    chk.check(
        'Named word complexity and stammering: Fibonacci, TM, Paperfolding, PD, RS, Baum-Sweet',
        fib_ok and tm_ok and pf_ok and pd_ok and rs_ok and bs_ok,
    )

    harm_ok = True
    exp_two = arb(2).exp()
    for n in (27, 31, 41, 71, 97, 871):
        x = n
        prod = Fraction(1)
        for k in range(1, 40):
            if x & 1:
                prod *= 1 + Fraction(1, 3 * x)
                x = (3 * x + 1) // 2
            else:
                x //= 2
            if x == 1:
                break
            prod_arb = arb(prod.numerator) / arb(prod.denominator)
            if not bool(prod_arb**6 <= exp_two * (2 * k + 1)):
                harm_ok = False
    chk.check(
        'Distinct-values harmonic product bound on shortcut-T orbits',
        harm_ok,
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
