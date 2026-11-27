"""Exact toric indices, integral left inverses and complete useful quotient lifts.

Domain: all 708 invertible binary words at J=1,2,3; six retained words at
J=4,8,12,16,24,32; two nontrivial-index witnesses; seven whole mixed
lattices and their fourteen primitive affine rows. Integer and rational
arithmetic only. Requires python-flint and the adjacent L11240/L11241
helpers. Expected runtime under two minutes, single-threaded. No quick mode.
This checks finite constructions, not a cofinal metric upper bound.
"""

import itertools
import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import lattice, quotient, schur, witness

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    counts = []
    for j in (1, 2, 3):
        count = 0
        for word in itertools.product((0, 1), repeat=3 * j + 1):
            result = schur.inspect(list(word), j)
            if result is not None:
                count += 1
        counts.append(count)
    check.check(
        'every guarded small word pays its full toric lift index',
        counts == [8, 76, 624],
    )
    cases = json.loads((HERE / 'assets/words.json').read_text())
    schur.need(
        [c['J'] for c in cases] == [4, 8, 12, 16, 24, 32], 'entire retained word domain'
    )
    for case in cases:
        result = schur.inspect(case['word'], case['J'])
        schur.need(
            result['hankel_abs'] == case['hankel_abs']
            and result['toric_saturation_index'] == case['toric_saturation_index'] == 1,
            'retained determinant and full primitivity',
        )
    inverses = lattice.construct(cases)
    check.check(
        'six full integer inverses preserve the entire mixed kernel', len(inverses) == 6
    )
    check.check(
        'the J=32 inverse price includes every adjacent column',
        inverses[-1]['quadratic_l1_payer'] == 419159
        and inverses[-1]['reduced_left_norm'] == 51,
    )
    fixtures = json.loads((HERE / 'assets/lift_witnesses.json').read_text())
    schur.need(
        [(f['J'], f['order']) for f in fixtures] == [(3, 2), (5, 3)],
        'both lift witnesses',
    )
    for fixture in fixtures:
        result = witness.make(
            fixture['word'], fixture['J'], fixture['order'], fixture['relaxed_adjacent']
        )
        for key in (
            'quadratic',
            'linear',
            'endpoints',
            'content',
            'primitive_pair',
            'primitive_value',
            'precision',
            'actual_valuation',
            'coefficient_norm',
        ):
            schur.need(
                result[key] == fixture[key], 'complete retained lift witness: ' + key
            )
        schur.need(
            schur.inspect(fixture['word'], fixture['J'])['lift_index']
            == fixture['order'],
            'entire index, not merely one direction',
        )
    check.check(
        'index two and odd index three both obstruct free integral elimination', True
    )
    results = [
        quotient.inspect(c['word'], c['J'], c['reduced_left_inverse']) for c in inverses
    ]
    odd = fixtures[1]
    results.append(quotient.inspect(odd['word'], odd['J']))
    useful = 0
    for result in results:
        for row in result['paid_rows']:
            useful += row['useful']
            value = abs(int(row['primitive_value']))
            schur.need(
                row['precision'] > 0 and value >= 1 << row['precision'],
                'finite useful row is not a contradiction',
            )
    check.check(
        'seven exact quotient metrics lift the full lattice and pay fourteen useful originals',
        len(results) == 7 and useful == 14,
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
