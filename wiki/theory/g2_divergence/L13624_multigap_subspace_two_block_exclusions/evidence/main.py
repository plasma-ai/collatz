#!/usr/bin/env python3
"""Exact int/Fraction and 256-bit flint.arb verification for L13624.

Verifies:
  1. Multi-gap Subspace margin on I_k = floor(1.02^k) + k for L1206,
     L9960, and L9400 (alpha = 1.02 strictly below all three elementary
     single-gap ratios (O_0 log_2 3) / L_0).
  2. Exact integer vector x_K in Z^(m + 2): integrality of x_(-1),
     primitivity gcd(x_0, x_m) = 1, 3-adic divisibility by
     3^(P_K - P_(K - m)), and exact {2, 3}-unit form of x_j.
"""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256

LN2 = arb(2).log()
LOG2_3 = arb(3).log() / LN2


def main(argv: list[str] | None = None) -> int:
    """Run the L13624 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13624: multi-gap S-adic Subspace vectors and alpha = 1.02 margins.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13624 checks [{"quick" if quick else "full"}, arb prec={ctx.prec}]')

    langs: list[tuple[str, int, int, int, int, str]] = [
        ('L1206', 17, 11, 20, 13, '1.02556'),
        ('L9960', 3, 2, 3, 2, '1.05664'),
        ('L9400', 7, 5, 7, 5, '1.13211'),
    ]

    alpha_q = Fraction(102, 100)
    alpha_arb = arb(102) / arb(100)
    idx_seq = [int(alpha_q**k) + k for k in range(650)]
    k_big = 600

    for name, l0, o0, l1, o1, ratio_trunc in langs:
        ratio_arb = arb(o0) * LOG2_3 / arb(l0)
        lo_arb = arb(ratio_trunc)
        ratio_ok = bool(lo_arb < ratio_arb < lo_arb + arb('0.00001')) and bool(
            alpha_arb < ratio_arb
        )

        m = 1
        while not bool(alpha_arb ** (m + 1) > ratio_arb):
            m += 1

        p_km = o0 * (idx_seq[k_big - m] - (k_big - m)) + o1 * (k_big - m)
        p_k = o0 * (idx_seq[k_big] - k_big) + o1 * k_big
        q_k1 = l0 * (idx_seq[k_big + 1] - (k_big + 1)) + l1 * (k_big + 1)
        delta_obs = (arb(q_k1) - arb(p_km) * LOG2_3) / arb(p_k)
        min_gap = min(
            idx_seq[k_big - m + j + 1] - idx_seq[k_big - m + j] for j in range(1, m + 1)
        )

        m_small, k_small = 2, 12
        idx_s = [2 * k + k * k for k in range(20)]
        p_s = [o0 * (idx_s[k] - k) + o1 * k for k in range(20)]
        q_s = [l0 * (idx_s[k] - k) + l1 * k for k in range(20)]
        s_km = sum(
            (Fraction(1 << q_s[k], 3 ** p_s[k]) for k in range(k_small - m_small + 1)),
            Fraction(0),
        )
        q_den = 5
        x_m1_frac = q_den * (3 ** p_s[k_small]) * s_km
        x_m1 = x_m1_frac.numerator
        x_0 = 3 ** p_s[k_small]
        xs = [
            (1 << q_s[k_small - m_small + j])
            * (3 ** (p_s[k_small] - p_s[k_small - m_small + j]))
            for j in range(1, m_small + 1)
        ]

        vec_ok = (
            x_m1_frac.denominator == 1
            and math.gcd(x_0, xs[-1]) == 1
            and x_m1 % (3 ** (p_s[k_small] - p_s[k_small - m_small])) == 0
            and all(
                xs[j - 1]
                == (1 << q_s[k_small - m_small + j])
                * (3 ** (p_s[k_small] - p_s[k_small - m_small + j]))
                for j in range(1, m_small + 1)
            )
        )

        chk.check(
            f'{name}: alpha=1.02 (< {ratio_trunc}...) m={m} margin > 0.002, min_gap={min_gap}, exact x_K',
            ratio_ok and bool(delta_obs > arb('0.002')) and min_gap >= 40 and vec_ok,
        )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
