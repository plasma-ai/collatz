"""Check complete-row budgets and literal polynomial source forms.

Run: uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/evidence/main.py

Domain: seven complete-row fixtures and every block/partition refund optimum;
the rational spike construction through stage 18 and its one finite integer
realizer; native/twin canonical quotients at r=2,4,8,16; index-three scaling
at r=4,8,12,16 and independent-vector rounding at r=2,4,8; literal polynomial
systems at r=1,2,3,4,6,8, their minimum overheads, full integer saturations,
two extra-degree repairs, complete source images and the source-seven control.

Required inputs are assets/parameters.json, assets/polynomial_vectors.json,
the earlier alternating-gap and profile-twin fixtures, and the retained
homogeneous guards of L11702. Every generated table is recomputed. All forms
pay their whole gcd and both original endpoint residuals. Integer arithmetic
certifies the four positive gain lower bounds; logarithms are diagnostics.
Dependencies: standard library, python-flint and tools.Checker. Expected full
runtime under five minutes, no quick mode. These finite author checks do not
prove a cofinal price, an ineffective constant, or actual-H1 acquisition.
All obligations remain active under Python -O.
"""

import contextlib
import json
import sys
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))

import certificate_checks
import epoch_attack
import image_repair
import index_three
import phase_barrier
import q_margin
import q_polynomial
import q_repair
import quotient_attack
import saturate_repair
import thin_spikes
from common import ASSETS, OUT, model


def two_state_identity():
    q = F(2, 3)
    c = lambda i: i * (i - 1) // 2
    b = lambda i: 7 if i % 2 == 0 else 2
    for i in range(2, 20):
        model.need(b(i) * q**c(i) == q * b(i - 2) * q**c(i - 2) * q**(2 * (i - 2)), 'literal two-state recurrence')
    coefficients = [F(1), F(-7, 3), F(4, 9), F(2, 5), F(-3, 7)]
    for k in range(len(coefficients) - 1, 20):
        y = q**(1 - k)
        even = sum((a * q**c(j) * y**j for j, a in enumerate(coefficients) if j % 2 == 0), F())
        odd = sum((a * q**c(j) * y**j for j, a in enumerate(coefficients) if j % 2), F())
        direct = sum((a * b(k - j) * q**c(k - j) for j, a in enumerate(coefficients)), F()) / q**c(k)
        model.need(direct == b(k) * even + b(k - 1) * odd, 'exact parity-grid interpolation identity')


def polynomials():
    params = json.loads((ASSETS / 'parameters.json').read_text())
    for r in params['orders']:
        affine = q_polynomial.ranktest(r, 'affine')
        native = q_polynomial.ranktest(r, 'native')
        model.need(affine['modular_nullity'] == 1, 'affine Gaussian control')
        model.need(native['modular_nullity'] == 0, 'zero-overhead nonlinear failure')
    q_repair.main()
    records = json.loads((OUT / 'q_repair.json').read_text())
    model.need([r['r'] for r in records] == params['orders'], 'all declared orders')
    model.need([r['minimum_overhead'] for r in records] == params['minimum_tau'], 'minimum polynomial overheads')
    model.need([r['exact_nullity'] for r in records] == params['minimum_rank'], 'exact minimum-overhead ranks')
    saturate_repair.main()
    q_margin.main()
    selected = {r['r']: r for r in json.loads((OUT / 'q_saturated.json').read_text())}
    selected.update({r['r']: r for r in json.loads((OUT / 'q_margin.json').read_text())})
    witnesses = json.loads((ASSETS / 'polynomial_vectors.json').read_text())
    model.need([w['r'] for w in witnesses] == params['orders'], 'all retained coefficient witnesses')
    for witness in witnesses:
        rec = selected[witness['r']]
        model.need(witness['tau'] == rec.get('overhead', rec.get('minimum_overhead')), 'retained exponent support')
        # This reconstructs every input integer, not a digest or a cached verdict.
        actual = json.loads(json.dumps([f['vector'] for f in rec['forms']]))
        model.need(actual == witness['vectors'], 'retained whole-kernel basis reconstructed')
    image_repair.main()
    image_repair.main(saturated=True)
    image_repair.main(margin=True)
    phase_barrier.main()
    phase = json.loads((OUT / 'phase_barrier.json').read_text())
    model.need(all(phase[k] == v for k, v in params['phase_parameters'].items()), 'complete native phase parameters')
    certificate_checks.main()
    model.need(3**200 < 2**317, 'strict rational certificate for the depth-drop constant')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    sys.set_int_max_str_digits(0)
    checker = Checker()
    jobs = [
        ('complete epoch identities, bank bounds and all-partition refunds', epoch_attack.main),
        ('thin spikes and the ordinary-integrality boundary', thin_spikes.main),
        ('actual canonical quotients, ternary images and common lifts', quotient_attack.main),
        ('index-three scaling and independent-vector rounding', index_three.main),
        ('two-state recurrence and parity-grid reformulation', two_state_identity),
        ('literal polynomial repairs, saturation and full primitive prices', polynomials),
    ]
    for label, function in jobs:
        try:
            with (OUT / (function.__module__ + '.txt')).open('w') as log:
                with contextlib.redirect_stdout(log):
                    function()
        except Exception as error:
            checker.check(label, False, repr(error))
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
