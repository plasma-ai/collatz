#!/usr/bin/env python3
"""Exact int/Fraction and 256-bit flint.arb verification for L13593.

Verifies:
  1. Exact affine block maps, fixed points, K_Delta, v_*, and L1206
     y = 2(x + 5) identity for L1206, L9960, and L9400.
  2. Unified fixed-point 2-adic series identity (2.1) modulo 2^250
     (2^120 in --quick) in both majority-block orientations on quadratic
     schedules.
  3. 256-bit flint.arb height-floor slopes at (p, s) = (2, 1).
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


def frac_mod(fr: Fraction, mod: int) -> int:
    """Reduce a 2-adic rational fr modulo a power of two mod."""
    return (fr.numerator * pow(fr.denominator, -1, mod)) % mod


def check_master_identity(
    w0: list[int],
    w1: list[int],
    mod_bits: int,
) -> bool:
    """Verify (2.1) mod 2^mod_bits against backward composition on {k^2 + 1}."""
    O0, L0, C0 = apply_word_affine(w0)
    O1, L1, C1 = apply_word_affine(w1)
    D0 = 3**O0 - (1 << L0)
    D1 = 3**O1 - (1 << L1)
    xstar0 = Fraction(-C0, D0)
    xstar1 = Fraction(-C1, D1)
    r1 = Fraction(1 << L1, 3**O1)

    mod = 1 << mod_bits
    m_blk = mod_bits // min(L0, L1) + 5
    ones_set = {k * k + 1 for k in range(m_blk)}
    seq = [1 if i in ones_set else 0 for i in range(m_blk)]

    x_back = 0
    for i in range(m_blk - 1, -1, -1):
        Oi, Li, Ci = (O1, L1, C1) if seq[i] == 1 else (O0, L0, C0)
        inv3 = pow(3**Oi, -1, mod)
        x_back = ((x_back << Li) - Ci) * inv3 % mod

    s_mod = 0
    i_list = sorted(i for i in ones_set if i < m_blk)
    for k, ik in enumerate(i_list):
        exp2 = L0 * (ik - k) + L1 * k
        if exp2 >= mod_bits:
            break
        exp3 = O0 * (ik - k) + O1 * k
        term = ((1 << exp2) * pow(3**exp3, -1, mod)) % mod
        s_mod = (s_mod + term) % mod

    pref = -(1 - r1) * (xstar0 - xstar1)
    x_master = (frac_mod(xstar0, mod) + frac_mod(pref, mod) * s_mod) % mod
    return x_back == x_master


def main(argv: list[str] | None = None) -> int:
    """Run the L13593 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13593: unified 2-adic series identity and quadratic two-block exclusions.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    checker = Checker()
    t0 = time.time()
    mod_bits = 120 if quick else 250
    print(f'L13593 checks [{"quick" if quick else "full"}, mod 2^{mod_bits}]')

    alpha_arb = log2_arb(arb(3))
    langs: list[
        tuple[
            str,
            list[int],
            list[int],
            tuple[int, int, int, int],
            Fraction,
            Fraction,
            int,
            int,
        ]
    ] = [
        (
            'L1206',
            [1, 1, 0] * 5 + [1, 0],
            [1, 1, 0] * 6 + [1, 0],
            (17, 11, 20, 13),
            Fraction(-426983, 46075),
            Fraction(-4301599, 545747),
            34828517376,
            16,
        ),
        (
            'L9960',
            [1, 1, 0],
            [1, 0, 1],
            (3, 2, 3, 2),
            Fraction(-5, 1),
            Fraction(-7, 1),
            -2,
            1,
        ),
        (
            'L9400',
            [1, 1, 1, 0, 1, 1, 0],
            [1, 1, 0, 1, 1, 1, 0],
            (7, 5, 7, 5),
            Fraction(-251, 115),
            Fraction(-287, 115),
            -4140,
            2,
        ),
    ]

    for name, w0, w1, dims, exp_x0, exp_x1, exp_kd, exp_vs in langs:
        O0, L0, C0 = apply_word_affine(w0)
        O1, L1, C1 = apply_word_affine(w1)
        D0 = 3**O0 - (1 << L0)
        D1 = 3**O1 - (1 << L1)
        xstar0 = Fraction(-C0, D0)
        xstar1 = Fraction(-C1, D1)
        k_delta = D1 * C0 - D0 * C1
        v_star = v2_int(k_delta)

        inv_ok = (
            D0 > 0
            and D1 > 0
            and dims == (L0, O0, L1, O1)
            and xstar0 == exp_x0
            and xstar1 == exp_x1
            and xstar0 != xstar1
            and k_delta == exp_kd
            and v_star == exp_vs
        )
        if name == 'L1206':
            inv_ok = inv_ok and all(
                2 * ca + 10 * (1 << la) - 10 * (3**oa) == 3 * (1 << la)
                for oa, la, ca in ((O0, L0, C0), (O1, L1, C1))
            )
        checker.check(
            f'{name}: exact block maps, fixed points, K_Delta={exp_kd}, v_*={exp_vs}',
            inv_ok,
        )

        both_dir_ok = check_master_identity(w0, w1, mod_bits) and check_master_identity(
            w1, w0, mod_bits
        )
        checker.check(
            f'{name}: master 2-adic identity (2.1) mod 2^{mod_bits} in both directions',
            both_dir_ok,
        )

        slope0 = 1 - (arb(5) / 8) * (O0 * alpha_arb / L0)
        slope1 = 1 - (arb(5) / 8) * (O1 * alpha_arb / L1)
        if name == 'L1206':
            slopes_ok = bool(slope0 > arb('0.359')) and bool(slope1 > arb('0.356'))
        elif name == 'L9960':
            slopes_ok = bool(slope0 > arb('0.339')) and bool(slope1 > arb('0.339'))
        else:
            slopes_ok = bool(slope0 > arb('0.292')) and bool(slope1 > arb('0.292'))
        checker.check(
            f'{name}: 256-bit arb (p,s)=(2,1) height-floor slopes in both directions',
            slopes_ok,
        )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
