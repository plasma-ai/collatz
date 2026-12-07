#!/usr/bin/env python3
"""Exact Fraction and 133-bit flint.arb verification for L13617.

Verifies:
  1. Exact rational identities for beta = 9273/10000 (L13583):
     omega = 10000/19273, tau = 14273/19273, (1 - omega)/beta = omega,
     and omega/(2 kappa) = 50000/2563309 at kappa = 133/10.
  2. Certified 133-bit flint.arb enclosures for omega, tau,
     omega/(2 kappa), and d_8 omega under both L13583 and L980.
"""

from __future__ import annotations

import sys
import time
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.dps = 40  # ~133-bit certified ball arithmetic

LN2 = arb(2).log()
ALPHA = arb(3).log() / LN2
P0 = arb(1) / ALPHA
ONE = arb(1)
TWO = arb(2)


def h2_arb(x: arb) -> arb:
    """Return binary entropy H_2(x) in certified flint.arb arithmetic."""
    return -(x * x.log() + (ONE - x) * (ONE - x).log()) / LN2


def main(argv: list[str] | None = None) -> int:
    """Run the L13617 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13617: parametric and L13583-sharpened fixed-lag return constants.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13617 checks [{"quick" if quick else "full"}, arb dps={ctx.dps}]')

    beta_q = Fraction(9273, 10000)
    om_q = Fraction(1, 1) / (1 + beta_q)
    tau_q = Fraction(1, 1) - om_q / 2
    kappa_q = Fraction(133, 10)
    low_q = om_q / (2 * kappa_q)

    chk.check(
        'Exact Fraction identities for L13583 fixed-lag exponents',
        om_q == Fraction(10000, 19273)
        and tau_q == Fraction(14273, 19273)
        and (1 - om_q) / beta_q == om_q
        and low_q == Fraction(50000, 2563309),
    )

    beta_old = h2_arb(P0)
    beta_new = arb(9273) / arb(10000)
    om_old = ONE / (ONE + beta_old)
    tau_old = ONE - om_old / TWO
    om_new = ONE / (ONE + beta_new)
    tau_new = ONE - om_new / TWO

    kappa = arb(133) / arb(10)
    d8 = arb(354) / (arb(360) * ALPHA)
    low_old = om_old / (TWO * kappa)
    low_new = om_new / (TWO * kappa)
    hi_new = d8 * om_new

    chk.check(
        'L980 baseline enclosures (omega, tau, omega/(2 kappa))',
        bool(arb('0.51283220876') < om_old < arb('0.51283220877'))
        and bool(arb('0.74358389561') < tau_old < arb('0.74358389562'))
        and bool(arb('0.01927940634') < low_old < arb('0.01927940635')),
    )
    chk.check(
        'L13583 enclosures (omega, tau, omega/(2 kappa), d_8 omega) and strict sharpening',
        bool(beta_new < beta_old)
        and bool(om_new.overlaps(arb(10000) / arb(19273)))
        and bool(tau_new.overlaps(arb(14273) / arb(19273)))
        and bool(arb('0.51886058216') < om_new < arb('0.51886058217'))
        and bool(arb('0.74056970891') < tau_new < arb('0.74056970892'))
        and bool(arb('0.01950603692') < low_new < arb('0.01950603693'))
        and bool(arb('0.3219085029') < hi_new < arb('0.3219085030'))
        and bool(tau_new < tau_old)
        and bool(low_new > low_old),
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
