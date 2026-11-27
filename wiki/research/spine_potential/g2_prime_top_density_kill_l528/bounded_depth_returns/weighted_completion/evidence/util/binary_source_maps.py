"""Exact finite evidence for affine rigidity and source-first temporal maps.

This is a finite check of retained examples and explicitly bounded exclusions.
The infinite rigidity and conditional descent arguments are on L4572--L4574.
No fixture is treated as one infinite ordinary source or as a proof of L528.
"""

from __future__ import annotations

from fractions import Fraction

from util import (
    affine_rigidity,
    companion_domain_controls,
    native_binary_recodings,
    native_remainder_blocks,
    temporal_filter_controls,
    temporal_filter_graph,
    temporal_filter_image,
    temporal_filter_outputs,
    temporal_filter_sources,
)


def run(checker):
    affine = affine_rigidity.run()
    checker.check(
        'finite affine permutations, moments and all-subset companion interiors',
        affine['small_ratio_scan']['ratios'] == 1273
        and len(affine['finite_affine']) == 20,
    )
    shift = next(
        r
        for r in affine['companion_interiors']
        if (r['P'], r['Q'], r['a'], r['b']) == (243, 128, 243, 128)
    )
    checker.check(
        'the forward shift needs the nonsingleton full subset',
        shift['interior_states'] == [0, 115]
        and shift['full_states'] == []
        and [0, 115] in shift['full_subsets'],
    )
    unaccepted = affine_rigidity.carry_graph(3, 2, 1, 1)
    checker.check(
        'same-orbit converse requires an accepted pair, not just the initial equation',
        unaccepted[-1][0] == frozenset({-1})
        and unaccepted[-1][1] == frozenset(),
    )

    bridge = companion_domain_controls.run()
    checker.check(
        'full guards coexist with prescribed late legal-output failure',
        [len(r['input']) for r in bridge['guarded_bad_lifts']]
        == [2, 5, 8, 14, 26, 50, 98]
        and all(r['output_bad_residue'] == 2 for r in bridge['guarded_bad_lifts']),
    )
    checker.check(
        'signed expansions and distinct repetition countermodels',
        len(bridge['signed_difference_tests']) == 18
        and bridge['coded_repeat_rank']['cases'] == 10962
        and bridge['coded_repeat_rank']['inconsistent_cases'] == 7363
        and bridge['disjunctive_repetition'][-1]['prefix_length'] == 7168,
    )

    filtered = temporal_filter_sources.run()
    components = temporal_filter_graph.recurrent_data(filtered['filter'])
    component = filtered['component']
    checker.check(
        'degree-eight contraction and its complete recurrent graph',
        Fraction(filtered['alpha']) == Fraction(804341908383071, 72057594037927936)
        and component['states']
        == [42, 74, 82, 84, 85, 86, 90, 106, 149, 165, 169, 170, 171, 173, 181, 213]
        and len(component['edges']) == 18
        and sorted(len(r['states']) for r in components if not r['branching'])
        == [1, 1, 4, 7, 7],
    )
    checker.check(
        'fixed-source native replay with complete content and nonzero pullbacks',
        [
            [len(r['input']), len(r['output']), r['source_bits'], r['companion_bits']]
            for r in filtered['fixed_source_tests']
        ]
        == [[38, 30, 272, 265], [99, 91, 699, 692], [253, 245, 1776, 1769]]
        and all(r['full_z_content'] == 1 for r in filtered['fixed_source_tests'])
        and filtered['fixed_source_tests'][0]['raw_z_pair']
        == [804341908383071, -95150229624052772]
        and filtered['same_filter_iteration_failure']
        == {'word': '000001110', 'filtered_digit': 3},
    )

    outputs = temporal_filter_outputs.run()
    checker.check(
        'all integer sum-one output filters through degree nineteen are projections',
        [r['length'] for r in outputs] == list(range(2, 21))
        and all(
            not r['nonprojection_filters']
            and len(r['feasible_integer_filters']) == r['length']
            for r in outputs
        ),
    )
    coverage = temporal_filter_controls.run()
    last = {r['input_length']: r for r in coverage['minima']}
    checker.check(
        'retained source minima fail the new filter at the stated digit',
        all(
            last[n]['first_bad_digit'] == 2
            and last[n]['bad_value'] == 3
            and last[n]['output_positive_smaller']
            for n in (46, 48)
        ),
    )
    zero = coverage['image_and_zero']['eventual_zero']
    tuning = coverage['image_and_zero']['annihilator_tuning_failure']
    checker.check(
        'all branch-state content, the full zero line and failed source tuning',
        len(coverage['native_content']) == 16
        and all(r['content'] == 1 for r in coverage['native_content'])
        and zero['output_macros'] == 38
        and zero['evaluation'] == 0
        and zero['primitive'] == [1, -zero['source_z']]
        and tuning['target'] == 107
        and tuning['first_output_residue'] == 107,
    )
    checker.check(
        'the original-class arc allows nonbinary digits; multiplier controls fail contraction',
        coverage['arc']['real_errors'] == ['358/371', '13/371']
        and all(
            r['initial_residue'] == 2
            for r in coverage['arc']['finite_original_arc_lifts']
        )
        and Fraction(coverage['controls']['3125/128']) < 0
        and Fraction(coverage['controls']['3/2']) > 1
        and coverage['controls']['q2_source_two']['bad_digit'] == 3,
    )

    images = temporal_filter_image.run()
    checker.check(
        'actual-source integral images equal the ordinary prefix lattice',
        [r['output_length'] for r in images] == [1, 4, 8, 12, 16, 20, 22, 23]
        and all(
            r['full_ordinary_prefix_image'] and r['zero_prefix_target_member']
            for r in images
        )
        and [r['target_residue_after_zero_prefix'] for r in images]
        == [79, 112, 42, 102, 67, 97, 38, 56]
        and all(
            sum(abs(c) for c in r['primitive_z_pair'])
            > 2 ** r['guaranteed_primitive_precision']
            for r in images
        ),
    )

    native = native_binary_recodings.run()
    remainder = native_remainder_blocks.run()
    checker.check(
        'native affine recodings preserve the canonical source',
        len(native['affine_native_codes']) == 3
        and all(
            [(h['delta'], h['m']) for h in r['hits']] == [(17, 13), (26, 22), (32, 28)]
            for r in native['affine_native_codes']
        ),
    )
    checker.check(
        'four-digit and grouped remainder recodings fail in the complete stated boxes',
        remainder['native_four_digit_progressions'] == []
        and [
            r['contracting_integral_embeddings_tested']
            for r in remainder['grouped_tests']
        ]
        == [2244, 7350, 26121]
        and all(r['hits'] == [] for r in remainder['grouped_tests']),
    )
