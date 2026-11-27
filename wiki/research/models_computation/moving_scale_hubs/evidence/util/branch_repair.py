"""Finite complete-graph and sparse-component checks for L5423--L5431.

All checks are rerun from integers or retained finished congruences. No search
log or cached output supplies a success condition. The infinite constructions
and upper-bound implications are proved in prose, not by these finite tests.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from util import (
    branch_controls,
    branch_distance,
    finite_forks,
    finite_records,
    mask_coupling,
    narrow_components,
    narrow_spines,
    short_floor,
    word_atoms,
)
from util.pairs import odd_path


def check(checker):
    """The named finite domains are identical in full and quick modes."""
    spine_rows = []
    for turns in (1, 2, 4, 8, 16, 32, 64, 128):
        row = narrow_spines.verify(turns)
        spine_rows.append(row)
        H = int(row['H'])
        paths, labels = {}, {}
        for b in map(int, row['support']):
            paths[b], _, labels[b] = odd_path(b, H, 3, 1)
        z = branch_distance.quantities(paths, labels, H)
        if not z['TU_log_constant_one']:
            raise ValueError('logarithmic tree-minimum probe fails on a stated spine')
        K = 32 * (H.bit_length() - 2) + 7
        finite = finite_forks.measure(paths, labels, H, K)
        complete = finite_forks.measure(paths, labels, H, H)
        checker.check(
            f'complete narrow spine with {turns} turns has no branch pairs',
            z['Z_branch'] == '0'
            and finite['W'] == '0'
            and finite == complete
            and row['G'] >= turns // 4,
        )
    checker.check(
        'large finite TU witness has full support and a bounded height ratio',
        (
            spine_rows[-1]['H_bits'],
            spine_rows[-1]['steps'],
            spine_rows[-1]['odd_vertices'],
            spine_rows[-1]['G'],
        )
        == (1061, 658, 877, 181)
        and Fraction(spine_rows[-1]['mu_over_A']) > Fraction(1, 8),
    )

    seeds = json.loads(
        (
            Path(__file__).resolve().parents[1] / 'assets/narrow_components.json'
        ).read_text()
    )
    for i, seed in enumerate(seeds):
        params = {k: v for k, v in seed.items() if k != 'den'}
        row = narrow_components.replay(params, seed['den'])
        H = int(row['H'])
        paths, labels = finite_forks.component_paths(int(row['root']), H)
        K = 32 * (H.bit_length() - 2) + 7
        finite = finite_forks.measure(paths, labels, H, K)
        complete = finite_forks.measure(paths, labels, H, H)
        checker.check(
            f'finished narrow branching component {i + 1} fully replays',
            finite == complete and finite['ordered_pairs'] > 0,
        )
        if i == 0:
            checker.check(
                'narrow components need not have one occupied spine',
                row['den'] == 16
                and row['H_bits'] == 230
                and row['odd_vertices'] == 198
                and row['actual']['G'] == 25
                and row['actual']['branch_vertices'] == 22
                and row['actual']['ordered_branch_pairs'] == 506
                and Fraction(finite['W']) * H == 7744,
            )

    expected = {
        128: ('5/8', '1/16', '9/16', '1/8', '1/8', '17/8'),
        2048: (
            '88617/256',
            '86615/1024',
            '267853/1024',
            '1439/64',
            '317/64',
            '301815/256',
        ),
        131072: (
            '677867/65536',
            '235025/65536',
            '221421/32768',
            '3557/4096',
            '6139/16384',
            '168835932115/16384',
        ),
    }
    cell_witnesses = {
        (128, 0): (5, 0, 1, 16, 4, 4, 4),
        (128, 1): (5, 2, 3, 5, 2, 4, 4),
        (1024, 2): (5, 1, 9, 2, 1, 2, 2),
        (1024, 3): (7, 2, 27, 3, 2, 32, 32),
    }
    for q, c, selected in ((3, 1, True), (3, -1, True), (5, 1, False), (5, 1, True)):
        for k in range(6, 18):
            A = 1 << k
            z = branch_distance.run(A, q, c, selected)
            if not z['TU_log_constant_one']:
                raise ValueError('logarithmic tree-minimum probe fails on a stated graph')
            f = finite_forks.run(A, q, c, selected)
            if f['finite'] != f['full']:
                raise ValueError(
                    ('the stated finite cutoff comparison failed', A, q, c)
                )
            if (q, c, selected) == (3, 1, True):
                if A in expected:
                    actual = tuple(z[key] for key in ('Z', 'Z_ancestry', 'Z_branch'))
                    actual += tuple(
                        f[key]['W'] for key in ('finite', 'modulus', 'killed_one')
                    )
                    checker.check(
                        f'exact branch and fork values at A={A}', actual == expected[A]
                    )
                if not f['finite']['bound_163_128'] or not z['branch_bound_163_128']:
                    raise ValueError(('finite subcritical power probe failed', A))
            if q == 5 and selected and f['sources']:
                raise ValueError('the selected 5x+1 source must be empty')
            if not (q == 5 and selected):
                for row in mask_coupling.table(A, q, c, selected):
                    if row['actual'] != f['finite']['W']:
                        raise ValueError(
                            'complete-mask recurrence differs from direct fork pairs'
                        )
                    key = (A, row['depth'])
                    if (q, c) == (3, 1) and key in cell_witnesses:
                        w = row['first_witness']
                        actual = tuple(
                            w[k]
                            for k in (
                                'shell',
                                'residue',
                                'modulus',
                                'count',
                                'exiting',
                                'total_mass',
                                'exiting_mass',
                            )
                        )
                        checker.check(
                            f'negative-covariance refutation {key}',
                            actual == cell_witnesses[key],
                        )
        checker.check(
            f'complete branch and finite-arm identities for {q}x{c:+}, selected={selected}',
            True,
        )

    largest_nodes = largest_depth = cases = 0
    for residue in sorted(short_floor.CV):
        root = residue if residue % 2 else residue + 81
        if root == 1:
            root = 163
        short_floor.resolve_small_root(root)
        for y in (54, 55, 58, 62):
            _, row = short_floor.construct(root, y)
            largest_nodes = max(largest_nodes, row['nodes'])
            largest_depth = max(largest_depth, row['max_depth'])
            cases += 1
    checker.check(
        'constructive odd fertile floor in all 54 classes and four boxes',
        (cases, largest_nodes, largest_depth) == (216, 4447, 21),
    )
    killed = short_floor.cone_test(1, 58)
    exiting = short_floor.cone_test(3 * (1 << 511) - 1, 58, 512)
    checker.check(
        'three coded cones retain short arms and the exact future mask',
        (killed['A_bits'], killed['ordered_cross_pairs'], killed['max_used_depth'])
        == (114, 49280, 14)
        and (
            exiting['A_bits'],
            exiting['ordered_cross_pairs'],
            exiting['max_used_depth'],
        )
        == (627, 55484, 20),
    )

    for q, c in ((3, 1), (3, -1), (5, 1)):
        for turns in (8, 32, 128):
            branch_controls.control_spine(q, c, turns)
        lineage = [branch_controls.graphs(q, c, k) for k in (6, 7, 8, 9)]
        expected_labels = [1, 4, 7, 14] if q == 5 else [0, 0, 0, 0]
        checker.check(
            f'complete sparse components and cross-height labels for {q}x{c:+}',
            [r['old_label_survivors_at_A_squared'] for r in lineage] == expected_labels,
        )
    checker.check(
        'finite shortcut records through 65536 all resolve',
        finite_records.finite_records()['unresolved'] == 0,
    )
    atoms = word_atoms.word_atoms()
    balanced = next(r for r in atoms if (r['e'], r['o']) == (12, 12))
    checker.check(
        'shared-root residue counts agree with direct small-word enumeration',
        (balanced['total'], balanced['max_atom'], balanced['occupied'])
        == (2704156, 83, 296924),
    )
    print(
        'Branching scope: 48 complete graph cases, 17 complete sparse components, '
        '216 constructive floor boxes, 144 phase decompositions; all finite.',
        flush=True,
    )
