"""Source-dependent tests of two proposed ways to attack the deficit bound."""

from __future__ import annotations

import json

from flint import fmpq_mat

from .exact import require
from .field_descent import ONE, ZERO, monomial, mul
from .weighted_source import PI, E


def stabilizer():
    # W=V^perp under the nondegenerate pairing pi(xy).
    W = [monomial(e) - PI[e] * ONE for e in E[1:]]

    def residual(f):
        return f - sum((f[e] * w for e, w in zip(E[1:], W)), ZERO)

    cols = []
    for j in range(20):
        cols.append([residual(mul(monomial(j), w))[k] for w in W for k in range(20)])
    mat = fmpq_mat([[col[k] for col in cols] for k in range(100)])
    require(mat.rank() == 19, 'scalar stabilizer has dimension one')
    require(not any(mat[i, 0] for i in range(100)), 'rational scalars preserve W')
    chosen = []
    for i in range(100):
        rows = chosen + [i]
        sub = fmpq_mat([[mat[j, k] for k in range(1, 20)] for j in rows])
        if sub.rank() > len(chosen):
            chosen.append(i)
        if len(chosen) == 19:
            break
    witness = fmpq_mat([[mat[j, k] for k in range(1, 20)] for j in chosen])
    determinant = witness.det()
    require(determinant == 112, 'explicit scalar-stabilizer minor')
    print(
        json.dumps(
            dict(
                test='scalar_stabilizer',
                rank=mat.rank(),
                dimension=20 - mat.rank(),
                field='Q',
                minor_rows=chosen,
                minor_determinant=str(determinant),
            )
        ),
        flush=True,
    )
