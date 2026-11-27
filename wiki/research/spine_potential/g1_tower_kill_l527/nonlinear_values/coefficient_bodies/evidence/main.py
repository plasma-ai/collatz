"""Exact evidence for constrained coefficient bodies and their finite transport.

Run: uv run --no-sync python <this path>
The full check reconstructs six complete quotient polygons, their optimal
rational lifts and all-positive-integer-root minima; 30 local windows; the
seed-193 and seed-15663 counterexamples; 280 eventual-cycle continuations;
513 signed carry identities; fourteen signed full-kernel controls; two complete
block walks with 70 and 42 operations; all 32 six-bit block-5 endpoints;
53 full-fiber corrections and two actual transported lift constructions;
nine windows on a divergent-real-series H1 tape; and six maximum diamonds.
All theorem checks use integers/rationals and survive python -O. Logs are only
for display. Uses the retained signed_values and evaluation_fibers modules,
python-flint at one thread, and the repository Checker. No cached result is an
input: required intermediates are rebuilt in dependency order in output/.
Expected full runtime is a few minutes. --quick omits the two large block
walks, 32 cell endpoints, correction products and their support boxes, and
reports that restriction. Finite domains do not prove cofinal H1 growth.
"""

from __future__ import annotations

import contextlib
import importlib
import json
import math
import sys
from fractions import Fraction as Q

import flint
from util.shared import OUT, c

from tools import Checker, evidence_parser


def read(name):
    return json.loads((OUT / (name + '.json')).read_text())


def scalar_squared(row, area_key):
    return (
        Q(1 << (2 * row['common_order']), 4 * (1 << row['lattice_order']))
        * Q(row[area_key])
        / (1 + Q(row['F'])) ** 4
    )


def probe(name, *args, function='probe'):
    """Rebuild one dependency, preserving its complete output on failure."""
    module = importlib.import_module('util.' + name)
    old_argv = sys.argv
    sys.argv = [name, *map(str, args)]
    try:
        with (OUT / (name + '.txt')).open('w') as log:
            with contextlib.redirect_stdout(log):
                getattr(module, function)()
    finally:
        sys.argv = old_argv
    print('Reconstructed:', name, *args, flush=True)


def main():
    args = evidence_parser(__doc__ or '').parse_args()
    flint.ctx.threads = 1
    sys.set_int_max_str_digits(0)
    check = Checker()
    for name in [
        'finite_obstructions',
        'horizon_controls',
        'signed_kernels',
        'gauge_polygon',
        'gauge_area_controls',
        'body_bounds',
        'body_local_counterexample',
        'body_divergent_real',
    ]:
        probe(name)
    probe('body_cells_controls', function='controls')
    probe('two_lift_bounds', function='exact_cases')

    obstructions = read('attack_gauge')
    f, _ = c.series_from_parities(obstructions['restricted_norm']['parity_prefix'])
    check.check(
        'seed-193 actual coefficients and constrained cost',
        [f.get(i, 0) for i in range(4)] == [0, 1, 2, 12]
        and obstructions['restricted_norm']['least_integer_seed'] == 193
        and Q(obstructions['restricted_norm']['constrained_cost']) == Q(25, 16),
    )
    horizon = read('attack_horizon')
    check.check(
        'all 280 continuations and 513 signed identities',
        horizon['horizon_summary']
        == {'cases': 280, 'censored': 0, 'm1_pd': 40, 'initial_pd': 277}
        and sum(r['checked_odd_times'] for r in horizon['signed_controls']) == 513,
    )
    signed = read('attack_repairs')
    controls = signed['signed_full_kernel_controls']
    check.check(
        'fourteen full signed kernels retain zero values and finite ceilings',
        len(controls) == 14
        and sum(r['zero_evaluations'] for r in controls) == 172
        and sum(r['nonzero_ceiling_checks'] for r in controls) == 3,
    )
    exact = read('gauge_polygon')
    check.check(
        'six global norm minima and all-root barriers',
        len(exact) == 6
        and all(
            r['status'] == 'exact minimum' and r['root_barrier_pass'] for r in exact
        )
        and [r['body_vertices'] for r in exact] == [28, 58, 132, 28, 48, 122],
    )
    check.check(
        'actual order is not the lattice index',
        exact[1]['lattice_index_v2'] == 35 and exact[1]['common_order'] == 33,
    )
    local = read('body_local_counterexample')
    failing_pair = [
        r
        for r in local
        if r['family'] == 'shallow' and r['L'] == 4 and r['M'] in [9, 10]
    ]
    check.check(
        'thirty local windows and the exact decreasing scalar witness',
        len(local) == 30
        and len(failing_pair) == 2
        and all(r['canonical'] and r['root_pass'] for r in failing_pair)
        and [r['common_order'] for r in failing_pair] == [10, 11]
        and [Q(r['root_norm']) for r in failing_pair] == [10228, 49940]
        and Q(read('body_local_witness')['squared_scalar_ratio'])
        == Q(53623937537800, 85119464193293)
        < 1,
    )
    diamonds = read('two_lift_exact')
    check.check(
        'six actual two-lift diamonds lose at most half a bit',
        len(diamonds) == 6
        and all(
            1 <= Q(r['area_ratio']) <= 2 and r['root_barrier_pass'] for r in diamonds
        ),
    )
    controls = read('body_bounds_controls')
    check.check(
        'thirteen forbidden cyclic lines and one blocked rank-two control',
        len(controls) == 14
        and sum(r['image_rank'] == 1 for r in controls) == 13
        and all(
            (not r['root_free'] and r['residue_zero'])
            if r['image_rank'] == 1
            else not r['root_barrier_pass']
            for r in controls
        ),
    )
    divergent = read('body_divergent_real')
    hole = next(
        r for r in divergent if r['bounds']['L'] == 63 and r['bounds']['M'] == 186
    )
    repair = next(r for r in divergent if r['bounds']['L'] == 64)
    upper = (
        Q(1 << hole['bounds']['certified_order'])
        / Q(hole['data']['direction_cost_lower'])
        / (1 + Q(hole['data']['F'])) ** 2
    )
    check.check(
        'the rank-one hole has a certified poor optimum',
        hole['bounds']['image_rank'] == 1
        and not hole['bounds']['residue_zero']
        and upper < Q(2) ** (-1169),
    )
    check.check(
        'one degree repairs the tested H1 hole',
        repair['bounds']['image_rank'] == 2
        and repair['bounds']['common_order'] == repair['bounds']['lattice_order'] == 364
        and repair['bounds']['root_barrier_pass']
        and scalar_squared(repair['bounds'], 'inner_area') > 2**202,
    )

    if not args.quick:
        for code in [21, 0]:
            probe('body_bounds', 8, code)
        probe('body_transport', function='run')
        probe('body_renewal', function='run')
        probe('body_cells_controls', function='cell_endpoints')
        probe('two_lift_bounds', function='box_cases')
        boxes = read('two_lift_boxes')
        for code, count, final_order, growth in [(21, 70, 314, 30), (0, 42, 285, 17)]:
            rows = read(f'body_bounds_block8_cell{code}')
            ends = [r for r in boxes if r['label'] == f'block8-cell{code}']
            check.check(
                f'complete block 8 cell {code}: all updates, costs and roots',
                len(rows) == count + 1
                and rows[0]['raw']['common_order'] == 239
                and rows[-1]['raw']['common_order'] == final_order
                and all(
                    r['raw']['root_barrier_pass'] and r['retained']['root_barrier_pass']
                    for r in rows
                ),
            )
            check.check(
                f'full-body growth exceeds {growth} bits for cell {code}',
                len(ends) == 2
                and Q(ends[-1]['lower_S_squared']) / Q(ends[0]['upper_S_squared'])
                > 2 ** (2 * growth),
            )
        cells = read('body_cells_block5')
        check.check(
            'all 32 cell endpoints exceed seven bits with roots excluded',
            len(cells) == 32
            and all(
                r['first']['root_barrier_pass']
                and r['last']['root_barrier_pass']
                and scalar_squared(r['last'], 'inner_area')
                / scalar_squared(r['first'], 'upper_area')
                > 2**14
                for r in cells
            ),
        )
        corrections = read('body_transport')
        product = math.prod(Q(r['cost_factor']) for r in corrections['rows'])
        check.check(
            'the uniform correction bound is insufficient',
            corrections['window_count'] == 53 and product > 2**135,
        )
        renewal = read('body_renewal')
        start = scalar_squared(
            read('body_bounds_block8_cell21')[0]['retained'], 'inner_area'
        )
        check.check(
            'frozen and renewed actual lifts exceed 28 and 33 bits',
            Q(renewal['rows'][-1]['frozen_S_squared']) / start > 2**56
            and Q(renewal['rows'][-1]['renewed_S_squared']) / start > 2**66
            and all(r['frozen_root_pass'] for r in renewal['rows']),
        )
        telescoped = math.prod(
            Q(r['carried_area'])
            / Q(r['old_area'])
            * Q(r['renewed_area'])
            / Q(r['carried_area'])
            for r in renewal['rows']
        )
        check.check(
            'exact cumulative area accounting',
            telescoped
            == Q(renewal['rows'][-1]['renewed_area'])
            / Q(renewal['rows'][0]['old_area']),
        )
    else:
        print(
            'QUICK: complete blocks, cell endpoints, correction products and their support boxes omitted.'
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
