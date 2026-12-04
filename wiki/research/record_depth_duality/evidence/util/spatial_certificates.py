"""Declared finite certificates for anchored cuts and coherent relative paths.

All inputs are generated from exact integer/rational definitions. The bounds
below are the coverage of these checks, not asymptotic survival estimates.
"""
from __future__ import annotations

from . import (
    anchored_cuts,
    characteristic_blocks,
    coherent_pairs,
    finite_shadow,
    relative_phases,
    relative_poles,
    relative_tuples,
    spatial_masks,
)
from .native import require


def cuts():
    result = anchored_cuts.run(4_000_000_000, 200)
    history = result['history']
    minima = {row['k']: row['least_even'] for row in history}
    expected = {
        1: 4,
        2: 4,
        5: 32,
        12: 532,
        19: 2492,
        20: 14518,
        24: 17010,
        25: 102700,
        31: 458406,
        32: 9452106,
        36: 9452106,
        37: 50154108,
        38: 50154108,
    }
    expected.update({k: 68132050 for k in range(39, 61)})
    expected[61] = None
    require(all(minima[k] == v for k, v in expected.items()), 'least even survivors')
    require(result['peak_cylinders'] == 531441, 'bounded census coverage')
    cuts = result['universal_cut_check']
    require(
        cuts['finite_ceiling'] == 4633 and cuts['maximizing_j'] == 199,
        'finite exceptional-window cover',
    )
    direct = [r for r in cuts['checks'] if r['method'] == 'direct']
    require(
        [(r['j'], r['native_inputs']) for r in direct] == [(4, 2)],
        'only two exceptional-window candidates',
    )
    states = result['plateau_witness']['states']
    require(
        [states[j] for j in (41, 53, 60)] == [68917534, 135979857, 127337333],
        'zero-lift plateau images',
    )
    # The indicated convergent intervals use the finite native-prefix minima.
    for q, following in [(41, 53), (53, 306), (306, 665), (665, 15601), (15601, 31867)]:
        bound = 2 * following**2
        least = minima.get(q - 1)
        if q - 1 >= 61:
            require(bound <= 4_000_000_000, 'interval within empty bounded domain')
        else:
            require(
                least is not None and least >= bound,
                'native-prefix exclusion on convergent interval',
                q,
            )
    w = anchored_cuts.word(200)
    require(
        all(
            len(anchored_cuts.trace(m, w, anchor=True)[1]) <= 20
            for m in range(4, 3362, 2)
        ),
        'finite anchored base interval',
    )


def relative():
    result = relative_tuples.run()
    require(result['literal_triple_checks'] == 3960, 'literal edge coverage')
    expected = {(3, 6): 8, (3, 12): 8, (3, 24): 17, (3, 48): 17, (4, 12): 5, (4, 24): 5}
    for row in result['survivals']:
        key = row['points'], row['diameter']
        if key == (2, 3):
            require(row['survives'] == 2000, 'bounded pair control')
        else:
            require(row['dies_at'] == expected[key], 'anchored finite lifetime', key)
    for row in result['games']:
        size = 1 if row['points'] == 2 else 0
        require(all(n == size for n in row['sizes'].values()), 'selector game scope')
    for diameter in (96, 192, 384):
        row = relative_tuples.survive(3, diameter, anchored_cuts.word(2000))
        require(row['dies_at'] == 54, 'anchored triple extension', diameter)
    pair = relative_phases.run_case(2, 3, 250)
    require(pair['last']['live_phase_cells'] == 251, 'complete pair phase control')
    for diameter, lifetime in [(6, 9), (12, 9), (24, 20), (48, 23), (96, 65)]:
        row = relative_phases.run_case(3, diameter, 250)
        require(
            row['all_phases_die_at'] == lifetime + 1,
            'complete all-phase triple lifetime',
            diameter,
        )
        require(
            row['last_live_cells']['length'] == lifetime,
            'nonempty preceding phase cell',
            diameter,
        )
    masks = spatial_masks.run(17)
    for row in masks:
        j = row['j']
        expected_span = 2 if j < 3 else 3 if j < 8 else 13 if j < 17 else 30
        require(
            row['small_clusters'][3]['span'] == expected_span,
            'complete native three-input cluster',
            j,
        )
        w = anchored_cuts.word(j)
        require(row['classes'] == 3 ** w.count(2), 'full native mask size', j)


def blocks():
    result = characteristic_blocks.run()
    require(
        result['partial_quotients'] == [1, 1, 2, 2, 3, 1, 5, 2, 23, 2],
        'certified partial quotients',
    )
    require(
        result['verified_shifted_prefix_lengths']
        == [1, 2, 5, 12, 41, 53, 306, 665, 15601, 31867],
        'exact characteristic phase identities',
    )
    relations = {r['diameter']: r['blocks'] for r in result['relative_relations']}
    require(
        [(r['nonempty_start_rows'], r['edges']) for r in relations[96]]
        == [(2556, 5412), (588, 588), (117, 259), (10, 10), (4, 12), (0, 0)],
        'complete characteristic relations at diameter 96',
    )
    require(relations[48][4]['edges'] == 0, 'diameter 48 dies in length 41 block')
    require(
        relations[96][2]['fixed_relative_tuples'] == [(2, 18), (16, 18)],
        'length five relative returns',
    )
    require(
        relations[96][3]['fixed_relative_tuples'] == [(4, 40), (36, 40)],
        'length twelve relative returns',
    )
    require(
        all(
            not r['nontrivial_cyclic_components']
            for rows in relations.values()
            for r in rows
        ),
        'finite block cyclic-component coverage',
    )


def witnesses():
    spatial = finite_shadow.spatial()
    require(
        spatial['false_relaxed_cycle']['states'] == [12, 14, 16, 18, 21],
        'zero-sum circulation counterexample',
    )
    result = coherent_pairs.run()
    require(
        [r['m'] for r in result['native_pairs']] == [59474, 43058324],
        'finite common-cut pair lifts',
    )
    require(
        [r['max_diameter'] for r in result['rational_relative_cycles']] == [24, 60],
        'critical-square relative-cycle witnesses',
    )
    poles = relative_poles.run()
    require(
        [
            (r['length'], r['largest_integer_translate_cluster'])
            for r in poles['critical_square_words']
        ]
        == [(2, 3), (3, 2), (5, 3), (7, 2), (12, 3), (17, 2)],
        'selected primitive critical-square pole clusters',
    )
    require(poles['controls'][0]['example'] == ['-1', '0', '1'], 'B fixed controls')
    require(poles['controls'][1]['example'] == ['-2', '0', '2'], 'BA fixed controls')


def shadows():
    result = finite_shadow.fast()
    require(
        (result['length'], result['pure_records']) == (2160, 1029),
        'symbolic record-rate coverage',
    )
    require(
        [(r['record_time'], r['good_times']) for r in result['finite_shadow_checks']]
        == [(50, 19), (1047, 510), (1561, 1024)],
        'finite good-time checks',
    )
