"""First test: is equal-clock large-factor cancellation repetition-only?"""

from __future__ import annotations

import json
from pathlib import Path

from cyclotomic import compositions, numerator

OUT = Path(__file__).resolve().parent.parent / 'output'

cases = [
    (3, 1, 4, 8, 1),
    (3, 1, 8, 13, 1),
    (9, 1, 5, 16, 1),
    (9, 1, 8, 26, 1),
    (27, 1, 5, 24, 1),
    (81, 1, 2, 13, 1),
    (243, 1, 2, 16, 1),
    (729, 1, 2, 20, 1),
    (5, 1, 6, 14, 1),
    (3, -1, 6, 9, 1),
]
results = []
for Q, s, u, n, h in cases:
    R, V = (1 << n, Q**u)
    clock = V < R <= (Q + 1) ** u if s == 1 else (Q - 1) ** u <= R < V
    classes = {}
    total = 0
    pairs = 0
    samples = []
    close = 0
    for w in compositions(n, u, h):
        S = numerator(Q, w)
        residue = S % (R + V)
        total += 1
        prior = classes.get(residue, [])
        for old, So in prior:
            pairs += 1
            if len(samples) < 2:
                samples.append(
                    dict(A=old, B=w, SA=So, SB=S, quotient=(S - So) // (R + V))
                )
            Sab = V * So + R * S
            if s * (R * R - V * V) > 0 and Sab % abs(R * R - V * V) == 0:
                close += 1
        prior.append((w, S))
        classes[residue] = prior
    row = dict(
        Q=Q,
        s=s,
        u=u,
        n=n,
        h=h,
        clock=clock,
        seeds=total,
        factor=R + V,
        unordered_distinct_collisions=pairs,
        random_estimate=total * (total - 1) / (2 * (R + V)),
        closures=close,
        samples=samples,
    )
    results.append(row)
    print(json.dumps(row), flush=True)
(OUT / 'factor_collisions.json').write_text(json.dumps(results, indent=2) + '\n')
