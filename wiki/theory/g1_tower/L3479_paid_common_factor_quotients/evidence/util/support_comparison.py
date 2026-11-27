"""First test of a one-column support enlargement; exact full pair norms."""

import json
import sys
from .projected_layers import short, lib, layer


def test(n, t, tape, count):
    a, h, W, E = short.source(n, tape, t)
    S = list(range(len(W) - count, len(W)))
    rows = short.matrix(h, W, range(4 * n - t, 5 * n), S)
    B = lib.reduce_paid(lib.kernel(rows), [W[j] for j in S])
    pairs = []
    for v in B:
        u = [0] * len(W)
        for j, x in zip(S, v):
            u[j] = x
        q, p, r = short.pair(n, t, h, W, u)
        pairs.append((q, p, r))
    out = dict(
        n=n,
        t=t,
        tape=tape,
        count=count,
        rank=len(B),
        E=E,
        full_bits=[r['full_norm_bits'] for q, p, r in pairs],
        gain=[E - r['full_norm_bits'] for q, p, r in pairs],
        errors=[r['tail_v2'][0] for q, p, r in pairs],
    )
    if len(B) == 2:
        q0, p0, _ = pairs[0]
        q1, p1, _ = pairs[1]
        lib.ck(
            sum(q0) * sum(p1) - sum(q1) * sum(p0),
            'exact support certificate: sum(q0) * sum(p1) - sum(q1) * sum(p0)',
        )
        out['independent'] = True
        out['exact_euclidean'] = layer(n, t, tape, S)
    return out
