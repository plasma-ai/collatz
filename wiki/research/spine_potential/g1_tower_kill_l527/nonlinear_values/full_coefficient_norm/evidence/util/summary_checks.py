"""Exact summary assertions and the constrained-family counterexample."""

from __future__ import annotations

import json
from fractions import Fraction as Q

from .nonaffine_norms import OUT, b, c
from .validation import ensure


def main():
    rows = json.loads((OUT / 'nonaffine_norms.json').read_text())
    release = json.loads((OUT / 'degree_release.json').read_text())
    f = {j * (j + 1) // 2: 2 ** (j - 1) for j in range(1, 12)}
    K = b.full_kernel(f, 1, 21)
    ensure(K.nrows() == 0, 'Exact obligation: K.nrows() == 0')

    old = next(d for d in rows if d['name'] == 'allzero' and d['L'] == 63)
    new = next(d for d in release if d['L'] == 63)
    ensure(
        Q(old['best_individual']['gain']) < Q(1, 2**444),
        "Exact obligation: Q(old['best_individual']['gain']) < Q(1, 2 ** 444)",
    )
    ensure(
        2**34 < Q(new['best_individual']['gain']) < 2**35,
        "Exact obligation: 2 ** 34 < Q(new['best_individual']['gain']) < 2 ** 35",
    )
    ensure(
        new['best_individual']['positive_integer_roots'] == [],
        "Exact obligation: new['best_individual']['positive_integer_roots'] == []",
    )
    ensure(
        Q(new['square']['gain']) < 1, "Exact obligation: Q(new['square']['gain']) < 1"
    )

    checks = 0
    for d in rows + release:
        sq = d['square']
        if sq is None:
            continue
        left, right = [d['certificates'][i] for i in sq['source_indices']]
        kl = left['order'] + c.v2(left['content'])
        kr = right['order'] + c.v2(right['content'])
        if left['order_is_lower_bound'] and right['order_is_lower_bound']:
            continue
        predicted = 2 * min(kl, kr) + (kl == kr)
        got = sq['order'] + c.v2(sq['content'])
        ensure(
            not sq['order_is_lower_bound'] and got == predicted,
            "Exact obligation: not sq['order_is_lower_bound'] and got == predicted",
        )
        checks += 1

    summary = {
        'kernel_count': len(rows) + len(release),
        'finite_realizer_checks': sum(
            d['finite_realizer_checks'] for d in rows + release
        ),
        'sum_square_order_checks': checks,
        'triangular_L1_M21_kernel_rank': K.nrows(),
        'cubic_gain_exact_interval': [34, 35],
        'quadratic_gain_less_than_2_power': -444,
        'status': 'PASS',
    }
    (OUT / 'summary_checks.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps(summary, indent=2))
