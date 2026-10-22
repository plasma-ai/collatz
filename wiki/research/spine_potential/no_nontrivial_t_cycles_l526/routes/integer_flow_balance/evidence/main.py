"""Exact finite controls for integer flow balance.

Run from the repository root:
    balance_routes=wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes
    uv run --no-sync python "$balance_routes/integer_flow_balance/evidence/main.py"

The full deterministic run normally takes under one second. It uses only
exact integers, the standard library and the repository Checker. It checks
the three retained finite certificates and no unbounded or cycle-restricted
claim. There is no solver dependency, and python -O keeps every check.
"""

from __future__ import annotations

import json
from collections import Counter
from copy import deepcopy
from itertools import pairwise
from pathlib import Path

from tools import Checker, evidence_parser


def odd_step(n):
    if n <= 0 or n % 2 != 1:
        raise ValueError('The source must be a positive odd integer.')
    value = 3 * n + 1
    exponent = (value & -value).bit_length() - 1
    return value >> exponent, exponent


def transition_valid(row):
    if len(row) != 4 or any(type(value) is not int for value in row):
        return False
    n, y, exponent, count = row
    return (
        min(n, y, exponent, count) > 0
        and n % 2 == 1
        and y % 2 == 1
        and (3 * n + 1) == (1 << exponent) * y
    )


def statistics(rows):
    source_product = target_product = 1
    source_sum = target_sum = mass = exponent_sum = 0
    boundary = Counter()
    for row in rows:
        if not transition_valid(row):
            raise ValueError('Invalid transition or multiplicity.')
        n, y, exponent, count = row
        source_product *= pow(n, count)
        target_product *= pow(y, count)
        source_sum += n * count
        target_sum += y * count
        mass += count
        exponent_sum += exponent * count
        boundary[y] += count
        boundary[n] -= count
    return {
        'product_equal': source_product == target_product,
        'source_sum': source_sum,
        'sum_change': target_sum - source_sum,
        'mass': mass,
        'exponent': exponent_sum,
        'boundary': {
            str(n): coefficient
            for n, coefficient in sorted(boundary.items())
            if coefficient
        },
    }


def flux(rows, cut):
    return sum(count * (int(n <= cut) - int(y <= cut)) for n, y, _, count in rows)


def paths_valid(paths, rows):
    vertices = [n for path in paths for n in path]
    if len(set(vertices)) != len(vertices) or any(len(path) < 2 for path in paths):
        return False
    edges = Counter()
    for path in paths:
        for n, y in pairwise(path):
            computed_y, exponent = odd_step(n)
            if computed_y != y:
                return False
            edges[(n, y, exponent, 1)] += 1
    return edges == Counter(tuple(row) for row in rows)


def rejects_transition(rows):
    try:
        statistics(rows)
    except ValueError:
        return True
    return False


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    data = json.loads(
        (Path(__file__).parent / 'assets' / 'certificates.json').read_text()
    )
    checker = Checker()
    checker.check(
        'exactly the three documented certificates',
        set(data) == {'multiplicative', 'weighted', 'injective'},
    )
    for key in ('multiplicative', 'weighted', 'injective'):
        fixture = data[key]
        rows = fixture['rows']
        checker.check(
            f'{key}: all transitions and exact valuations',
            all(
                transition_valid(row) and odd_step(row[0]) == (row[1], row[2])
                for row in rows
            ),
        )
        summary = statistics(rows)
        checker.check(f'{key}: full integer product balance', summary['product_equal'])
        checker.check(
            f'{key}: documented sums and totals',
            all(
                summary[field] == fixture[field]
                for field in ('sum_change', 'mass', 'exponent')
            ),
        )
        checker.check(
            f'{key}: negative exponent cost',
            summary['exponent'] < 2 * summary['mass'],
        )
        checker.check(
            f'{key}: complete nonzero integer-state boundary',
            bool(summary['boundary']) and summary['boundary'] == fixture['boundary'],
        )
        checker.check(
            f'{key}: exact cut crossing',
            flux(rows, fixture['cut']) == fixture['flux'] != 0,
        )
        checker.check(
            f'{key}: source restrictions',
            all(n > 1 and n % 3 != 0 for n, _, _, _ in rows),
        )
        if key != 'multiplicative':
            checker.check(
                f'{key}: target restrictions and ordinary-size balance',
                all(y > 1 and y % 3 != 0 for _, y, _, _ in rows)
                and summary['sum_change'] == 0,
            )

    fixture = data['injective']
    rows = fixture['rows']
    checker.check(
        'injective: 22 distinct sources and targets, each used once',
        len(rows) == 22
        and len({row[0] for row in rows}) == 22
        and len({row[1] for row in rows}) == 22
        and all(row[3] == 1 for row in rows),
    )
    summary = statistics(rows)
    checker.check(
        'injective: exact sum and positive cell',
        summary['source_sum'] == fixture['sum_inputs'] == 23194
        and summary['mass'] == 22
        and summary['exponent'] == 35
        and (1 << summary['exponent']) - 3 ** summary['mass'] == 2978678759,
    )
    checker.check(
        'injective: twelve disjoint literal paths cover every edge',
        len(fixture['paths']) == 12 and paths_valid(fixture['paths'], rows),
    )
    checker.check(
        'injective: endpoint mismatch at 7 and 11',
        summary['boundary'].get('7') == -1 and summary['boundary'].get('11') == 1,
    )

    mutation = deepcopy(rows)
    mutation[0][2] += 1
    checker.check('mutation: wrong exponent is rejected', rejects_transition(mutation))
    mutation = deepcopy(rows)
    mutation[0][1] += 2
    checker.check(
        'mutation: altered endpoint is rejected', rejects_transition(mutation)
    )
    mutation = deepcopy(rows)
    mutation[0][3] += 1
    changed = statistics(mutation)
    checker.check(
        'mutation: altered multiplicity destroys both balances',
        not changed['product_equal'] and changed['sum_change'] != 0,
    )
    mutation_paths = deepcopy(fixture['paths'])
    mutation_paths[0][-1] = 7
    checker.check(
        'mutation: pretending to close an endpoint breaks the path',
        not paths_valid(mutation_paths, rows),
    )
    trivial = statistics([[1, 1, 2, 1]])
    checker.check(
        'trivial cycle: actual closure with zero exponent cost',
        trivial['product_equal']
        and trivial['sum_change'] == 0
        and not trivial['boundary']
        and trivial['exponent'] == 2 * trivial['mass'],
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
