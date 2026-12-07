#!/usr/bin/env python3
"""Exact-arithmetic and 256-bit flint.arb verification for L13629.

Verifies:
  1. Exact rational Sturmian/Christoffel cycle controls (n, K) = (21, 13)
     and (241, 152): exact circular complexity p_w^circ(m) = m + 1 and
     2-adic divisibility 2^m | D_cyc * |x_j - x_u| on repeated factors.
  2. Exact 3x - 1 twin control cycles through 5 (n = 3, K = 2) and
     17 (n = 11, K = 7): negative margin 2^n < 3^K and K <= 180.
  3. Hypothesis-necessity negative controls for delta >= 0 and kappa >= 1.
  4. 256-bit flint.arb certification of all four Part 2 finite K ceilings
     (180, 2745, 1043, 9482), each strictly below L13628's unconditional
     floor K >= 12276, with strictly positive derivative for K > K_max
     and n > kappa + C_0 + 1 for K >= 12276.
"""

from __future__ import annotations

import sys
import time
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256


def make_balanced_word(n: int, k_ones: int) -> list[int]:
    """Return the standard balanced (Christoffel) word of length n with k_ones ones."""
    return [((i + 1) * k_ones) // n - (i * k_ones) // n for i in range(n)]


def main(argv: list[str] | None = None) -> int:
    """Run the L13629 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13629: circular factor-complexity floor, controls, and four unconditional K ceilings.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13629 checks [{"quick" if quick else "full"}]')

    ln2 = arb(2).log()
    ln3 = arb(3).log()
    theta = ln3 / ln2
    b = theta - 1

    chk.check(
        'Slope threshold 1/b = 1/(log_2 3 - 1) in (1.70951, 1.70952)',
        bool(arb('1.70951') < 1 / b) and bool(1 / b < arb('1.70952')),
    )

    # 1. Positive rational Sturmian cycle controls (21, 13) and (241, 152)
    rat_ok = True
    for n, k_ones in ((21, 13), (241, 152)):
        w = make_balanced_word(n, k_ones)
        if sum(w) != k_ones:
            rat_ok = False
        a_c, c_c, d_c = 1, 0, 1
        for bit in w:
            if bit == 1:
                a_c, c_c, d_c = 3 * a_c, 3 * c_c + d_c, 2 * d_c
            else:
                d_c *= 2
        if a_c != 3**k_ones or d_c != (1 << n):
            rat_ok = False
        d_cyc = (1 << n) - (3**k_ones)
        x = Fraction(c_c, d_cyc)
        cyc: list[Fraction] = []
        for _ in range(n):
            cyc.append(x)
            if (x.denominator & 1) == 0:
                rat_ok = False
            x = (3 * x + 1) / 2 if (x.numerator & 1) else x / 2
        if x != cyc[0] or len(set(cyc)) != n:
            rat_ok = False
        min_idx = min(range(n), key=lambda idx: cyc[idx])
        cyc = cyc[min_idx:] + cyc[:min_idx]
        w_rot = [val.numerator & 1 for val in cyc]
        for m_len in (1, 2, 5, n - 2):
            if m_len >= n:
                continue
            seen: dict[tuple[int, ...], int] = {}
            dup_pair: tuple[int, int] | None = None
            for i in range(n):
                fac = tuple(w_rot[(i + j) % n] for j in range(m_len))
                if fac in seen and dup_pair is None:
                    dup_pair = (seen[fac], i)
                seen[fac] = i
            if len(seen) != m_len + 1 or dup_pair is None:
                rat_ok = False
            else:
                u_idx, j_idx = dup_pair
                diff_int = (cyc[j_idx] - cyc[u_idx]) * d_cyc
                if (
                    diff_int.denominator != 1
                    or diff_int.numerator == 0
                    or abs(diff_int.numerator) % (1 << m_len) != 0
                ):
                    rat_ok = False
    chk.check(
        'Rational Sturmian cycle controls (21, 13) and (241, 152): p_circ(m) = m + 1 and 2^m | D_cyc(x_j - x_u)',
        rat_ok,
    )

    # 2. Negative-margin 3x - 1 twin control cycles through 5 and 17
    neg_ok = True
    for x0, n_exp, k_exp in ((5, 3, 2), (17, 11, 7)):
        x_int = x0
        cyc_int: list[int] = []
        for _ in range(n_exp):
            cyc_int.append(x_int)
            x_int = (3 * x_int - 1) >> 1 if (x_int & 1) else (x_int >> 1)
        if (
            x_int != x0
            or len(set(cyc_int)) != n_exp
            or sum(v & 1 for v in cyc_int) != k_exp
            or (1 << n_exp) >= (3**k_exp)
            or k_exp > 180
        ):
            neg_ok = False
    chk.check(
        '3x - 1 twin control cycles through 5 (n=3, K=2) and 17 (n=11, K=7) have 2^n < 3^K and K <= 180',
        neg_ok,
    )

    # 3. Hypothesis-necessity controls: delta < 0 reverses inequality at k = 0; kappa < 1 can give m >= n
    kappa_bad = Fraction(1, 2)
    c0_bad = 100
    n_bad = 202
    m_bad = int((n_bad - 1 - c0_bad) / kappa_bad)
    chk.check(
        'Hypothesis-necessity controls: kappa = 1/2 gives m = 202 >= n = 202; delta < 0 fails k = 0',
        n_bad > kappa_bad + c0_bad + 1
        and m_bad >= n_bad
        and Fraction(-1, 10) * 0 > Fraction(-1, 10) * 10,
    )

    # 4. Certify all four Part 2 finite K ceilings in 256-bit arb
    c_rhin = (arb(120) / ln2).log() / ln2
    c_harm = arb(1) / (3 * ln2)

    def lhs_fn(k_val: int, kappa: arb, c0: arb, delta: arb) -> arb:
        return (1 - delta * kappa) * ((theta * k_val - 1 - c0) / kappa - 1)

    def rhs_fn(k_val: int, c0: arb, delta: arb, big_delta: arb) -> arb:
        return (
            big_delta
            + delta * c0
            + c_rhin
            + (arb(143) / 10) * (arb(k_val).log() / ln2)
            + (arb(1) / 6) * (arb(4 * k_val + 1).log() / ln2)
            + c_harm
        )

    cases: list[tuple[str, arb, arb, arb, arb, int]] = [
        (
            'Sturmian/Christoffel (kappa=1, C_0=1, delta=b)',
            arb(1),
            arb(1),
            b,
            arb(0),
            180,
        ),
        (
            'Linear complexity (kappa=8/5, C_0=1, delta=b)',
            arb(8) / 5,
            arb(1),
            b,
            arb(0),
            2745,
        ),
        (
            'Bounded discrepancy (Delta=10, kappa=10, C_0=10)',
            arb(10),
            arb(10),
            arb(0),
            arb(10),
            1043,
        ),
        (
            'Bounded discrepancy (Delta=100, kappa=50, C_0=10)',
            arb(50),
            arb(10),
            arb(0),
            arb(100),
            9482,
        ),
    ]
    for label, kappa, c0, delta, big_delta, k_max in cases:
        deriv = (1 - delta * kappa) * theta / kappa - (arb(143) / 10 + arb(1) / 6) / (
            (k_max + 1) * ln2
        )
        chk.check(
            f'{label}: certified K <= {k_max} < 12276 with positive derivative',
            bool(lhs_fn(k_max, kappa, c0, delta) < rhs_fn(k_max, c0, delta, big_delta))
            and bool(
                lhs_fn(k_max + 1, kappa, c0, delta)
                > rhs_fn(k_max + 1, c0, delta, big_delta)
            )
            and bool(deriv > 0)
            and bool(theta * 12276 > kappa + c0 + 1)
            and k_max < 12276,
        )

    print(f'Completed L13629 checks in {time.time() - t0:.2f}s.')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
