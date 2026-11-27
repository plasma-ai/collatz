"""Exact signed gap identities on retained rational controls."""

from __future__ import annotations

from util.checks import require
from util.controls import DELTA, check_literal

CTRLS = [
    'dPdPRPRVRV',
    'PdPRVRPdVR',
    'QPRVRPdVdPPRPRVRPRPdPQPdVdPdVRPQV',
    'RPRPRVRPdV',
    'PRPRVQVRPR',
    'PQVRPRVdPR',
    'RPRVdPQVRP',
]
TYPES = {'P': 'P', 'Q': 'Q', 'd': 'Dp', 'R': 'R', 'V': 'V'}
UP = {'P': 0, 'A': 10, 'B': -10, 'FQ': 5, 'FDp': 3}
DOWN = {'Q': 11, 'Dp': 12, 'R': 14}
for t, d in DELTA.items():
    DOWN['D' + t] = 8 * d
    DOWN['E' + t] = 8 * d - 30


def gap_controls():
    """Check every gap row and the cyclic context-break bound."""
    records = []
    for word in CTRLS:
        labels = [TYPES[t] for t in word]
        _H, holes, _xs = check_literal(labels)
        v, lab = ([], [])
        for h, t in zip(holes, labels):
            u = (h + 5) / 4
            if t == 'V':
                v.extend([u, (9 * u + 10) / 8])
                lab.extend(['A', 'B'])
            else:
                v.append(u)
                lab.append(t)
        n = len(v)
        theta = (8 * max(v) + 10) / 9
        old = list(lab)
        for i, u in enumerate(v[:]):
            if u > theta:
                t = old[i]
                v[i] = (3 * u + DELTA[t]) / 4
                lab[i] = 'B' if t == 'R' else 'F' + t
                pred = (i - 1) % n
                lab[pred] = ('D' if old[pred] == 'P' else 'E') + t
        order = sorted(range(n), key=lambda i: v[i])
        rank = {j: i for i, j in enumerate(order)}
        shifts = {(rank[(i + 1) % n] - rank[i]) % n for i in range(n)}
        require(len(shifts) == 1, 'len(shifts) == 1')
        c = shifts.pop()
        a = n - c
        v = [v[i] for i in order]
        lab = [lab[i] for i in order]
        g = [v[i + 1] - v[i] for i in range(n - 1)]
        succ = {i: c - 1 if i == a - 1 else (i + c) % n for i in range(n - 1)}
        require(
            set(succ.values()) == set(range(n - 1)),
            'set(succ.values()) == set(range(n - 1))',
        )
        at = 0
        seen = set()
        while at not in seen:
            seen.add(at)
            at = succ[at]
        require(len(seen) == n - 1 and at == 0, 'len(seen) == n - 1 and at == 0')
        for i in range(n - 1):
            if i < a - 1:
                r, e, carry = (2, 3, UP[lab[i + 1]] - UP[lab[i]])
            elif i > a - 1:
                r, e, carry = (3, 5, DOWN[lab[i + 1]] - DOWN[lab[i]])
            else:
                r, e, carry = (
                    5,
                    8,
                    9 * DOWN[lab[a]]
                    - 27 * UP[lab[a - 1]]
                    + 32 * UP[lab[0]]
                    - 8 * DOWN[lab[-1]],
                )
            require(
                2**e * g[succ[i]] == 3**r * g[i] + carry,
                '2 ** e * g[succ[i]] == 3 ** r * g[i] + carry',
            )
        B = sum(lab[i] != lab[(i + 1) % n] for i in range(n))
        for ell in range(1, 2 * n + 1):
            contexts = {
                tuple(lab[(i + j * c) % n] for j in range(ell)) for i in range(n)
            }
            require(
                len(contexts) <= max(1, B * ell), 'len(contexts) <= max(1, B * ell)'
            )
        gorder = sorted(range(n - 1), key=lambda i: g[i])
        grank = {j: i for i, j in enumerate(gorder)}
        gs = {(grank[succ[i]] - grank[i]) % (n - 1) for i in range(n - 1)}
        records.append((n, c, B, len(gs)))
    require(
        [row[2] for row in records] == [11, 7, 36, 8, 12, 8, 11],
        'all retained rank-break controls',
    )
    require(records[2][3] == 20, 'twenty gap-rank shifts in the longest control')
    print('exact gap identities and rank-break controls passed', records)
