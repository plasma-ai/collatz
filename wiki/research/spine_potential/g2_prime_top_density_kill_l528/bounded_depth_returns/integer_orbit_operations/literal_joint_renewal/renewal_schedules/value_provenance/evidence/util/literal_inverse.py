"""Exact target-ray incidence search through every pre-floor endpoint.

Hash (q, det(F_i,r)/W_i), retaining every actual positive clearing and W.
This is complete for the stated donor/endpoint domain, not the infinite bank.
"""

from __future__ import annotations

import importlib
import sys
from fractions import Fraction as F
from math import gcd
from pathlib import Path

ROOT = next(
    (p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').exists())
)
sys.path.insert(
    0,
    str(
        ROOT / 'wiki/theory/g2_divergence/L11328_literal_joint_potential/evidence/util'
    ),
)
lit = importlib.import_module('literal')


def pull(z, a, b):
    A, B = (3 ** z['s'] * a, 2 ** z['t'] * b + z['C'] * a)
    g = gcd(A, B)
    return (A // g, B // g)


def run(n, targets):
    hs, D = lit.complete_history(n)
    end = next((z['t'] for z in hs if z['x'] < n))
    rays = {name: pull(hs[t], a, b) for name, t, a, b in targets}
    tables = {name: {} for name in rays}
    found = {name: None for name in rays}
    count = 0
    for i in range(n.bit_length(), end):
        z = {k: hs[i][k] for k in ('n', 'N', 'X', 's', 'C', 'floor')}
        for offset in range(i + 1):
            for q, r in lit.partial_rows(z, offset).items():
                if q == 0:
                    continue
                count += 1
                W = 2 ** (i + r['k']) * r['p']
                if not W % 3:
                    raise ArithmeticError('W % 3')
                for name, (A, B) in rays.items():
                    delta = 3 ** z['s'] * B - z['C'] * A
                    if delta == 0:
                        continue
                    key = (q, F(delta, W))
                    prior = tables[name].get(key)
                    if (
                        prior
                        and prior['N'] < i
                        and (prior['s'] < z['s'])
                        and (found[name] is None)
                    ):
                        got = lit.pair(prior, r, hs[targets[0][1]])
                        if not (got is not None and tuple(got['ray']) == (A, B)):
                            raise ArithmeticError(
                                "got is not None and tuple(got['ray']) == (A, B)"
                            )
                        if not lit.order(A, 3) < prior['s']:
                            raise ArithmeticError("lit.order(A, 3) < prior['s']")
                        found[name] = dict(
                            descriptor=(prior['N'], prior['offset'], i, offset, q),
                            W=(2 ** (prior['N'] + prior['k']) * prior['p'], W),
                            gcds=(got['G'], got['g']),
                            verified_row=got,
                        )
                    if prior is None:
                        tables[name][key] = r
    return dict(
        n=n,
        entry=n.bit_length(),
        first_descent=end,
        clearings=count,
        target_rays=rays,
        first_matches=found,
    )


def fixtures():
    n = 4194303
    z = lit.history(n, 32)[32]
    left = lit.partial_rows(lit.original(n, 47), 16)[2]
    right = lit.partial_rows(lit.original(n, 48), 18)[2]
    rr = lit.pair(left, right, z)
    a, b = rr['local']
    control = run(n, [('known_literal', 32, a, b)])
    if not control['first_matches']['known_literal'] is not None:
        raise ArithmeticError("control['first_matches']['known_literal'] is not None")
    ge = run(
        59718906902231428199135911,
        [
            ('old71', 71, 44, 65),
            ('early104', 104, 1, -11762),
            ('next109', 109, 1, -8),
            ('held112', 112, 1, -1),
        ],
    )
    hs, D = lit.complete_history(ge['n'])
    old = pull(hs[71], 44, 65)
    new = ge['target_rays']['next109']

    def cost(z, ray):
        A, B = ray
        a, b = (2 ** z['t'] * A, 3 ** z['s'] * B - z['C'] * A)
        g = gcd(a, b)
        Q = F(2 ** lit.val2(A * ge['n'] + B), A + abs(B))
        return F(max(abs(a), abs(b)), g) / Q

    tests = []
    for t in range(72, 113):
        if D[t] != 3 * lit.val2(hs[t]['x'] + 1):
            continue
        R = cost(hs[t], old) * cost(hs[t], new)
        storage = max(
            [cost(hs[u], old) ** 4 / hs[u]['x'] for u in range(71, t)]
            + [cost(hs[u], new) ** 4 / hs[u]['x'] for u in range(t, 113)]
        )
        tests.append(
            dict(
                t=t,
                R2_over_X=R**2 / hs[t]['x'],
                storage_max=storage,
                endpoints_reached=t >= 106,
            )
        )
    ge['direct_literal_repair'] = tests
    out = dict(control=control, bridge=ge)
    return out
