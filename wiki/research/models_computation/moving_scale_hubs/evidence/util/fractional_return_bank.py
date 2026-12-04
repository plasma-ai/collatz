"""Exact source transport with certified p-energy bank at A=512."""

from __future__ import annotations

import bisect
import json
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path

from util import complete_pairs as cp
from util.fractional_price import power

OUT = Path(__file__).resolve().parents[1] / 'output' / 'residue'
OUT.mkdir(parents=True, exist_ok=True)
A, J, t = 512, 6, F(10, 21)


def en(sizes):
    vals = [power(s) for s in sizes]
    return tuple(sum(v[i] for v in vals) for i in (0, 1))


def minus(x, y):
    return x[0] - y[1], x[1] - y[0]


for q, c in [(3, 1), (3, -1), (5, 1)]:
    records, done, _, peak = cp.trajectories(q, c)

    def label(n, H):
        k = bisect.bisect_left(records[n], H)
        if k < len(records[n]):
            return records[n][k]
        if not done[n]:
            raise ValueError(('unresolved', n, H))
        return 0

    top = 2**22 if q == 5 else 1 << peak.bit_length()
    previous = {}
    rows = []
    bank = [F(0), F(0)]
    finite = [F(0), F(0)]
    evaluated = [F(0), F(0)]
    for j in range((top // A).bit_length()):
        H = 2**j * A
        atoms = defaultdict(list)
        for n in range(1, A):
            e = label(n, H)
            if e:
                atoms[e].append(n)
        K = en(len(v) for v in atoms.values())
        if not j:
            E = K
        else:
            survived = []
            absorbed = []
            for members in previous.values():
                target = label(members[0], H)
                if not all(label(n, H) == target for n in members):
                    raise ValueError('component split')
                (survived if target else absorbed).append(len(members))
            G = minus(K, en(survived))
            W = en(absorbed)
            if G[1] < 0:
                raise ValueError('negative merger gain')
            net = minus(G, W)
            for k in (0, 1):
                bank[k] += t**j * net[k]
        if j <= J:
            for k in (0, 1):
                finite[k] += t**j * K[k]
        for k in (0, 1):
            evaluated[k] += t**j * K[k]
        row = dict(
            j=j,
            H=H,
            counts=sorted(map(len, atoms.values()), reverse=True),
            K=[float(v) for v in K],
        )
        if j:
            row.update(
                gain=[float(v) for v in G],
                absorption=[float(v) for v in W],
                discounted_net=[float(t**j * v) for v in net],
            )
        rows.append(row)
        previous = atoms
    Q = tuple(evaluated)
    tail = t ** len(rows) / (1 - t) * power(sum(map(len, previous.values())))[1]
    report = dict(
        q=q,
        c=c,
        E=[float(v) for v in E],
        F=[float(v) for v in finite],
        Q_evaluated=[float(v) for v in Q],
        Q_tail=float(tail),
        finite_cost=[
            float((finite[0] - 2 * E[1]) / A),
            float((finite[1] - 2 * E[0]) / A),
        ],
        bank=[float(v) for v in bank],
        exact=dict(
            E=[str(v) for v in E],
            F=[str(v) for v in finite],
            Q=[str(v) for v in Q],
            tail=str(tail),
            bank=[str(v) for v in bank],
        ),
        rows=rows,
    )
    (OUT / f'fractional_return_bank_{q}_{c}.json').write_text(
        json.dumps(report, indent=2) + '\n'
    )
    print(json.dumps({k: v for k, v in report.items() if k not in ('rows', 'exact')}))
    print(
        'early bank',
        json.dumps([{k: v for k, v in r.items() if k != 'counts'} for r in rows[:6]]),
    )
