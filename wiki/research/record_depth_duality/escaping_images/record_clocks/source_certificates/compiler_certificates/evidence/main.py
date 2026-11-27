"""Exact finite certificates for native compilers and scoped obstructions.

Reconstruct the full polynomial-offset classification, one/two-symbol compiler
minima, two uncovered palettes, native carry graphs, constrained-language
fixtures, repetition prices, the 9/8 and 2187/2048 dictionaries, extended
compiler graphs, complete inverse thresholds and signed native carry witnesses. Arithmetic
is exact except for separately labelled Fourier/logarithm diagnostics. The
Fourier bound itself has a written analytic proof. Dependencies are the
repository environment, including NumPy. --quick runs the same coverage.
No cached output, private input, network or Lean is used. Finite tests do not
exclude an infinite positive integer source or prove Collatz boundedness.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import (
    carry_graphs,
    control_grammars,
    endpoint_checks,
    formal_palette,
    local_obstructions,
    lookahead,
    native,
    palette_cover,
    stateful,
)

OUTPUT = Path(__file__).resolve().parent / 'output'


def need(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def polynomial_checks():
    result = native.certify()
    need(result['cube_counts'] == {1: 210, 2: 65}, 'complete offset cubes')
    singles = sorted(
        (r['weights'][0] * r['signs'][0], r['constant'])
        for r in result['cubes']
        if len(r['weights']) == 1
    )
    need(
        singles
        == [
            (17, 12),
            (26, 21),
            (32, 27),
            (36, 31),
            (39, 32),
            (48, 41),
            (54, 47),
            (58, 51),
            (72, 62),
            (81, 71),
            (87, 77),
            (91, 81),
        ],
        'single coefficient classification',
    )
    mixed = sorted(
        (
            max(a * s for a, s in zip(r['weights'], r['signs'])),
            min(a * s for a, s in zip(r['weights'], r['signs'])),
            r['constant'],
            r['min_ratio_to_g'],
        )
        for r in result['cubes']
        if len(r['weights']) == 2
    )
    need(
        mixed
        == [
            (80, -54, 21, '783/8'),
            (90, -32, 51, '117/4'),
            (120, -81, 32, '2349/16'),
            (135, -48, 77, '351/8'),
            (152, -135, 12, '2457/16'),
            (171, -80, 81, '153/8'),
        ],
        'two coefficient classification',
    )
    need(
        [r['output_words'] for r in result['grouping']] == [21, 1001, 54264],
        'complete grouped alphabets',
    )
    for row in result['grouping']:
        need(
            [(r['u'], r['c']) for r in row['mappings']]
            == [(17, 12), (26, 21), (32, 27)],
            'grouped affine minima',
        )
    return result


def stateful_checks():
    one = stateful.certify()
    need(
        one['candidates'] == [223, 226] and len(one['embeddings']) == 1,
        'complete one-symbol candidates',
    )
    row = one['embeddings'][0]
    need(
        row['U'] == [1088, 1224]
        and row['c'] == ['6', '113/16']
        and row['words'] == [['1111100', '1111101100'], ['1110', '1111100']],
        'unique one-symbol optimum',
    )
    two = lookahead.certify()
    need(
        two['candidate_counts'] == [28612, 3663, 3674, 28612]
        and two['common_cores'] == 508
        and two['edge_tests'] == 4120
        and len(two['embeddings']) == 1,
        'complete two-symbol join',
    )
    row = two['embeddings'][0]
    need(
        row['U'] == [139264, 139264, 156672, 156672]
        and row['c'] == ['6', '6', '113/16', '113/16']
        and row['native_replays'] == 128,
        'unique two-symbol optimum',
    )
    return {'one_symbol': one, 'two_symbols': two}


def broader_carries():
    graphs = carry_graphs.certify()
    need(
        (graphs['graphs'], graphs['states']) == (7679, 957461),
        'complete odd-denominator graph range',
    )
    ratios = {(row['u'], row['v']) for row in graphs['universal']}
    need({(272, 27), (416, 27)} <= ratios, 'proper-residue full-future examples')
    cover = palette_cover.certify()
    need(
        (
            cover['pairs'],
            cover['odd_modulus'],
            cover['prefix'],
            cover['original_g'],
            cover['original_x'],
            cover['direct_candidate_replays'],
        )
        == (
            5514,
            '121840497753975',
            '01000',
            '1170106296699949726367250',
            '42123826681198190149221031',
            30739,
        ),
        'joint native uncovered witness',
    )
    return {'odd_graphs': graphs, 'joint_cover': cover}


def language_checks():
    overlap = local_obstructions.overlap_tests()
    need(
        (overlap['native_words'], overlap['periodic_words']) == (1216, 840),
        'complete no-triples ranges',
    )
    need(
        overlap['zero_margin'] == overlap['one_margin'] == '712171/12251755',
        'exact overlap margin',
    )
    filters = local_obstructions.constrained_filter_tests()
    need(
        (
            filters['coefficients_tested'],
            filters['binary_filters'],
            len(filters['native_filters']),
        )
        == (6560, 28, 8),
        'small filter audit',
    )
    rigidity = local_obstructions.local_rigidity_tests()
    need(
        (
            rigidity['bridge_length'],
            rigidity['block_move_size'],
            rigidity['maximum_coefficient_in_rigidity_identity'],
            rigidity['coprime_residue_graphs'],
        )
        == (2, 3, 4, 99),
        'local rigidity bridge and permutation fixtures',
    )
    return {'overlap': overlap, 'filters': filters, 'rigidity': rigidity}


def repetition_checks():
    result = local_obstructions.repetition_tests()
    need(
        (result['periodic_approximants'], result['repeated_contexts']) == (450, 516),
        'complete periodic and centered-context ranges',
    )
    return result


def further_grammars():
    result = control_grammars.certify()
    need(
        [r['native_output_words'] for r in result] == [3, 330]
        and [r['source_coset_for_epsilon_one'] for r in result] == [7, 221],
        'complete native alphabets and source guards',
    )
    need(
        [r['minimal_integer_affine'] for r in result]
        == [
            {'u': 2, 'c': -5, 'words': ['110', '101']},
            {'u': 1, 'c': -34, 'words': ['01111011100', '11011001110']},
        ],
        'affine minima at both additional bases',
    )
    need(all(r['replayed_sources'] == 64 for r in result), 'complete native replay')
    return result


def main():
    evidence_parser(__doc__).parse_args()
    OUTPUT.mkdir(exist_ok=True)
    checker = Checker()
    results = {}
    checks = [
        ('polynomial native compilers', polynomial_checks),
        ('one and two symbol compilers', stateful_checks),
        ('broader native carry palettes', broader_carries),
        ('same-grammar rational palette', formal_palette.certify),
        ('overlap language and local rigidity', language_checks),
        ('two-place repetition price', repetition_checks),
        ('Fourier numerical diagnostics', local_obstructions.fourier_tests),
        ('additional native grammars', further_grammars),
        ('extended finite compiler graphs', endpoint_checks.compiler_extensions),
        ('initial-state compiler palettes', endpoint_checks.initial_state_floors),
        ('periodic endpoint cycle bounds', endpoint_checks.cycle_bounds),
        ('complete inverse threshold recurrence', endpoint_checks.inverse_recurrence),
        (
            'bounded-slope histories and hybrid bills',
            endpoint_checks.bounded_history_tests,
        ),
        ('complete dyadic floor decisions', endpoint_checks.complete_dyadic_tests),
        ('native carry and closure witnesses', endpoint_checks.exact_witnesses),
        ('finite signed-clock repair tests', endpoint_checks.carry_search_tests),
    ]
    for name, check in checks:
        try:
            results[name] = check()
        except Exception as error:
            checker.check(name, False, repr(error))
        else:
            checker.check(name, True)
    (OUTPUT / 'details.json').write_text(json.dumps(results, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
