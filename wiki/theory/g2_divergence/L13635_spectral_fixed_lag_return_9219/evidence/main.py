"""Executable verification for L13635: dual-spectral fixed-lag return upgrade.

Certifies exact rational identities, threshold crossings (omega > 13/25,
tau < 37/50), and 256-bit flint.arb 10-digit downward truncations for
omega, tau, omega/(2 kappa), d_8, and d_8 omega at beta = 9219/10000,
plus strict improvement over the L13617 (L13583) and L980 baselines.
"""

from __future__ import annotations

from fractions import Fraction

import flint

from tools import Checker, evidence_parser

flint.ctx.dps = 80


def main() -> int:
    """Run all L13635 verification checks."""
    parser = evidence_parser('Verify L13635: dual-spectral fixed-lag return upgrade.')
    parser.parse_args()
    chk = Checker()

    arb = flint.arb
    ln2 = arb(2).log()
    alpha = arb(3).log() / ln2

    beta = Fraction(9219, 10000)
    omega = Fraction(1, 1) / (1 + beta)
    tau = Fraction(1, 1) - omega / 2
    kappa = Fraction(133, 10)
    rhin = omega / (2 * kappa)

    chk.check(
        'Exact rationals and barrier crossings: omega > 13/25, tau < 37/50, rhin = 50000/2556127',
        omega == Fraction(10000, 19219)
        and tau == Fraction(14219, 19219)
        and rhin == Fraction(50000, 2556127)
        and omega > Fraction(13, 25)
        and tau < Fraction(37, 50),
    )

    om_a = arb(omega.numerator) / arb(omega.denominator)
    tau_a = arb(tau.numerator) / arb(tau.denominator)
    rhin_a = arb(rhin.numerator) / arb(rhin.denominator)
    d8_a = (arb(354) / arb(360)) / alpha
    d8_om_a = d8_a * om_a

    chk.check(
        '256-bit arb downward truncations for omega, tau, rhin, d_8, d_8*omega',
        bool(arb('0.5203184348') < om_a < arb('0.5203184349'))
        and bool(arb('0.7398407825') < tau_a < arb('0.7398407826'))
        and bool(arb('0.0195608434') < rhin_a < arb('0.0195608435'))
        and bool(arb('0.6204142576') < d8_a < arb('0.6204142577'))
        and bool(arb('0.3228129755') < d8_om_a < arb('0.3228129756')),
    )

    # Strict comparison against L13617 (L13583, beta = 9273/10000) and L980
    om_13583 = Fraction(10000, 19273)
    tau_13583 = Fraction(14273, 19273)
    rhin_13583 = om_13583 / (2 * kappa)
    p0 = arb(1) / alpha
    h2_p0 = -(p0 * p0.log() + (arb(1) - p0) * (arb(1) - p0).log()) / ln2
    om_980 = arb(1) / (arb(1) + h2_p0)
    chk.check(
        'Strict improvement over L13617 (L13583) and L980 baselines',
        omega > om_13583
        and tau < tau_13583
        and rhin > rhin_13583
        and bool(om_a > om_980),
    )

    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
