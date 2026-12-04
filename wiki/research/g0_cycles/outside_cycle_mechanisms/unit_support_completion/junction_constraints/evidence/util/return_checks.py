"""Rebuild return-arithmetic and integral-lattice certificates."""

import json
from pathlib import Path

import sympy as sy

from . import (
    conductor,
    pade_lattice,
    return_rows,
    saturation,
    sharp_tube,
    twist_division,
)


def run(checker):
    result = {
        'closure_coordinates': return_rows.closure_coordinates(),
        'approximants': return_rows.approximants(),
        'monomial_units': return_rows.monomial_tests(),
        'ideal_tests': return_rows.ideal_tests(),
        'holonomy_and_swaps': return_rows.holonomy_and_descent(),
        'asymmetric_forms': [pade_lattice.test(2**a, 7) for a in range(4, 11)]
        + [pade_lattice.test(16, 7, 3, 1)],
        'content_tests': twist_division.contents(),
        'twist_division': twist_division.twist(),
        'saturated_modules': [saturation.test(1, 1), saturation.test(3, 1)],
        'duality': sharp_tube.dual_identity(),
        'coarse_tube_false_candidates': sharp_tube.ghost_tests(),
        'sharp_intervals': sharp_tube.sharpen_existing_witnesses(),
        'non_native_conic_control': sharp_tube.integral_control(),
        'signed_tube_tests': sharp_tube.signed_tube_tests(),
        'conductor_gap': conductor.conductor_certificate(),
        'block_exchanges': conductor.block_tests(),
    }
    checker.check(
        'three power-ring cofactor controls', len(result['closure_coordinates']) == 3
    )
    checker.check(
        '120 repeated itineraries with fundamental ordinary rows',
        result['approximants']['words_checked'] == 120
        and result['approximants']['max_q'] == 2,
    )
    checker.check(
        'independent full-index checks',
        result['approximants']['independent_index_checks'] == 80,
    )
    checker.check(
        '494 reduced denominator prime occurrences',
        result['ideal_tests']['reduced_denominator_prime_checks'] == 494,
    )
    checker.check(
        'complete declared saturation domain',
        all(len(s['records']) == 9 for s in result['saturated_modules']),
    )
    assets = Path(__file__).resolve().parent.parent / 'assets' / 'weighted_bases.json'
    for frozen, rebuilt in zip(
        json.loads(assets.read_text()), result['saturated_modules'], strict=True
    ):
        original = sy.Matrix(rebuilt['records'][1]['evaluated_rows'])
        change = sy.Matrix(frozen['base_rows']) * original.inv()
        checker.check(
            'frozen evaluated basis spans the rebuilt saturated module',
            all(v.q == 1 for v in change) and abs(change.det()) == 1,
        )
    checker.check(
        'signed tube test domains',
        [r['checks'] for r in result['signed_tube_tests']] == [39990, 5704, 39990],
    )
    cert = result['conductor_gap']
    checker.check(
        'global conductor reduction ends at 44 exact cases',
        cert['reduction_threshold'] == 46 and len(cert['finite_checks']) == 44,
    )
    blocks = result['block_exchanges']
    checker.check(
        'complete block exchange first test',
        blocks['count'] == 165656 and blocks['paid_moves'] == 8,
    )
    checker.check(
        'native and literal rational endpoint controls',
        len(blocks['full_controls']) == 6,
    )
    return result
