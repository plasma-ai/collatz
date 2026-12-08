#!/usr/bin/env python3
"""Structural and small-instance checks for L13655 (ExtendedRiemannHypothesis.lean)."""

from __future__ import annotations

import sys

from flint import acb, arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 128


def main(argv: list[str] | None = None) -> int:
    """Run structural checks for L13655 and return process exit code."""
    parser = evidence_parser(
        'Check L13655 (ExtendedRiemannHypothesis.lean) residues and critical-line sanity.'
    )
    parser.parse_args(argv)

    chk = Checker()

    # 1. Class-number-formula residues Z_F(1) = Res_{s=1} zeta_F(s) > 0.
    pi = arb.pi()
    res_q = arb(1)
    res_qi = pi / 4
    sqrt5 = arb(5).sqrt()
    res_q5 = (2 / sqrt5) * ((1 + sqrt5) / 2).log()
    res_ok = bool(res_q > 0) and bool(res_qi > 0) and bool(res_q5 > 0)
    chk.check(
        'Class-number-formula residues Z_F(1) > 0 for Q, Q(i), Q(sqrt(5))',
        res_ok,
    )

    # 2. Agreement of (s - 1) * zeta(s) on Re(s) > 1: at s = 2, Z_Q(2) = pi^2 / 6.
    z2 = acb(2).zeta()
    expected_z2 = acb(pi**2 / 6)
    z2_ok = bool(abs(z2 - expected_z2) < arb('1e-30'))
    chk.check('Z_Q(2) = (2 - 1) * zeta(2) = pi^2 / 6 to 1e-30', z2_ok)

    # 3. First nontrivial zero of zeta_Q on Re(s) = 1/2 near t = 14.134725...
    # Check |zeta(1/2 + i t0)| is tiny at t0 = 14.134725141734693790457251983562
    # while |zeta(1/2 + 14i)| > 1/10 (non-identically-zero).
    t0 = arb('14.134725141734693790457251983562')
    val_at_zero = acb(arb(1) / 2, t0).zeta()
    val_away = acb(arb(1) / 2, arb(14)).zeta()
    zero_ok = bool(abs(val_at_zero) < arb('1e-25')) and bool(abs(val_away) > arb('0.1'))
    chk.check(
        'First nontrivial zero of zeta_Q lies on Re(s) = 1/2 near t = 14.134725...',
        zero_ok,
    )

    # 4. Trivial zeros s = -2, -4, -6 have Re(s) <= 0 (excluded from Re(s) > 0).
    triv_ok = all(
        bool(abs(acb(-2 * k).zeta()) < arb('1e-30')) and (-2 * k <= 0)
        for k in (1, 2, 3)
    )
    chk.check('Trivial zeros s = -2, -4, -6 vanish and satisfy Re(s) <= 0', triv_ok)

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
