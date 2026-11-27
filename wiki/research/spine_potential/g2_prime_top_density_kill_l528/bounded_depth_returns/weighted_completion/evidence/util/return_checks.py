"""Recompute the retained return-image identities and exact finite optima."""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from . import (
    return_cost,
    return_coupled,
    return_image,
    return_pairs,
    return_shadow,
    return_sparse,
)
from .common import need


def run():
    inverse = return_shadow.test_inverse()
    statistics = return_shadow.test_shadow_statistics()
    pairs = return_pairs.run()
    coupled = [
        return_coupled.run(tag, seed, m)
        for tag, seed in [
            ('collatz', 27),
            ('collatz', 77671),
            ('V', 27),
            ('quinary', 7),
        ]
        for m in (0, 2, 4, 8)
    ]
    need(
        all(row.get('nonzero_firings', 0) for row in coupled if row['m'] >= 2),
        'each retained positive-order coupled bank has a nonzero-source firing',
    )
    images = return_image.suite()
    sparse = return_sparse.run()
    costs = return_cost.run()
    pins = json.loads(
        (Path(__file__).parents[1] / 'assets/return_costs.json').read_text()
    )
    exact = {
        (r['map'], r['seed'], r['m'], r['metric'], tuple(r['target'])): r['all_scalar']
        for r in costs
        if r.get('all_scalar')
    }
    need(len(exact) == len(pins) == 16, 'complete finite all-scalar optimization grid')
    for pin in pins:
        key = (pin['map'], pin['seed'], pin['m'], pin['metric'], tuple(pin['target']))
        need(
            Fraction(exact[key]['cost']) == Fraction(pin['minimum']),
            'recomputed exact global minimum agrees with the displayed finite result',
        )
    r = exact[('collatz', 27, 8, 'coefficient', (1, 4))]
    need(r['cost'] == '8829321044323095', 'least-scalar shortcut counterexample')
    need(
        abs(int(r['best_multiplier'])) == 1735283,
        'global optimizer uses a larger scalar than the least image scalar',
    )
    least = next(
        row
        for row in costs
        if row['map'] == 'collatz'
        and row['seed'] == 27
        and row['m'] == 8
        and row['metric'] == 'coefficient'
    )
    need(
        Fraction(least['least_scalar_cost']) > Fraction(r['cost']),
        'the least image scalar costs strictly more than the all-scalar minimum',
    )
    for b0 in (0, 1):
        for b1 in (0, 1):
            source = 243 * 128**2 - 371 * 243 * 128 + 128 * 243**2
            constant = -371 * b0 * 128 + 128 * (243 * b0 + 128 * b1)
            need(
                source == 0 and constant == 128**2 * (b1 - b0),
                'source-annihilating filter pays all dyadic precision to content',
            )
    return dict(
        inverse=len(inverse),
        statistics=len(statistics),
        pairs=len(pairs),
        coupled=len(coupled),
        images=len(images),
        sparse=len(sparse['sparse']),
        repeats=len(sparse['repeated']),
        costs=len(costs),
        exact=len(exact),
    )
