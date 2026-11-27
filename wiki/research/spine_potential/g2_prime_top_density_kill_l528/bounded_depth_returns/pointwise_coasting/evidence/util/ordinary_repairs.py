"""Author checks of fixed-source repairs and their precise finite controls."""

from fractions import Fraction as F

from .arithmetic import require
from . import boundary_models, paired_models, descent_resets, future_floor


def run():
    boundary = {
        'surgery': boundary_models.surgery(),
        'samples': boundary_models.boundary(256, 24, 41),
        'reset_lifts': boundary_models.reset_lifts(32),
    }
    require(boundary['surgery']['checks'] == 597, 'post-bit pullback coverage')
    require(all(r['minimum_loss'] == 11 for r in boundary['reset_lifts']),
            'old reset lifts lose their original order at 11')
    require([r['post_bit_prescribed_total'] for r in boundary['samples'][:3]]
            == [27, 24, 16], 'actual prescribed overlap past the source boundary')
    require([r['odd_totals'] for r in boundary['samples'][:3]]
            == [[3079, 3024, 3035], [3893, 3081, 3039], [4631, 3124, 3082]],
            'exact boundary-model table counts out of 6144')

    paired = {
        'cylinders': [paired_models.cylinders(12, q, c)
                      for q, c in ((3, 1), (3, -1), (5, 1))],
        'reset_cylinders': paired_models.cylinder_controls(),
        'late_change': paired_models.reset_scan(1024),
        'early_change': paired_models.reset_scan(1024, 507, 512),
    }
    require([r['merger_prefixes'] for r in paired['cylinders']] == [55, 88, 2],
            'complete depth-12 identity-prefix census')
    require([r['unmerged_leaves'] for r in paired['cylinders']] == [1939, 3241, 4094],
            'unmerged leaves in the same depth-12 census')
    require([F(r['merger_mass']['1/2']['exact']) for r in paired['cylinders']]
            == [F(2157, 4096), F(855, 4096), F(1, 2048)],
            'uniform exact identity-cylinder masses')
    require([F(r['merger_mass']['3/4']['exact']) for r in paired['cylinders']]
            == [F(4048675, 16777216), F(937083, 16777216), F(81, 8388608)],
            'biased exact identity-cylinder masses')
    for row in paired['cylinders']:
        for p in (F(631, 1000), F(3, 4)):
            require(F(row['merger_mass'][str(p)]['exact']) <= (1-p)/p,
                    'finite identity mass respects the stopping bound')
    require(paired['late_change']['post_bit_minimum_survivors'] == 0,
            'eleven-letter cylinder cannot retain the minimum')
    early = paired['early_change']
    require(early['post_bit_minimum_survivors'] == 30
            and early['with_direct_merger'] == early['with_cylinder'] == 0,
            'complete output-future search in the earlier-history sample')
    require([r['source_residue'] for r in paired['reset_cylinders']] == [507, 1541, 1897]
            and [r['endpoint'] for r in paired['reset_cylinders']] == [181, 548, 14476],
            'literal eleven-letter cousin cylinders')

    require(8**1000 > 109440**10 * 300**133, 'L9339 exponential cutoff')
    require(101**14 < 2 * 100**14, 'L9339 cutoff propagation')
    require(2**79 < 3**50 and 3**5 < 2**8, 'elementary logarithmic window')
    reset = descent_resets.scan_case(3, 1, [1, 1], [1, 1, 0], [1, 0], (26, 99, 61))
    require(reset['parameter_triples'] == 167400 and reset['integer_roots'] == 3,
            'complete reset box and all integer roots')
    roots = [(h['r'], h['p'], h['q'], h['z']) for h in reset['legal_resets']]
    require(roots == [(2, 0, 3, 29)], 'sole positive legal reset')
    witness = reset['legal_resets'][0]
    require(witness['clock'] == 10 and witness['word'] == '1100101010'
            and witness['D_output_start'] == 6 and witness['D_output_end'] == 5
            and witness['original_lifts'] == [],
            'literal full-clock reset, complete depth, and restricted entrances')
    direct = descent_resets.direct_box()
    controls = [
        descent_resets.scan_case(3, -1, [1, 1], [1, 1, 0], [1, 0], (64,)*3),
        descent_resets.scan_case(5, 1, [1, 0], [1, 0], [0, 0, 1], (64,)*3),
    ]
    require([[h['x'] for h in row['legal_resets']] for row in controls]
            == [[28], [276, 20]], 'bounded signed and quinary reset controls')
    require(all(not (h['input_tail_unit'] and h['output_tail_unit'])
                for h in controls[1]['legal_resets']), 'quinary controls are not two unit tails')
    prehistory = descent_resets.prehistory()
    last = prehistory['levels'][-1]
    require(last['depth'] == 32 and last['input_total'] == 59885
            and last['output_total'] == 31322 and prehistory['hits'] == [],
            'complete fixed-reset prehistory test at all clocks at most 32')

    floor = future_floor.run()
    require({'t': 45, 'x': 4616, 'D': 0, 'future_floor': 1}
            in floor['fixed_source_27_post_bit_controls'], 'fixed ordinary shallow control')
    require(len(floor['fixed_source_27_post_bit_controls']) == 9
            and len(floor['clock_only_models']) == 4
            and len(floor['shallow_cycle_controls']) == 12,
            'future-floor control domains')
    require([r['checked_post_odd_states'] for r in floor['post_odd_unit_controls']]
            == [23704] * 3, 'post-odd unit controls on all three maps')
    return {'boundary': boundary, 'paired': paired, 'reset': reset,
            'direct_box': direct, 'reset_controls': controls,
            'prehistory': prehistory, 'future_floor': floor}
