#!/usr/bin/env python3
"""Exact Fraction and 256-bit flint.arb verification suite for L13747.

Verifies:
  1. Clause (a): exact back-substitution of all 2n literal hops for every
     orientation b in {0, 1}^n (1 <= n <= 6, 126 prefixes in full mode;
     1 <= n <= 4, 30 prefixes in --quick), exact b-independent sum
     p_1 + p_2 = Phi_n, exact signed difference p_1 - p_2 = Psi_(b, n), and
     positive odd integer lifting + forward hop replay with K_n + 1 congruence.
  2. Clause (b): exact denominator clearing 3^41 c_l nonzero integer, pairwise
     non-commensurability alpha_u / alpha_v not in Q^Z, exact rational bounds
     and 256-bit flint.arb certification of 0 < gamma < 1/18 < Gamma(4, 0) and
     measure exponent 1 + theta(4, 0, gamma) + 1/4 < 16.
"""

from __future__ import annotations

import itertools
import time
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser


def v3_int(n: int) -> int:
    """Return 3-adic valuation of a nonzero integer."""
    m = abs(n)
    cnt = 0
    while m % 3 == 0:
        m //= 3
        cnt += 1
    return cnt


def negative_partial(bits: tuple[int, ...], terminal: int) -> Fraction:
    """Back-substitute all 2n literal single hops starting from terminal bank."""
    m = Fraction(terminal)
    for i in reversed(range(2 * len(bits))):
        depth = 20 + i
        a = 10 + i // 2
        gap = a + (1 - bits[i // 2] if (i & 1) else bits[i // 2])
        m = ((1 << (gap + depth + 1)) * m - ((1 << gap) - 1)) / (3**depth)
    return -m


def check_clause_b_satz_parameters(chk: Checker) -> None:
    """Verify all four Satz points, non-commensurability, window, and exponent < 16."""
    q = Fraction(81, 64)
    z_pts = [
        Fraction(1 << e, 3**f) for e, f in [(65, 43), (64, 43), (68, 45), (67, 45)]
    ]
    alpha_pts = [q * z for z in z_pts]
    cs = [
        Fraction(3 * (1 << 10), 3**20),
        Fraction(-2, 3**20),
        Fraction(1 << 43, 3**41),
        Fraction(-3 * (1 << 31), 3**41),
    ]

    # Exact denominator clearing and height constant c_0 = 3^41.
    cleared_ok = all(
        (c * (3**41)).denominator == 1 and c != 0 for c in cs
    ) and max(abs(int(c * (3**41))) for c in cs) < (3**41)

    # Pairwise non-commensurability alpha_u / alpha_v not in q^Z.
    noncomm_ok = True
    for u, v in itertools.combinations(alpha_pts, 2):
        ratio = u / v
        exp3 = v3_int(ratio.numerator) - v3_int(ratio.denominator)
        if exp3 % 4 == 0 and ratio == (q ** (exp3 // 4)):
            noncomm_ok = False

    # Exact rational bounds proving 0 < gamma < 1/18 < Gamma(4, 0) and exponent < 16.
    s81 = Fraction(81, 10)
    rat_ok = (
        (3**4 > 2**6)
        and (3**17 < 2**27)
        and (65 < s81 * s81)
        and (Fraction(1, 18) < (9 - s81) / 8)
        and (1 + Fraction(1, 4) + (7 + s81) / (2 - (9 + s81) / 18) < 16)
    )

    # 256-bit flint.arb cross-check of gamma, Gamma(4, 0), and exponent < 16.
    ctx.prec = 256
    theta_log = arb(3).log() / arb(2).log()
    gamma_a = arb(1) - arb(6) / (arb(4) * theta_log)
    rt65 = arb(65).sqrt()
    cap_gamma = (arb(9) - rt65) / arb(8)
    theta_vw = (arb(7) + rt65) / (arb(2) - gamma_a * (arb(9) + rt65))
    kappa_a = arb(1) + theta_vw + arb(1) / arb(4)
    arb_ok = (
        bool(arb(0) < gamma_a < arb(1) / arb(18))
        and bool(arb(1) / arb(18) < cap_gamma)
        and bool(kappa_a < arb(16))
    )

    chk.check(
        'Clause (b) Satz parameters: cleared integer coefficients, non-commensurability, gamma < Gamma(4, 0), and exponent < 16',
        cleared_ok and noncomm_ok and rat_ok and arb_ok,
    )


def check_clause_a_oriented_prefixes(chk: Checker, quick: bool) -> None:
    """Verify exact sum/difference identities and forward hop replay across oriented prefixes."""
    q = Fraction(81, 64)
    z_pts = [
        Fraction(1 << e, 3**f) for e, f in [(65, 43), (64, 43), (68, 45), (67, 45)]
    ]
    cs = [
        Fraction(3 * (1 << 10), 3**20),
        Fraction(-2, 3**20),
        Fraction(1 << 43, 3**41),
        Fraction(-3 * (1 << 31), 3**41),
    ]

    max_n = 4 if quick else 6
    expected_total = sum(1 << n for n in range(1, max_n + 1))
    total = 0
    all_ok = True

    for n in range(1, max_n + 1):
        basis = [sum((q ** (-(j * (j - 1) // 2))) * (u**j) for j in range(n)) for u in z_pts]
        phi_n = sum(c * v for c, v in zip(cs, basis))
        shift = 3 * n * n + 61 * n
        mod = 1 << (shift + 1)
        for bits in itertools.product((0, 1), repeat=n):
            comp = tuple(1 - b for b in bits)
            p1 = negative_partial(bits, 0)
            p2 = negative_partial(comp, 0)
            if p1 + p2 != phi_n:
                all_ok = False
                break
            signed = sum(
                (2 * b - 1)
                * (q ** (-(j * (j - 1) // 2)))
                * (
                    Fraction(1 << 10, 3**20) * (z_pts[0] ** j)
                    - Fraction(1 << 31, 3**41) * (z_pts[3] ** j)
                )
                for j, b in enumerate(bits)
            )
            if p1 - p2 != signed:
                all_ok = False
                break

            m_rat = -negative_partial(bits, 1)
            lift = (m_rat.numerator * pow(m_rat.denominator, -1, mod)) % mod
            if lift == 0 or (lift & 1) == 0:
                all_ok = False
                break
            v_cur = lift
            for i in range(2 * n):
                dep = 20 + i
                gap = 10 + i // 2 + (1 - bits[i // 2] if (i & 1) else bits[i // 2])
                v_cur, rem = divmod((3**dep) * v_cur + ((1 << gap) - 1), 1 << (dep + 1 + gap))
                if rem != 0 or (v_cur & 1) == 0:
                    all_ok = False
                    break
            if (lift - m_rat).numerator % mod != 0:
                all_ok = False
                break
            total += 1
        if not all_ok:
            break

    chk.check(
        f'Clause (a) exact back-substitution, Phi/Psi identities, and forward hop replay across all {total} oriented prefixes (1 <= n <= {max_n})',
        all_ok and total == expected_total,
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13747 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13747: complementary-pair 2-adic bank sum, four-point Satz parameters, and oriented prefix replay.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13747 checks [{"quick" if quick else "full"}]')

    check_clause_b_satz_parameters(chk)
    check_clause_a_oriented_prefixes(chk, quick=quick)

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
