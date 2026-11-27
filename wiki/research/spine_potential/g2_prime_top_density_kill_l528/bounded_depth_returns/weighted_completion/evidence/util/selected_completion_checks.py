"""Recompute shadow, source, selected-image and companion fixtures exactly."""

from __future__ import annotations

from util import (
    affine_carries,
    event_clusters,
    finite_shadows,
    gap_source_basis,
    normalized_companion,
    selected_images,
    source_fibers,
)


def run(checker):
    shadows = finite_shadows.run()
    checker.check(
        'twelve finite rational-center lifts and horizon controls',
        len(shadows['rational_lifts']) == 12,
    )
    events = [
        event_clusters.run(seed) for seed in (27, 1980976057694848447, 8**150 - 5)
    ]
    pairs = sum(case['pairs_checked'] for row in events for case in row['cases'])
    equal = sum(
        case['equal_primitive_pairs'] for row in events for case in row['cases']
    )
    checker.check(
        'complete event-pair and cluster calculations', pairs == 4399 and equal == 2444
    )
    checker.check(
        'three-boundary elimination retains zero full pair',
        any(case['zero_pair_triple'] for row in events for case in row['cases']),
    )
    images = selected_images.run()
    checker.check(
        'exact selected images and nontrivial dyadic controls',
        images['abstract_count'] == 324 and len(images['banks']) == 5,
    )
    checker.check(
        'retained rank-two odd-saturation witnesses',
        sum(row.get('odd_saturation_cases', 0) for row in images['banks']) == 2624,
    )
    gaps = gap_source_basis.run()
    checker.check(
        'bounded-gap saturated bases',
        gaps['finite']['exhaustive_gap_two_words'] == 775
        and gaps['finite']['wider_random_banks'] == 72,
    )
    checker.check(
        'original pd index repair and forced initial order',
        gaps['pd']['new_index'] == 1
        and gaps['pd']['center_control']['least_possible_period_v2'] == 201,
    )
    fibers = source_fibers.run()
    checker.check(
        'same-seed fixed and varying source representatives',
        [row['m'] for row in fibers] == [4, 8, 12, 16]
        and sum(row['fixed_odd_targets_checked'] for row in fibers) == 408,
    )
    companion = normalized_companion.run()
    checker.check(
        'actual normalized repeat need not repeat original words',
        companion['original_parities'] == [[1, 1, 0], [0, 0, 1]]
        and companion['zero_pair_primitive'] == [1, -28],
    )
    affine = affine_carries.run(fibers)
    checker.check(
        'original source-varying two-unit system',
        sum(len(row['cases']) for row in affine) == 8
        and max(row['carry_matrix_maximum'] for row in affine) <= 447,
    )
