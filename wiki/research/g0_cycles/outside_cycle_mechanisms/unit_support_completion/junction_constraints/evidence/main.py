"""Rebuild exact junction constraints and finite approximation witnesses.

Default: all literal controls, full-index and congruence witnesses, rational
elliptic operations, three diagonal-pencil tests, Padé degrees zero to eight,
and shifted Hermite residue degrees zero to six, with exact arithmetic.
Also verifies return arithmetic, saturated and weighted bases, signed Pell
tubes, the Matveev conductor-gap reduction, and block exchanges. Finite
exploration does not establish uniform Pell separation or cyclic extraction.
"""

from pathlib import Path
import json

from tools import Checker, evidence_parser
from util import conductor, hermite, operations, return_checks, return_rows, rows


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for module in (rows, operations, hermite, conductor, return_rows):
        live = False
        try:
            module.check(False, 'deliberate failure test')
        except ArithmeticError:
            live = True
        checker.check(f'{module.__name__} obligations survive optimization', live)
    result = {
        'rows': rows.run(),
        'operations': operations.run(),
        'hermite': hermite.run(),
    }
    r, o = result['rows'], result['operations']
    checker.check(
        'twenty exact full-index-one rows',
        r['all_fundamental_window']['length'] == 20
        and r['all_fundamental_window']['q'] == 1,
    )
    checker.check(
        'genuine half-proper ordinary junction',
        r['proper_half_junction']['full_indices'] == [1, 5]
        and r['proper_half_junction']['middle'] == 391757527,
    )
    checker.check(
        'native and literal rational controls', len(r['literal_controls']) == 6
    )
    checker.check('declared dyadic domain', r['dyadic_row_checks'] == 867)
    checker.check(
        'divisibility is weaker than square matching',
        len(r['large_a_divisibility_candidates']) == 31
        and not any(x['S_square'] for x in r['large_a_divisibility_candidates']),
    )
    checker.check(
        'fixed-index residue screens have no empty intersection',
        len(r['fixed_index_DP_local_tests']) == 44
        and all(x['common_residues'] for x in r['fixed_index_DP_local_tests']),
    )
    checker.check(
        'all stated uniform-bound constant checks', r['uniform_constant_checks']
    )
    checker.check(
        'three fivefold denominator controls', len(o['elliptic_first_tests']) == 3
    )
    checker.check(
        'local dyadic divisibility counterexample',
        o['dyadic_gain_local_counterexample']['gap_mod_c'] == 12
        and o['dyadic_gain_local_counterexample']['modulus'] == 28672,
    )
    checker.check(
        'complete finite Pade test domain',
        len(o['pade_first_tests']) == 27 and o['pade_determinant_samples'] == 126,
    )
    checker.check('complete finite residue test domain', len(result['hermite']) == 38)
    result['return_arithmetic'] = return_checks.run(checker)
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    (output / 'witnesses.json').write_text(json.dumps(result, indent=2) + '\n')
    print('Exact witnesses retained; no integral source or cyclic return inferred.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
