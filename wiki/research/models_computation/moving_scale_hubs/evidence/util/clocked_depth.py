"""Check the retained floor and the logarithmic-size amortized path bound."""

from __future__ import annotations

import json

from util.deep_checks import certificate
from util.short_floor import above_base
from util.single_height import CV


def construct(root, y):
    stack = [(root, 32 * y, 0, 0)]
    seen = set()
    leaves = 0
    max_steps = 0
    X = root << y
    while stack:
        v, a, b, time = stack.pop()
        if not v not in seen:
            raise ValueError('v not in seen')
        seen.add(v)
        if not len(seen) < 2000000:
            raise ValueError('len(seen) < 2000000')
        if not (1 << 50 * time) * root**241 * v**69 <= X**310:
            raise ValueError('(1 << 50 * time) * root ** 241 * v ** 69 <= X ** 310')
        if not above_base(a, b):
            leaves += 1
            max_steps = max(max_steps, time)
            continue
        e0 = 1 if v % 3 == 2 else 2
        children = 0
        for e in range(e0, e0 + 54, 2):
            u = ((1 << e) * v - 1) // 3
            if u % 3 == 0:
                continue
            children += 1
            if not 3 * u + 1 == (1 << e) * v:
                raise ValueError('3 * u + 1 == (1 << e) * v')
            if not (1 << e) * v <= X:
                raise ValueError('(1 << e) * v <= X')
            stack.append(
                (u, a - 1, b, time + e) if e == 1 else (u, a - 32 * e, b + 1, time + e)
            )
        if not children == 18:
            raise ValueError('children == 18')
    return dict(root=root, y=y, nodes=len(seen), leaves=leaves, max_steps=max_steps)


def run_checks():
    if not 3**368 > 2**583:
        raise ValueError('3 ** 368 > 2 ** 583')
    if not 3**241 < 2**382:
        raise ValueError('3 ** 241 < 2 ** 382')
    margin = certificate('boxed_243_21_32.json')
    records = []
    for m in CV:
        root = m + (243 if m % 2 == 0 else 486)
        for y in (54, 55, 58):
            records.append(construct(root, y))
    result = dict(
        certificate_margin=str(margin),
        log_lower='583/368',
        log_upper='382/241',
        lambda_='31/5',
        alpha='69/50',
        trimmed_lambda='8471/1600',
        boxes=len(records),
        nodes=sum(r['nodes'] for r in records),
        max_steps=max(r['max_steps'] for r in records),
        records=records,
    )
    print(json.dumps({k: v for k, v in result.items() if k != 'records'}))
