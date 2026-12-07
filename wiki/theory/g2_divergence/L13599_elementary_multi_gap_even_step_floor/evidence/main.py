"""Exact and 256-bit arb verification for L13599 (elementary multi-gap floor)."""

from __future__ import annotations

import sys
from fractions import Fraction

import flint
import sympy as sp

from tools import Checker, evidence_parser


def main() -> int:
    """Run certified checks for L13599."""
    parser = evidence_parser(
        'Exact and arb checks for L13599 (elementary multi-gap floor)'
    )
    args = parser.parse_args()
    x_max = 100 if args.quick else 500
    l_max = 20 if args.quick else 40
    checker = Checker()

    flint.ctx.prec = 256
    ln2 = flint.arb(2).log()
    alpha = flint.arb(3).log() / ln2
    delta = alpha - 1
    gamma0 = 1 + 5 * delta

    brackets_ok = (1 << 1054) < (3**665) and (3**306) < (1 << 485)
    delta_lo = Fraction(389, 665)
    delta_hi = Fraction(179, 306)
    delta_lo_arb = flint.arb(389) / flint.arb(665)
    delta_hi_arb = flint.arb(179) / flint.arb(306)
    brackets_ok = (
        brackets_ok and bool(delta_lo_arb < delta) and bool(delta < delta_hi_arb)
    )
    checker.check('certified rational brackets 389/665 < delta < 179/306', brackets_ok)

    d_sym, u0_sym = sp.symbols('d U0', positive=True)
    g_sym = 1 + 5 * d_sym
    rec_ok = True
    for k in range(8):
        u_cur = u0_sym
        total = sp.Integer(0)
        for _ in range(k + 1):
            total += 5 * u_cur
            u_cur = g_sym * u_cur + 1
        closed = ((g_sym ** (k + 1) - 1) / d_sym) * (u0_sym + 1 / (5 * d_sym)) - (
            k + 1
        ) / d_sym
        if sp.simplify(total - closed) != 0:
            rec_ok = False
    checker.check('symbolic recurrence closed form for k = 0..7', rec_ok)

    gamma_hi = 1 + 5 * delta_hi
    c_ints: list[int] = []
    ck_ok = True
    for k in range(11):
        c_star_exact = (gamma0 ** (k + 1) - 1) / delta
        c_star_hi = (gamma_hi ** (k + 1) - 1) / delta_hi
        if k == 0:
            ck = 5
            if c_star_hi != Fraction(5):
                ck_ok = False
        else:
            c_hi_arb = flint.arb(c_star_hi.numerator) / flint.arb(c_star_hi.denominator)
            ck = -((-c_star_hi.numerator) // c_star_hi.denominator)
            if not bool(c_hi_arb > c_star_exact):
                ck_ok = False
            if not bool(flint.arb(ck) > c_star_exact * (1 + flint.arb(2) ** (-990))):
                ck_ok = False
        c_ints.append(ck)
    ck_ok = ck_ok and c_ints[:5] == [5, 25, 102, 404, 1591]
    cor_const = flint.arb('2.25e-8') * (flint.arb(10) ** (flint.arb(1) / flint.arb(5)))
    ck_ok = ck_ok and bool(cor_const > flint.arb('3.5e-8'))
    checker.check(
        'certified entrances C_0..C_10 ([5, 25, 102, 404, 1591]) and corollary constant',
        ck_ok,
    )

    growth_ok = True
    for x in range(1, x_max + 1):
        cur = x
        bx = x.bit_length()
        for step in range(l_max + 1):
            if Fraction(cur.bit_length()) > Fraction(bx) + delta_hi * step + 1:
                growth_ok = False
            if Fraction(cur.bit_length()) < 1:
                growth_ok = False
            cur = cur >> 1 if (cur & 1) == 0 else (3 * cur + 1) >> 1
    checker.check(
        f'bit-length growth b(T^L(x)) <= b(x) + delta_+ L + 1 for x <= {x_max}, L <= {l_max}',
        growth_ok and delta_lo < delta_hi,
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
