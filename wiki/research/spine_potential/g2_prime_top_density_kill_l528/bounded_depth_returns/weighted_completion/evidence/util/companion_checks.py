"""Replay guarded descents and finite coverage failures, retaining ordinary sources."""

from __future__ import annotations

import json
from pathlib import Path

from util import (
    companion_atlas,
    companion_graphs,
    companion_obstructions,
    companion_rules,
    companion_transport,
)
from util.binary_carry_controls import literal
from util.common import need


def run(checker):
    fixture = json.loads(
        (
            Path(__file__).resolve().parents[1] / 'assets/binary_companion_sources.json'
        ).read_text()
    )
    panel, minima = fixture['cells'], fixture['minima']
    need(
        fixture['depth'] == 24
        and len(panel) == len({r['center'] for r in panel}) == 682,
        'distinct retained depth-24 cells',
    )
    need([row['n'] for row in minima] == list(range(1, 25)), 'all stated source depths')
    for row in panel:
        need(
            0 < row['center'] < 243 * fixture['mu'] and row['source'] % 115 == 107,
            'original class and stated short interval',
        )
        need(len(row['word']) == 48, 'full known source horizon')
        literal(row['source'], row['word'])
    for row in minima:
        path = companion_transport.states(row['source'], 2 * row['n'])
        need(
            path[row['n']] == row['mu'] and row['source'] % 115 == 107,
            'retained source-center relation',
        )
    checker.check(
        '682 original source histories and 24 retained center-source pairs', True
    )
    left = {r['center'] for r in panel if r['source'] % 243 in (0, 1)}
    right = [r for r in panel if r['terminal'] % 128 in (0, 1)]
    short_right = [r for r in right if r['center'] < 128 * fixture['mu']]
    checker.check(
        'the five left extensions are the same five short right extensions shifted once',
        len(left) == len(short_right) == 5
        and len(right) == 11
        and left
        == {243 * (r['center'] // 128) + r['center'] % 128 for r in short_right}
        and all(
            (243 * (r['terminal'] // 128) + r['terminal'] % 128) % 128 not in (0, 1)
            for r in short_right
        ),
    )

    obstructions = companion_obstructions.run(minima)
    checker.check(
        'finite edits, full-alphabet toggles, paid repetitions and exact primitive countertests',
        obstructions['edits'] == 19682
        and obstructions['repeated_pairs'] == 4777
        and obstructions['morphisms']
        == [(1, 2, 2), (2, 12, 0), (3, 56, 0), (4, 240, 0)]
        and obstructions['truncations'] == [2, 4, 8, 16, 32, 64],
    )

    graphs = companion_graphs.run()
    checker.check(
        'all reduced companion ratios through denominator 2047',
        graphs['tested_candidate_ratios'] == 25882
        and graphs['cycle_only'] == 509
        and [(r['a'], r['b']) for r in graphs['nonperiodic']] == [(128, 243)]
        and graphs['nonperiodic'][0]['recurrent'][0]['states'] == [-115, 0],
    )
    checker.check(
        'changed conductor class admits a nonpredecessor branching component',
        any(c['branching'] for c in graphs['controls'][-1]['recurrent']),
    )

    rules = companion_rules.run(panel)
    checker.check(
        'strong ternary contractions at exact requested thresholds',
        [
            (
                f['threshold_bits'],
                f['rule']['block_length'],
                f['rule']['denominator_bits'],
            )
            for f in rules['family']
        ]
        == [(8, 8, 57), (16, 16, 120), (32, 31, 239), (64, 69, 540), (128, 136, 1071)],
    )
    short = rules['short']['literal_pair']
    strong = rules['strong']['literal_pair']
    checker.check(
        'pinned positive pair and finite legal source failing the full guard',
        short['source'] == 599863351468038342359333417059356846663811072
        and short['companion'] == 360467710111654918440630766918681690896719232
        and short['bad_source'] == 1685176965786119875440967375731621773312
        and short['guard_remainder_bad'] == 67919,
    )
    checker.check(
        'complete prefix pullbacks remain nonzero and primitive on the same indices',
        all(
            pair['prefix_pullback']['prefix_content'] == 1
            and not pair['prefix_pullback']['zero_evaluation']
            and 2 ** pair['prefix_pullback']['guaranteed_precision']
            < pair['prefix_pullback']['primitive_height']
            for pair in (short, strong)
        )
        and [
            (pair['native_steps'], pair['prefix_pullback']['actual_precision'])
            for pair in (short, strong)
        ]
        == [(126, 128), (168, 168)]
        and 2**138 < short['prefix_pullback']['primitive_height'] < 2**139
        and 2**223 < strong['prefix_pullback']['primitive_height'] < 2**224,
    )
    checker.check(
        'quinary guarded identity with a positive literal pair',
        (rules['quinary']['a'], rules['quinary']['b'], rules['quinary']['h'])
        == (9382009, 10149241, 383616),
    )

    atlas = companion_atlas.run(panel)
    checker.check(
        'all two-block affine maps through block length six',
        [
            (
                r['distinct_maps'],
                r['counts']['ordinary_predecessor'],
                r['counts']['complement_center'],
                r['counts']['other_center'],
            )
            for r in atlas
        ]
        == [
            (0, 0, 0, 0),
            (2, 2, 0, 0),
            (11, 6, 1, 4),
            (55, 14, 3, 38),
            (411, 30, 31, 350),
            (2440, 62, 70, 2308),
        ],
    )
    checker.check(
        'complete block domains and source guards do not cover the retained panel',
        [
            (r['coverage']['odd_nonpredecessor_rules'], r['coverage']['max_domain'])
            for r in atlas[2:]
        ]
        == [(5, 2), (39, 3), (375, 4), (2316, 7)]
        and all(
            r['coverage']['grammar_rule_cell_hits']
            == r['coverage']['full_guard_rule_cell_hits']
            == r['coverage']['combined_rule_cell_hits']
            == 0
            for r in atlas
        ),
    )
    transport = companion_transport.run(rules, atlas, panel, minima)
    checker.check(
        'unrestricted initial companion transport retains all 908 ratios',
        transport['distinct_nonpredecessor_ratios'] == 908
        and [
            (
                transport['full_transport'][tag]['initial_full_guard'],
                transport['full_transport'][tag]['full_survivors'],
                transport['full_transport'][tag]['max_survival'],
            )
            for tag in ('cell', 'minimum', 'constructed')
        ]
        == [(8406, 0, 1), (322, 0, 1), (21, 2, 24)],
    )
    checker.check(
        'reachable carry graphs close and have no extra recurrent branches',
        [
            (r['block_length'], r['nodes'], r['return_component_nodes'])
            for r in transport['reachable_closures']
        ]
        == [
            (3, 5, 5),
            (8, 15, 15),
            (16, 31, 31),
            (31, 61, 61),
            (69, 137, 137),
            (136, 279, 271),
        ]
        and all(
            r['complete']
            and r['extra_return_edges'] == 0
            and r['live_outside_return_component'] == 0
            for r in transport['reachable_closures']
        ),
    )
