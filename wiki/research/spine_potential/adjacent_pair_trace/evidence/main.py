"""Recompute exact finite adjacent-pair diagnostics, without an asymptotic claim.

Default: transitions, prefix laws through k=10, rational scale identities,
threshold and signed-gradient identities, control cycles,
complete signed survival cones at k=8,H=24, k=20 reset
diagnostics, and finite odd-count energy traces. Expected runtime: about a
minute; memory below 2 GiB. --quick omits the large cones, k=20 diagnostics
and longer energy samples, and does not verify their numerical statements.
"""

import json
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser
from util import endpoint, energy, late, operator, scale, state

HERE = Path(__file__).resolve().parent


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    data = {}
    for name, function in [('state', state.main), ('scale', scale.main),
                           ('operator', operator.main)]:
        try:
            data[name] = function()
            check.check(name + ': every declared exact obligation completed', True)
        except (AssertionError, ArithmeticError, ValueError) as error:
            check.check(name + ': every declared exact obligation completed', False, str(error))
    if args.quick:
        print('QUICK: omitted k=8,H=24 cones, k=20 diagnostics, and long energy samples.')
    else:
        try:
            cones = [state.transfer_check(8, 24, sign) for sign in (1, -1)]
            data['cones'] = cones
            expected = [
                ('19/32', '754911/16777216', '295/8192', '495/128'),
                ('39/64', '412895/16777216', '0', '963/256'),
            ]
            for row, (actual, signed, flux, budget) in zip(cones, expected, strict=True):
                check.check(f"complete cone, sign {row['offset']}",
                            row['actual'] == actual and row['signed_defect'] == signed
                            and row['boundary_flux'] == flux and row['absolute_budget'] == budget
                            and row['baseline'] == '9810721/16777216'
                            and row['initial_removed'] == '0' and row['kernel_cache'] == 312485)
            check.check('actual plus survival exceeds fair survival by the stated amount',
                        Fraction(cones[0]['actual']) - Fraction(cones[0]['baseline'])
                        == Fraction(150751, 16777216))
            rows = late.probe(20, 1)
            data['late_plus'] = rows
            table = {20: (626933, 40547), 40: (575427, 144433),
                     80: (481788, 384930), 160: (63645, 63307), 320: (30, 30)}
            observed = {r['time']: (r['active'], r['signed_l1']) for r in rows}
            check.check('exact displayed nonmonotone reset-error table',
                        all(observed[t] == pair for t, pair in table.items()))
            rows = late.probe(20, -1)
            data['late_minus'] = rows
            check.check('negative control at time 320',
                        (rows[-1]['time'], rows[-1]['active'], rows[-1]['signed_l1'])
                        == (320, 461084, 454496))
            first = endpoint.probe(20, 3, 1, [8])
            data['eight_bits'] = first
            check.check('exact eight-bit conditional total variation',
                        first['unresolved'] == 626933
                        and first['rows'][0]['tv_numerator'] == 106799746
                        and first['rows'][0]['tv_denominator'] == 536870912)
            data['energy'] = [energy.probe(k, horizon, multiplier, sign)
                              for multiplier, sign, max_k, horizon in
                              [(3, 1, 12, 512), (3, -1, 10, 512), (5, 1, 8, 128)]
                              for k in range(1, max_k + 1)]
            check.check('all finite energy, covariance and first-moment identities', True)
        except (AssertionError, ArithmeticError, ValueError) as error:
            check.check('full finite diagnostic coverage completed', False, str(error))
    (output / 'results.json').write_text(json.dumps(data, indent=2) + '\n')
    print('No fair-kernel tail, late integer estimate, or convergence theorem is inferred.')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
