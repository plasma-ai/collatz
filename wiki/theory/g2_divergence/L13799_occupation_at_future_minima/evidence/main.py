"""Verify the spectral estimate in L13799 for order 12 and weight 41/25.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L13799_occupation_at_future_minima/evidence/main.py

Uses L13630 with NumPy to propose an integer vector and check the
matrix products in a guarded range. The power comparisons use Python
integers. The final inequalities use 256-bit balls from python-flint.
Both modes check all 1024 by 2048 entries and take about a minute.
The reduction from orbit counts to this inequality is analytical.
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path
import runpy

import flint

from tools import Checker, evidence_parser


def main() -> int:
    """Verify the finite input to the occupation bound."""
    evidence_parser(__doc__).parse_args()
    chk = Checker()
    source = (
        Path(__file__).resolve().parents[3]
        / 'spine_potential/L13630_base2_spectral_transfer_operator/evidence/main.py'
    )
    certify = runpy.run_path(str(source))['certify_base2_spectral']
    _, numerator, denominator, safe = certify(11, Fraction(41, 25), 12)
    chk.check('Positive vector and safe integer products', safe)
    chk.check('Order 12 spectral bound', numerator * 10**6 <= 2307770049 * denominator)

    flint.ctx.prec = 256
    f = (flint.arb(2307770049) / 625000000).log() / (2 * flint.arb(2).log())
    a = (flint.arb(41) / 25).log() / flint.arb(3).log()
    gamma = 24 * (f - a) / 13
    chk.check('Occupation exponent below 0.9083', bool(gamma < flint.arb(9083) / 10000))
    chk.check('Strict cost for growth', bool(24 * a > 11 * gamma))
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
