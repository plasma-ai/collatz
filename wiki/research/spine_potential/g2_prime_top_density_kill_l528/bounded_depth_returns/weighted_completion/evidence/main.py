"""Check finite witnesses for weighted completion and arbitrary-profile alignment.

From the repository root, run:
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py

Uses exact Python integers/Fraction, python-flint HNF/LLL/determinants,
and SymPy for finite output-word inversion. --source-maps-only selects
the L4572--L4574 examples and the source-map research controls.
Floating norms only choose displayed vectors; divisibility, kernels, transport,
valuation, weighted inequalities and content are checked exactly. Finite fixtures
do not prove a uniform height bound or an infinite positive-integer realization.
The default and --quick both run all checks, normally within a few minutes.
"""

from __future__ import annotations

import sys

from util import (
    alignment,
    arithmetic_completion_checks,
    binary_source_maps,
    calibration,
    companion_checks,
    completion_checks,
    critical_completion_checks,
    cyclic,
    elimination,
    lag,
    normalization,
    paired,
    pd_phase,
    refined_checks,
    return_checks,
    selected_completion_checks,
    source_checks,
)
from util.common import need, rank_mod

from tools import Checker, evidence_parser


def aligned_fixtures():
    rows = []
    for multiplier, sign, seed in (
        (3, 1, 27),
        (3, 1, 6171),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 7),
    ):
        for m in (8, 16, 32):
            n = 3 * m // 2
            bits = alignment.literal(seed, n + m + 1, multiplier, sign)[2]
            row = alignment.synchronized(
                bits, list(range(n + 1)), m, multiplier=multiplier, sign=sign, seed=seed
            )
            if row['next_rank_mod2'] == m + 1:
                need(
                    row['first_odd'] is not None,
                    'normal rank supplies an odd-next vector',
                )
            if sign == -1 and m == 32:
                need(
                    row['first_odd'] is None,
                    'signed periodic control has no late selector',
                )
            rows.append(row)
    stair = alignment.staircase()
    need(stair['totals'] == [0, 3, 19, 168, 9269], 'retained staircase geometry')
    sparse = alignment.synchronized(
        stair['bits'], stair['anchors'], 2, stride=3, seed=stair['seed']
    )
    need(sparse['max_lag'] > 0, 'sparse alignment tests unequal profiles')
    for target in (16, 32, 64):
        m = next(
            h
            for h in range(target, target + 32)
            if rank_mod(
                [[stair['bits'][i + j] for j in range(h + 1)] for i in range(h + 1)], 2
            )
            == h + 1
        )
        row = alignment.synchronized(
            stair['bits'], list(range((3 * m + 1) // 2 + 1)), m, seed=stair['seed']
        )
        need(
            row['first_odd'] is not None,
            'same staircase seed at every tested normal order',
        )
        rows.append(row)
    for multiplier, sign, seed, bits in (
        (3, 1, 6171, alignment.literal(6171, 100)[2]),
        (3, 1, stair['seed'], stair['bits']),
        (3, -1, 17, alignment.literal(17, 100, 3, -1)[2]),
        (5, 1, 7, alignment.literal(7, 100, 5, 1)[2]),
    ):
        for m in (16, 32):
            rows.append(
                alignment.synchronized(
                    bits,
                    list(range(3 * m // 2 + 1)),
                    m,
                    multiplier=multiplier,
                    sign=sign,
                    seed=seed,
                    clock='reference',
                )
            )
    alignment.endpoint_control(stair['bits'])
    for row in rows:
        if row['image_rank'] == 2:
            need(
                row['image_index_extra_even'] == 0,
                'finite rank-two image has ordinary prefix lattice after odd saturation',
            )
    return len(rows)


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument(
        '--source-maps-only', action='store_true',
        help='Run the exact affine-rigidity and temporal-source-map checks only.',
    )
    args = parser.parse_args()
    checker = Checker()
    if args.source_maps_only:
        binary_source_maps.run(checker)
        return checker.finish()
    modular = paired.modular()
    checker.check(
        '680 binary modular-selection inputs',
        modular == {'cases': 680, 'admitted': {5: 18, 23: 0}},
    )
    checker.check('first-defect determinant identities', paired.hankel() == 85)
    checker.check('weighted source-division fixtures', len(paired.deflation()) == 4)
    checker.check('cyclic target orders and moved defects', len(cyclic.run()) == 6)
    checker.check(
        'unit-defect lifts and odd-pivot obstruction',
        len(elimination.triangular()) == 4
        and len(elimination.odd_pivot_control()) == 3,
    )
    selected = elimination.selectors()
    checker.check('binary and full-digit selection fixtures', len(selected) == 20)
    zero = elimination.retained_zero_control()
    checker.check(
        'both selectors reject the legal zero line',
        not zero['record']['value_nonzero'] and not zero['extension_is_binary'],
    )
    checker.check(
        'arbitrary-profile alignment, reference clock and map controls',
        aligned_fixtures() == 26,
    )
    lag_result = lag.run()
    checker.check(
        'retained normal-order lag witnesses',
        [row['m'] for row in lag_result['cases']] == [67, 1256, 20302]
        and all(row['all_length_m_windows_distinct'] for row in lag_result['cases']),
    )
    checker.check(
        'finite seed floors and scalar-firing counterexample', calibration.run() == 5
    )
    checker.check(
        'residue normalization, prime ticks and complete first-failure content',
        normalization.run()
        == {
            'adaptive': 14,
            'fixed': 15,
            'firing': 8,
            'mixed': 4,
            'automata': 776,
            'interlevel': 16,
            'hidden': 10,
        },
    )
    checker.check(
        'exact inverse, arbitrary-return images, all-shift content and quotient costs',
        return_checks.run()
        == dict(
            inverse=7,
            statistics=5,
            pairs=7,
            coupled=16,
            images=22,
            sparse=9,
            repeats=20,
            costs=30,
            exact=16,
        ),
    )
    checker.check(
        'pd extraction, phase completion, formal obstruction and full fork content',
        pd_phase.run()
        == dict(
            lattices=35,
            masks=43665,
            uniform_phase_cells=1216,
            last_target_cases=72,
            variations=20,
            descents=2631,
            packing=9,
            control=5,
            formal_rank=512,
            contact_precision=66,
            asymmetric_forks=21,
            pd_forks=25,
            padding=9,
        ),
    )
    checker.check(
        'actual source budgets, primitive amplification and denominator costs',
        source_checks.run()
        == dict(
            phase_averages=20,
            amplifiers=24,
            fixed_value=15,
            secants=5438,
            contact_forks=796,
            pinned_secants=3,
            event_rows=3978,
            kernel_images=10,
            inverses=7,
        ),
    )
    refined = refined_checks.run()
    checker.check(
        'refined pd interpolation, level-relative costs and full unit-image optima',
        refined
        == dict(
            symbol=196,
            singleton=24,
            transport=46,
            microperiod=1513,
            finite_pd=18,
            level_samples=5,
            spacing=256,
            finite_prefixes=6,
            variable_banks=18,
            retained_lifts=35,
        ),
    )
    completion_checks.run(checker)
    selected_completion_checks.run(checker)
    critical_completion_checks.run(checker)
    arithmetic_completion_checks.run(checker)
    companion_checks.run(checker)
    binary_source_maps.run(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
