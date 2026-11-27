"""Retained global-seam and simultaneous-edit finite obligations."""

from __future__ import annotations

from util import (
    block_layers,
    coupled_regions,
    cyclic_lattice,
    matched_runs,
    source_blocks,
)
from util.arithmetic import require
from util.global_seams import RESULTS, run_checks as global_checks


def run_checks(checker):
    RESULTS.clear()
    global_checks()
    checker.check('global-cap repair, native controls and unit boundary prefix', True)
    coupled_regions.run_checks()
    matched_runs.run_checks()
    cyclic_lattice.run_checks()
    source_blocks.run_checks()
    block_layers.run_checks()

    def rows(label):
        return [r for r in RESULTS if r['test'] == label]

    def only(label):
        found = rows(label)
        require(len(found) == 1, 'one retained result for ' + label)
        return found[0]

    strict = only('strict_target_free_failure')
    require(
        (strict['states'], strict['edges']) == (13605, 75891),
        'complete strict source119 graph size',
    )
    full = only('two_sided_target_free')
    require(
        (full['states'], full['edges']) == (59775, 391702),
        'complete global-cap source119 graph size',
    )
    require(
        full['witness']['q'] == 5
        and len(full['witness']['output']) == 93
        and min(full['witness']['output']) == 161
        and max(full['witness']['output']) == 1960,
        'complete global-cap witness has five source and three target turns',
    )
    controls = {(r['m'], r['s'], r['seed']): r for r in rows('two_sided_control')}
    for key, states, edges, target, emitted in (
        ((3, 5, 23), 285, 930, None, 0),
        ((3, -1, 5), 27, 46, None, 0),
        ((3, -1, 17), 1485, 3447, 5, 12),
        ((5, 1, 13), 1449, 5428, 17, 21),
        ((5, 1, 17), 749, 2676, None, 0),
    ):
        r = controls[key]
        require(
            (r['states'], r['edges']) == (states, edges), 'complete native graph size'
        )
        if target is not None:
            require(
                min(r['witness']['output']) == target
                and len(r['witness']['output']) == emitted,
                'native emitted cycle copies',
            )
        else:
            require(r['witness'] is None, 'least native control has no output')
    pair283 = next(r for r in rows('two_sided_pair') if r['s'] == 283)
    require(
        (pair283['states'], pair283['edges']) == (6497, 42563),
        'complete source283 supplied-pair graph size',
    )
    near = only('boundary_near_return')
    require(
        (near['p'], near['k'], near['odd_boundary_sum'], near['rank_boundary_sum'])
        == (59, 37, 31, 13),
        'exact unit prefix boundary sums',
    )
    require(
        any(r[0] == 2051 and r[1] == 56 for r in near['largest_odd_jumps']),
        'retained positive odd-count boundary jump',
    )
    require(
        any(r[0] == 1154 and r[1] == -48 for r in near['largest_odd_jumps']),
        'retained negative odd-count boundary jump',
    )
    r = {r['s']: r for r in rows('mixed_schedule_region')}
    require(
        r[5]['counts']
        == {
            'tested': 924,
            'real_region': 506,
            'local_integer_path': 0,
            'cyclic_integral': 0,
            'cyclic_full_height_and_seams': 0,
        },
        'offset5 complete coupled class',
    )
    require(
        r[55]['counts']
        == {
            'tested': 924,
            'real_region': 506,
            'local_integer_path': 7,
            'cyclic_integral': 4,
            'cyclic_full_height_and_seams': 3,
        },
        'offset55 complete coupled class',
    )
    require(
        only('integer_sign_bracket_failure')['s'] == 35,
        'closed-source discrete sign-bracket fixture',
    )
    short = {r['s']: r for r in rows('short_full_cap_schedule')}
    require(
        (short[119]['runs'], short[13]['runs'], short[35]['runs']) == (6, 2, 1),
        'complete minimum matched-run counts',
    )
    require(
        [
            (r['source_phase'], r['target_phase'], r['match'], r['insert'], r['delete'])
            for r in short[119]['schedule']
        ]
        == [
            (0, 1, 1, 0, 4),
            (5, 2, 4, 6, 16),
            (0, 12, 9, 20, 4),
            (13, 10, 3, 4, 20),
            (11, 17, 5, 20, 22),
            (13, 11, 3, 18, 34),
        ],
        'displayed six-run certificate',
    )
    checker.check('coupled regions and exact minimum matched-run schedules', True)
    require(
        only('cyclic_translation_checks')['cases'] == 3048,
        'complete cyclic translation calibration',
    )
    bracket = only('unit_sign_bracket_failure')
    require(
        (
            bracket['all_type_words'],
            bracket['integer_cycles'],
            bracket['real_height_admissible'],
        )
        == (56, 0, 56),
        'complete unit sign-bracket obstruction',
    )
    checker.check(
        'cyclic gap lattice, source endpoint residual and unit sign failure', True
    )
    require(
        only('source_only_two_layer_census')['distinct_words_through_two_layers']
        == 20046,
        'complete nonempty-block two-layer coverage',
    )
    require(
        only('source_derived_layers_repair')['layers'] == 3,
        'nonempty-block three-layer repair',
    )
    require(
        [s['word'] for s in only('source_derived_layers_repair')['states']]
        == [
            '000011110011111101101101',
            '000011111101100011111101',
            '000111001111100011111101',
            '000111110001111100011111',
        ],
        'displayed simultaneous three-layer words',
    )
    native17 = next(
        r
        for r in rows('complete_one_source_block_exchange')
        if r['m'] == 3 and r['s'] == -1 and r['seed'] == 17
    )
    require(
        native17['counts']
        == {
            'equal_length': 0,
            'unequal_length': 372,
            'integral': 12,
            'strict_descents': 0,
        },
        'native source17 exchange counts',
    )
    require(
        only('empty_block_one_layer_test')['neighbors'] == 480,
        'complete enlarged one-layer coverage',
    )
    relocation = only('empty_block_two_layer_repair')
    require(
        (relocation['output_min'], relocation['output_max']) == (227, 1202),
        'retained simultaneous relocation output',
    )
    require(
        relocation['intermediate'] == '000011110100111111011101'
        and relocation['word'] == '001111010011110100111101'
        and relocation['operations']
        == [{'cut': 0, 'arcs': (7, 7, 18, 20)}, {'cut': 2, 'arcs': (12, 12, 18, 24)}],
        'displayed relocation certificate',
    )
    checker.check(
        'cyclic moments, complete finite exclusions and simultaneous repairs', True
    )
    RESULTS.clear()
