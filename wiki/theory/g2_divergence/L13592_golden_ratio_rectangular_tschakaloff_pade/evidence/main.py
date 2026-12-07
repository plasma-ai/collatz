#!/usr/bin/env python3
"""Exact Fraction/int and 256-bit flint.arb verification for L13592.

Verifies the golden-ratio rectangular Tschakaloff-Pade construction:
  1. 256-bit flint.arb enclosures of (log_2 3)/phi, 8/5 > log_2 3, and
     144/89 > log_2 3.
  2. Exact q-binomial Pade vanishing, exact 2-adic remainder valuation V_k,
     strictly increasing subsequent valuations, exact denominator clearing
     Lambda_k = 3^(b D_k + f m), oddness of Q_hat_k, and certified arb
     archimedean bounds across seven parameter families.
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


def v2_frac(x: Fraction) -> int:
    """Return the 2-adic valuation of a nonzero Fraction."""
    if x == 0:
        raise ValueError('v2_frac requires a nonzero Fraction')
    return v2_int(x.numerator) - v2_int(x.denominator)


def q_binom(n: int, j: int, q: Fraction) -> Fraction:
    """Return the exact Gaussian binomial coefficient [n choose j]_q."""
    if j < 0 or j > n:
        return Fraction(0)
    num = Fraction(1)
    den = Fraction(1)
    for i in range(1, j + 1):
        num *= 1 - q ** (n - j + i)
        den *= 1 - q**i
    return num / den


def cq_lower_bound(q: Fraction) -> arb:
    """Return a rigorous 256-bit arb lower bound on c_q = prod_{i>=1} (1 - q^i)."""
    q_arb = arb(q.numerator) / q.denominator
    i0 = 1
    while not bool(q_arb**i0 <= (1 - q_arb) / 2):
        i0 += 1
    prod = arb(1)
    for i in range(1, i0):
        prod *= 1 - q_arb**i
    return prod * (1 - q_arb**i0 / (1 - q_arb))


def main(argv: list[str] | None = None) -> int:
    """Run the L13592 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13592: golden-ratio rectangular Tschakaloff-Pade identities and bounds.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    checker = Checker()
    t0 = time.time()
    print(f'L13592 checks [{"quick" if quick else "full"}]')

    alpha_arb = log2_arb(arb(3))
    phi_arb = (1 + arb(5).sqrt()) / 2
    thresh = alpha_arb / phi_arb
    checker.check(
        '256-bit arb threshold 0.979560696 < (log_2 3)/phi < 0.979560697, 8/5 > log_2 3, 144/89 > log_2 3',
        bool(arb('0.979560696') < thresh < arb('0.979560697'))
        and bool(arb(8) / 5 > alpha_arb)
        and bool(arb(144) / 89 > alpha_arb),
    )

    cases: list[tuple[str, int, int, int, int, int, int, int]] = [
        ('q=2/3, u=4/3, (2,1)', 1, 1, 2, 1, 2, 1, 2 if quick else 4),
        ('q=2/3, u=2/3, (3,2)', 1, 1, 1, 1, 3, 2, 2 if quick else 3),
        ('q=4/9, u=8/9, (2,1)', 2, 2, 3, 2, 2, 1, 2 if quick else 3),
        (
            'L1206 B0: 2^17/3^11, u=2^20/3^13, (2,1)',
            17,
            11,
            20,
            13,
            2,
            1,
            1 if quick else 2,
        ),
        ('L9960: 8/9, u=8/9, (2,1)', 3, 2, 3, 2, 2, 1, 2 if quick else 3),
        ('L9400: 128/243, u=128/243, (2,1)', 7, 5, 7, 5, 2, 1, 2 if quick else 3),
        ('Sub-unit 49/50, u=1, (8,5)', 49, 50, 0, 0, 8, 5, 1),
    ]

    for label, al, b, e, f, p, s, max_k in cases:
        q = Fraction(1 << al, 3**b)
        u = Fraction(1 << e, 3**f)
        delta_quad = ((p * p + 2 * p * s) * al - (p * p + s * s) * b * alpha_arb) / 2
        cq_lb = cq_lower_bound(q)
        u_arb = arb(u.numerator) / u.denominator
        u1_arb = u_arb if bool(u_arb >= 1) else arb(1)

        case_ok = bool(delta_quad > 0) and bool(cq_lb > 0)
        for k in range(1, max_k + 1):
            m, n = p * k, s * k
            q_coeffs = [
                ((-1) ** j) * q_binom(n, j, q) * (q ** (j * m)) for j in range(n + 1)
            ]
            deg_t = m + n + 4
            t_coeffs = [q ** (ell * (ell - 1) // 2) for ell in range(deg_t + 1)]
            conv = [Fraction(0)] * (deg_t + 1)
            for j in range(n + 1):
                for t in range(deg_t + 1 - j):
                    conv[j + t] += q_coeffs[j] * t_coeffs[t]
            p_coeffs = conv[: m + 1]

            if any(conv[ell] != 0 for ell in range(m + 1, m + n + 1)):
                case_ok = False
            v_expected = al * (m * (m + 1) // 2 + m * n) + e * (m + n + 1)
            r_lead = conv[m + n + 1] * (u ** (m + n + 1))
            if r_lead == 0 or v2_frac(r_lead) != v_expected:
                case_ok = False
            prev_v = v_expected
            for ell in range(m + n + 2, deg_t + 1):
                term = conv[ell] * (u**ell)
                if term == 0:
                    case_ok = False
                    break
                cur_v = v2_frac(term)
                if cur_v != prev_v + al * (ell - 1 - n) + e or cur_v <= prev_v:
                    case_ok = False
                prev_v = cur_v

            d_k = m * (m - 1) // 2 + n * (n + 1) // 2
            if 2 * d_k != (p * p + s * s) * k * k + (s - p) * k or d_k < m * n:
                case_ok = False
            lambda_k = 3 ** (b * d_k + f * m)
            q_val = sum(q_coeffs[j] * (u**j) for j in range(n + 1))
            p_val = sum(p_coeffs[ell] * (u**ell) for ell in range(m + 1))
            q_hat = lambda_k * q_val
            p_hat = lambda_k * p_val
            if (
                q_hat.denominator != 1
                or p_hat.denominator != 1
                or v2_int(q_hat.numerator) != 0
            ):
                case_ok = False

            q_val_arb = abs(arb(q_val.numerator) / q_val.denominator)
            p_val_arb = abs(arb(p_val.numerator) / p_val.denominator)
            if not bool(q_val_arb <= (n + 1) * (u1_arb**n) / cq_lb):
                case_ok = False
            if not bool(p_val_arb <= ((m + 1) ** 2) * (u1_arb**m) / cq_lb):
                case_ok = False

        checker.check(
            f'{label}: exact Pade vanishing, V_k, Lambda_k, odd Q_hat, norms (k=1..{max_k})',
            case_ok,
        )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
