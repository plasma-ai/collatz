"""Check changing-mass traces and the exact failures of two proposed suppliers.

From the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/changing_mass_trace/evidence/main.py

Default and --quick run the same full check. Exact integer/Fraction arithmetic;
Python and the repository tools package only. Normally below one minute, under
2 GiB, single threaded, and no files written. Inputs are the explicit words,
cycle vertices and separating functionals in assets/witnesses.json. Those are
witnesses, not cached success records; every obligation is recomputed.

Coverage: all 3003 positive (9,15) words and all 5005 positive (10,16) words
for normalized trace shape; all 2997 primitive (9,15) words against all six
(3,5) target words over the complete nonnegative real cone; the 51-letter
mass-nine family; the 918-letter support-cover fixture and all its affine
rows; all 21 or 19448 fixed-cell binary targets for the three stated sources;
all 279 vertices below the forcing-59 source maximum, by both a rank and a
functional-graph traversal; the 306-letter binary core model; eight signed,
trivial and multiplier-five controls. The proofs supply infinite scope, the
cone reduction and the bridge from graph coverage to the refutation. These
author checks do not prove L526 or independently verify any theorem.
"""

from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

from tools import evidence_parser
from util.trace_and_binary import (
    CHECKER, compositions, controls, numerator, period, phases, require,
    structured_trace, trace, trace_census,
)
from util.three_strand_family import family
from util.binary_repair import binary_targets, bounded_cycles, literal_cycle, padded_trace_tests
from util.binary_core import binary_rank, core_test
from util.trace_cone import census, cone_columns, mixture, nonnegative_solution, target_vector
from util.trace_cover import direct_fixture, mechanical


def main():
    evidence_parser(__doc__).parse_args()
    witness = json.loads((Path(__file__).parent / 'assets' / 'witnesses.json').read_text())
    cell9 = trace_census(9, 15, 3)
    cell10 = trace_census(10, 16, 2)
    require(cell9['counts']['all'] == 3003, 'complete order-three word domain')
    require(cell9['counts']['constant_primitive'] == 180, 'constant mass count')
    require(cell9['counts']['constant_primitive_coprime'] == 144, 'coprime constant mass')
    require(cell9['counts']['changing_primitive'] == 18, 'changing mass count')
    require(cell9['counts']['constant_repeat'] == 6, 'repeated order-three words')
    require(cell10['counts']['all'] == 5005, 'complete order-two word domain')
    require(cell10['counts']['constant_primitive'] == 230, 'half-fold count')
    require(cell10['counts']['constant_repeat'] == 35, 'repeated half words')
    require(cell10['counts'].get('changing_primitive', 0) == 0, 'no new half shape')
    control7 = structured_trace((1, 1, 1, 1, 1, 2, 3, 3))
    require(control7['gcd'] == 7 and control7['target_q'] == 1631,
            'noncoprime odd mass is retained')

    for p, q in [((1,) * 2, (1,) * 3), ((1,) * 3, (1,) * 4),
                 ((1, 2) * 2, (1, 2) * 3), ((2,) * 4, (1,) * 4)]:
        result = family(p, q)
        forcing = phases(result['word'])[0].denominator
        integer = trace(result['word'], 3, forcing=forcing)
        require(integer['source_q'] == integer['target_q'] == 1,
                'changed-forcing integer control; not forcing-one closure')
    result = family(witness['family_padding_p'], witness['family_padding_q'])
    word = tuple(witness['family_word'])
    require(result['word'] == word and (len(word), sum(word)) == (51, 81),
            'explicit large-minimum mass-nine source')
    require(F(result['source_min']) == F(7732327239810733427526491,
                                       264157676153700583101605), 'source minimum')
    require(F(result['source_min']) > 29 and result['source_q'] > 1,
            'large rational source is not an integer countercycle')
    require(F(result['target_min']) == F(251999171, 5077565), 'target minimum')
    for shift in (17, 34):
        require(max(abs(sum(word[(i + j) % 51] for j in range(shift))
                        - shift * 81 // 51) for i in range(51)) == 4,
                'eligible shift exceeds the old max-two hypothesis')
    padded_trace_tests()
    # A finite diagnostic for the complete two-shape proof on the owning card.
    shapes = []
    for r in range(20):
        for s in range(r, 20):
            mass = 1 + (1 << r) + (1 << s)
            if mass // (mass & -mass) == 9:
                shapes.append((0, r, s))
    require(shapes == [(0, 0, 4), (0, 2, 2)], 'finite mass-nine shape check')

    cone = census()
    require(cone['counts'] == {'primitive': 2997, 'positive_feasible': 198,
                              'positive_infeasible': 2799}, 'complete positive-cone census')
    source = tuple(witness['cone_word'])
    require(source == (1, 1, 1, 1, 3, 2, 2, 2, 2), 'named cone obstruction')
    columns, _ = cone_columns(source, 3)
    require(columns == [(F(1), F(18, 7), F(64, 7)),
                        (F(1), F(32, 9), F(112, 9)),
                        (F(1), F(7, 2), F(9))], 'displayed exact cone')
    require({tuple(row['target']) for row in witness['cone_duals']}
            == set(compositions(5, 3)), 'six separating targets cover the cell')
    for row in witness['cone_duals']:
        dual = tuple(map(F, row['dual']))
        require(len(dual) == 3, 'dual dimension')
        require(all(sum(x * y for x, y in zip(dual, col)) >= 0 for col in columns),
                'retained dual is nonnegative on every source column')
        require(sum(x * y for x, y in zip(dual, target_vector(row['target']))) < 0,
                'retained dual rejects its target')
    # Exercise the converse lift separately from infeasibility certificates.
    small = (1, 1, 1, 1, 3, 1, 1, 3, 3)
    columns, _ = cone_columns(small, 3)
    weights = nonnegative_solution(columns, target_vector((1, 2, 2)))
    require(weights is not None, 'known feasible cone input')
    mixture(small, 3, (1, 2, 2), weights)

    cover = direct_fixture()
    require(tuple(cover['word']) == tuple(witness['critical_word']),
            'retained 918-letter word equals its formula')
    require(cover['removed_positions'] == [1, 3, 5, 6], 'stated local perturbation')
    require(set(cover['eligible_shift_maxima'].values()) == {4}, 'both critical shifts')
    require(cover['scaled_prefix_error_span'] < 6 * 306, 'strict prefix error bound')
    require(cover['source_gcd_with_target_conductor'] == 1, 'fixture conductor split')
    require(cover['q'] > 1, 'support-cover witness remains rational')

    for row in witness['binary_fixed_cell_sources']:
        word, values = literal_cycle(3, row['forcing'], row['start'])
        require(word == tuple(row['word']) and values == row['values'],
                'retained fixed-cell source reconstructed literally')
        require(period(word) == len(word), 'fixed-cell source primitive')
        delta = (1 << sum(word)) - 3 ** len(word)
        divisor = gcd(delta, numerator(word))
        result = binary_targets(len(word), sum(word), divisor)
        require(result['zero_count'] == 0, 'all binary target residues are nonzero')
        require(phases(word)[0].denominator == row['forcing'], 'exact source denominator')
        if row['forcing'] == 83:
            require(result['count'] == 21 and divisor == 23, 'small binary obstruction')
        else:
            require(result['count'] == 19448 and divisor == 1015513,
                    'large-minimum binary obstruction domain')
            require(min(phases(word)) > 3 and result['least_residue'] == 73,
                    'size guard fails to restore fixed-cell coverage')

    word, values = literal_cycle(3, 59, 217)
    require(values == witness['binary_descent_source']
            and word == tuple(witness['binary_descent_word']), 'forcing-59 source')
    require(min(values) > 3 * 59 and max(values) == 559 and period(word) == 6,
            'primitive nonbinary source and exact rank bound')
    rank = binary_rank()
    require(rank['vertices'] == 279 and rank['max_rank'] == 8, 'full-domain rank')
    graph = bounded_cycles(59, 557)
    require([row['values'] for row in graph]
            == [[59], [1, 31, 19, 29, 73, 139, 119, 13, 49, 103, 23]],
            'separate traversal covers the complete target graph')
    require([row['values'] for row in graph if row['binary']] == [[59]],
            'only the trivial binary target exists')
    small_core = core_test((1, 2, 2))
    critical_core = core_test(mechanical(306, 485))
    require(F(small_core['core_min']) == F(1, 5), 'small core boundary')
    require(critical_core['odd_return_length'] == 127
            and critical_core['all_cores_above_5']
            and not critical_core['all_cores_integral'], 'large rational core countermodel')
    require(len(controls()) == 8, 'signed and multiplier controls')
    print('Trace cells: 3003 and 5005 words; cone: 198 feasible of 2997 primitive.')
    print('Critical source: 918 literal rows; binary target graph: all 279 vertices.')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
