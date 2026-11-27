"""Replay sparse paid-cost certificates; no numerical optimizer is required."""

import json
from fractions import Fraction as Q
from pathlib import Path

from util import digit_blocks as db
from util.checks import need
from util.log_bounds import binary_eval, isum, log_bounds, logq, scale, sub


def signed_inventory():
    """The old feasible dual is signed; each new bounded range excludes it."""
    root = Path(__file__).resolve().parents[1]
    bank = json.loads((root / 'assets/joint_root_certificates.json').read_text())[
        'polynomials'
    ]
    xs = db.live_states(27, 55)
    need(xs[4] == 47 and xs[36] == 1079, 'original dual endpoints')
    weights = {u: 1 if u == 0 else 4 if u <= 32 else 0 for u in range(0, 52, 4)}
    inventory = {27: 1}
    for u, y in weights.items():
        inventory[xs[u]] = inventory.get(xs[u], 0) - y
        inventory[xs[u + 4]] = inventory.get(xs[u + 4], 0) + y
    need(
        {x: c for x, c in inventory.items() if c} == {47: -3, 1079: 4},
        'same-source signed endpoint inventory',
    )
    k1, n1, p1, e1 = db.core(1079)
    k0, n0, p0, e0 = db.core(47)
    need(
        4 * k1 - 3 * k0 == 0 and 4 * log_bounds(n1)[0] - 3 * log_bounds(n0)[1] > 0,
        'nonnegative height inventories',
    )
    roots, plus, minus = [], [], []
    for p in bank:
        kind = p['kind']
        q = Q(
            4 * db.multiplicity(tuple(p['polynomial']), p1),
            e1 + 1 if kind == 'minus' else 1,
        )
        q -= Q(
            3 * db.multiplicity(tuple(p['polynomial']), p0),
            e0 + 1 if kind == 'minus' else 1,
        )
        need(q >= 0, 'old polynomial inventory nonnegative')
        value = scale(q, log_bounds(p['scale']))
        if kind == 'root' and 'root' in p:
            roots.append(scale(db.joint_weight(Q(p['root']['rho']), Q(9, 10)), value))
        elif kind == 'plus':
            plus.append(value)
        elif kind == 'minus':
            minus.append(value)
    clock = isum(scale(y, logq(Q(u + 5, u + 1))) for u, y in weights.items())
    allowance = isum([log_bounds(6), clock])
    need(isum(roots)[1] <= log_bounds(10)[0], 'old dual joint-root budget')
    need(
        isum(plus)[1] <= allowance[0] and isum(minus)[1] <= allowance[0],
        'old dual integer-evaluation budgets',
    )


def run():
    signed_inventory()
    path = Path(__file__).resolve().parents[1] / 'assets/paid_certificates.json'
    rows = json.loads(path.read_text())
    expected = {
        (27, 22),
        (27, 55),
        (31, 22),
        (31, 55),
        (63728127, 100),
        (63728127, 375),
        (2**22 - 1, 21),
        (2**55 - 1, 54),
    }
    need(len(rows) == len(expected), 'exact paid-certificate count')
    need(
        {(r['source'], r['horizon']) for r in rows} == expected,
        'complete paid-certificate input coverage',
    )
    for row in rows:
        source, horizon = row['source'], row['horizon']
        xs = db.live_states(source, horizon)
        starts = list(range(0, len(xs) - 4, 4))
        ends = sorted(set([0] + starts + [u + 4 for u in starts]))
        terms = row['terms']
        coefficients = [Q(row['a']), Q(row['b'])] + [Q(p['coefficient']) for p in terms]
        need(all(c >= 0 for c in coefficients), 'all polynomial prices nonnegative')
        bounded = [Q(c) for c in row['bounded_coefficients']]
        need(len(bounded) == 2, 'two declared bounded features')
        for term in terms:
            p = term['polynomial']
            need(len(p) > 1 and p[0] == p[-1] == 1, 'monic constant-one feature')
            need(all(isinstance(v, int) for v in p), 'integer polynomial feature')
            need(term['scale'] > 1, 'positive logarithmic feature weight')
        values, bounded_values = {}, {}
        for u in ends:
            k, n, poly, e = db.core(xs[u])
            values[u] = [log_bounds(n), scale(k, log_bounds(2))] + [
                scale(
                    Q(
                        db.multiplicity(tuple(p['polynomial']), poly),
                        e + 1 if p['normalized_minus'] else 1,
                    ),
                    log_bounds(p['scale']),
                )
                for p in terms
            ]
            low, top = binary_eval(n, Q(1, 2)), Q(n, 2 ** (n.bit_length() - 1))
            need(1 <= low < 2 and 1 <= top < 2, 'actual bounded feature ranges')
            bounded_values[u] = [logq(low), logq(top)]
        for u in starts:
            residual = isum(
                [
                    scale(sum(x & 1 for x in xs[u : u + 4]), log_bounds(3)),
                    scale(-4, log_bounds(2)),
                    scale(-1, logq(Q(u + 5, u + 1))),
                ]
                + [
                    scale(c, sub(v, w))
                    for c, v, w in zip(coefficients, values[u + 4], values[u])
                ]
                + [
                    scale(c, sub(v, w))
                    for c, v, w in zip(
                        bounded, bounded_values[u + 4], bounded_values[u]
                    )
                ]
            )
            need(
                residual[1] < 0,
                ('strict rational four-block certificate', source, horizon, u),
            )
        cost = isum(
            [scale(c, v) for c, v in zip(coefficients, values[0])]
            + [scale(c, v) for c, v in zip(bounded, bounded_values[0])]
            + [scale(max(-c, 0), log_bounds(2)) for c in bounded]
        )
        need(cost[0] >= 0, 'full nonnegative source cost')
        # The displayed bounds are consequences of retained inputs, not cached verdicts.
        ceilings = {
            (27, 22): Q(66, 100),
            (27, 55): Q(257, 100),
            (31, 22): Q(2, 100),
            (31, 55): Q(138, 100),
            (63728127, 100): Q(482, 100),
            (63728127, 375): Q(515, 100),
            (2**22 - 1, 21): Q(558, 100),
            (2**55 - 1, 54): Q(1811, 100),
        }
        need(
            cost[1] < ceilings[source, horizon], 'retained rational source-cost ceiling'
        )
    old_low = isum(
        [
            scale(4, logq(Q(225, 128))),
            scale(-3, logq(Q(3, 2))),
            scale(-1, log_bounds(2)),
        ]
    )
    old_top = isum([scale(4, logq(Q(135, 128))), scale(-3, logq(Q(3, 2)))])
    need(
        old_low[0] > Q(34, 100) and old_top[1] < -1,
        'both bounded features exclude the old signed inventory',
    )
    print(
        'Eight exact paid-source certificates and bounded-feature dual exclusion passed'
    )
