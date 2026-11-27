"""Exact finite scope for complete climbers and arithmetic-cell transport.

This checks finite graphs, witnesses and full stopped cohorts, not any
asymptotic bound. The complete graphs have no external time cutoff. Root
comparisons use rational integer-root enclosures and survive Python -O.
"""

import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

from . import arithmetic_cells, block_transport, climbers
from .deep_return import stopped_balance
from .graph import boundary_graph, step


def check(checker, quick=False):
    witness = json.loads(
        (Path(__file__).parent.parent / 'assets/transport_witnesses.json').read_text()
    )
    for q, c in ((3, 1), (3, -1), (5, 1)):
        for H in range(3, 60):
            full, _ = boundary_graph(1, H, q, c)
            sparse = climbers.Reach(H, q, c)
            if any(sparse.label(v) != full[v] for v in range(1, H)):
                raise ValueError('sparse complete labels disagree with dense graph')
    checker.check(
        'sparse and dense exact terminal labels at 171 map-height pairs', True
    )

    checker.check(
        '96 finite parity-horizon cases and integer exponent comparison',
        len(climbers.horizon_checks()) == 96,
    )
    for a, R, P, L, V, delta in witness['signed_rows']:
        row = climbers.levels(a, 3, 1, R)
        balance = row['balance']
        checker.check(
            f'actual first-dip signed witness at A={1 << a}',
            (
                balance['initial'],
                row['L'],
                balance['terminal'],
                balance['signed_defect'],
            )
            == (P, L, V, delta),
        )
        if a == 13:
            checker.check(
                'a uniform level coefficient 53/100 fails on distinct sources',
                row['ever'] == [289, 218, 192, 175, 1, 1]
                and 100 * row['ever'][1] > 53 * row['ever'][0],
            )
    for key, field in (
        ('reset_base', 'repeated_base_witness'),
        ('reset_increase', 'unit_increasing_witness'),
    ):
        w = witness[key]
        row = climbers.levels(w['a'], 3, 1, w['R'])
        actual = row[field]
        checker.check(
            key + ' from the actual clocked support',
            actual == {name: w[name] for name in ('u', 'mass', 'entrances', 'path')},
        )
    full, _ = boundary_graph(1, 256, 5, 1)
    bal = stopped_balance({5: 1}, full, 256, 5, 1)
    checker.check(
        'nonunit cycle-terminal control',
        full[5] == -13
        and bal['initial'] == 5
        and bal['terminal'] == 13
        and bal['signed_defect'] == 16,
    )

    w = witness['contracting_climber']
    reach = climbers.Reach(w['H'], 3, 1)
    x = w['source']
    for _ in range(w['first_clock']):
        x = step(x, 3, 1)
    path = [x]
    for _ in range(w['second_clock']):
        x = step(x, 3, 1)
        path.append(x)
    checker.check(
        'contracting block on a complete actual climber',
        path == w['path']
        and path[-1] < path[0]
        and reach.label(w['source']) >= w['H']
        and climbers.ceil_root(w['R'] ** 8, 5) == w['H'],
    )
    for k in range(2, 20):
        x = (1 << k) - 1
        for _ in range(k):
            if x % 2 != 1:
                raise ValueError('all-odd multiplicity witness')
            x = step(x, 3, 1)
        if x != 3**k - 1:
            raise ValueError('all-odd affine image')
    checker.check('integer atoms invalidate the pointwise binomial image average', True)

    for q, c, key in (
        (3, 1, 'complete_climbers_plus_8_5'),
        (3, -1, 'complete_climbers_minus_8_5'),
    ):
        ks = (14, 17) if quick else range(14, 18)
        for k in ks:
            row = climbers.climbers(k, q, c, 8, 5)
            checker.check(
                f'complete climber count q={q}, c={c}, k={k}',
                row['total'] == witness[key][k - 14] and row['unresolved'] == 0,
            )
            if (q, c, k) == (3, 1, 17):
                checker.check(
                    'complete-frontier weights differ from global packet maxima',
                    [b['maximum_mass'] for b in row['blocks'][:4]]
                    == [259, 1902, 3953, 7671]
                    and [b['future_hit_max'] for b in row['blocks'][:4]]
                    == [2, 4, 4, 0],
                )
    for k in (10, 13) if quick else range(10, 14):
        row = climbers.climbers(k, 5, 1, 2, 1)
        checker.check(
            f'complete quinary square-height count k={k}',
            row['total'] == witness['complete_climbers_five_square'][k - 10],
        )

    w = witness['sqrt_exits']
    reach = climbers.Reach(w['H'], 3, 1)
    exits = [n for n in range(1, w['R']) if reach.label(n) >= w['H']]
    checker.check(
        'eight actual sources at the square-root counterexample',
        exits == w['sources'] and all(reach.label(n) == w['first_exit'] for n in exits),
    )
    last = 10 if quick else 17
    for k in range(4, last + 1):
        row = climbers.moments(k, 3, 1)
        lower, upper = row['positive_budget_interval']
        checker.check(
            f'square-root complete positive variation k={k}',
            lower > 0 if 5 <= k <= 9 else upper == 0,
        )

    w = witness['quarter_increase']
    reach = climbers.Reach(w['R'] ** 3, 3, 1)
    mass = Counter({v: 1 for v in range(1, w['R'])})
    for j in range(5):
        new = Counter()
        for v, weight in mass.items():
            length = 5 if j == 0 else max(1, v.bit_length() - 1)
            x, _, _, _, kind = reach.block(v, length)
            if kind == 'live':
                new[x] += weight
            elif kind != 'cycle':
                raise ValueError('unexpected upper exit in quarter-power witness')
        mass = new
        if j in (3, 4):
            key = 'before' if j == 3 else 'after'
            checker.check(
                f'quarter-power witness after block {j + 1}',
                dict(mass) == {int(v): weight for v, weight in w[key].items()},
            )
    checker.check(
        'strict fourth-power separation of the two cohort potentials',
        4 * 2**4 < 3**4
        and 334 * 2**4 < 9**4
        and 425 * 4**4 < 19**4
        and 319 > 4**4
        and 3644 * 2**4 > 15**4
        and 23 * 4 > 43 * 2,
    )

    for q, c, last_full in ((3, 1, 17), (3, -1, 15), (5, 1, 13)):
        first = 8 if q == 5 else 4
        last = min(last_full, 10) if quick else last_full
        for k in range(first, last + 1):
            row = block_transport.run(k, q, c, 3, profile=(q, c, k) == (3, 1, 17))
            lower, upper = row['exact_budget'][4]
            if q == 3:
                expected_positive = c == 1 and k in (5, 6)
                checker.check(
                    f'complete capped quarter budget q={q}, c={c}, k={k}',
                    lower > 0 if expected_positive else upper == 0,
                )
            else:
                checker.check(
                    f'complete quinary cube-height count k={k}',
                    row['total_exit'] == witness['complete_quinary_cube'][k - 8]
                    and lower > 0,
                )
            if (q, c, k) == (3, 1, 17):
                best = [
                    max(
                        Fraction(c['quarter_units'], b['profile']['high_quarter_units'])
                        for c in b['profile']['cells']
                        if c['L'] == 4
                    )
                    for b in row['blocks'][:6]
                ]
                checker.check(
                    'fixed four-point cell partitions leave actual uncovered mass',
                    Fraction(27, 100) < best[0] < Fraction(28, 100)
                    and Fraction(9, 100) < best[1] < Fraction(10, 100)
                    and Fraction(1, 100) < best[5] < Fraction(2, 100),
                )
    # These are exact ratios of rational root floors; prose reports approximate
    # potential coverage, with errors bounded by one root unit per source.
    cells = arithmetic_cells.cell_checks()
    checker.check(
        '2940 exact parity cells and 1631 admissible cells for each ternary sign',
        all(cells[str((3, c))] == dict(cells=2940, admissible=1631) for c in (1, -1)),
    )
    checker.check(
        'literal quinary cell increases its potential',
        cells['quinary_witness']['endpoint'] == [50, 253],
    )

    for k in (8, 15) if quick else range(8, 16):
        row = arithmetic_cells.transport(k)
        checker.check(
            f'adaptive complete source conservation and positive residual k={k}',
            len(row['blocks']) == witness['adaptive_stages'][k - 8]
            and row['killed'] == (1 << k) - 1
            and row['exits'] == 0
            and row['exact_U'][1] == 0
            and row['exact_high_residual_positive'][0] > 0,
        )
        if k == 15:
            checker.check(
                'native growing residual survives adaptive extraction',
                row['first_positive_residual'] == witness['adaptive_positive_packet'],
            )
            # Rational enclosures, not rounded displays, certify the budget range.
            initial = block_transport.potential(
                Counter({v: 1 for v in range(1, 1 << k)}), 0, 1 << (3 * k), 4
            )
            lo, hi = row['exact_high_residual_positive']
            checker.check(
                'complete residual budget lies between 15 and 16 percent of initial',
                100 * lo > 15 * initial[1] and 100 * hi < 16 * initial[0],
            )
    minus = arithmetic_cells.transport(13, 3, -1)
    checker.check(
        'adaptive minus control permits cycles and positive variation',
        minus['exits'] == 0
        and minus['killed'] == 8191
        and minus['exact_U'][0] > 0
        and minus['exact_high_residual_positive'][0] > 0,
    )
    print(
        'Transport scope: complete finite cohorts; no asymptotic residual estimate checked.'
    )
