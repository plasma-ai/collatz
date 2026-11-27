# evidence: full
"""Recompute the exact m=9371 quotient-order counterexample for L9254.
uv run --no-sync python wiki/theory/models_computation/L9254_binary_kernel_all_length_spanning/evidence/main.py
Python integers and python-flint rational polynomials; about two minutes,
under 4 GiB. Reads the retained full period; verifies Bezout, the quotient
solution, its exact denominator, and the strict integer comparison. The
mathematical bridge from that denominator to all spanning sets is in the
refutation, not established by a lattice reduction or this computation alone.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import flint

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    sys.set_int_max_str_digits(100000)
    data = json.loads(
        (Path(__file__).parent / 'assets/periodic_defect.json').read_text()
    )
    m = data['m']
    bits = [int(x) for x in data['period_bits']]
    c = Checker()
    if not c.check(
        'full binary period', m == 9371 and len(bits) == m and set(bits) == {0, 1}
    ):
        return c.finish()
    f = flint.fmpq_poly(bits)
    phi = flint.fmpq_poly([1] * m)
    gcd, inv, aux = f.xgcd(phi)
    if not c.check('coprime with Phi', gcd == 1 and f * inv + phi * aux == 1):
        return c.finish()
    target = flint.fmpq_poly([0] * (m - 1) + [1])
    y = (inv * target) % phi
    c.check(
        'gauge-fixed quotient solution',
        y.degree() <= m - 2 and (f * y - target) % phi == 0,
    )
    D = 1
    for x in y:
        D = math.lcm(D, int(x.denominator))
    c.check('retained exact denominator', int(data['denominator']) == D)
    c.check(
        'strictly exceeds the spanning allowance', D * 243 ** (2 * m) > 128 ** (3 * m)
    )
    c.check(
        'short useful direction survives',
        106 * (243**m - 128**m) * 243**m > 2 * 128 ** (2 * m),
    )
    return c.finish()


if __name__ == '__main__':
    raise SystemExit(main())
