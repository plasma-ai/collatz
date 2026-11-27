"""Normalized vanishing-polynomial right inverse: exact rational field tests."""

from __future__ import annotations

import json
import math

from flint import fmpq

from util.asymmetric_windows import (
    ONE,
    ZERO,
    coords,
    inv,
    monomial,
    mul,
    power,
    require,
)
from util.covolume_dual import logq
from util.rational_grid import evaluate
from util.three_grid import times_linear


def run():
    out = []
    for a in (3, 5):
        q = monomial(26, a)
        beta = ONE * fmpq(a, 2)
        for r in (2, 5, 10):
            xs = [power(q, -k) for k in range(1 - r, r + 1)]
            P = [ONE]
            for x in xs:
                P = times_linear(P, x)
            at = evaluate(P, beta)
            require(bool(at), 'evaluation point is outside the complete grid')
            Q = [mul(c, inv(at)) for c in P]
            require(evaluate(Q, beta) == ONE, 'normalized evaluation is exactly one')
            require(
                all(evaluate(Q, x) == ZERO for x in xs),
                'every homogeneous graph node is killed',
            )
            norm = sum((abs(c) for z in Q for c in coords(z)), fmpq(0))
            out.append(
                dict(
                    a=a,
                    r=r,
                    degree=2 * r,
                    coefficient_one_norm=str(norm),
                    log_coefficient_one_norm=logq(norm),
                    log_compensated_norm=logq(norm) + (r - 1) * math.log2(a / 2),
                )
            )
    print(
        json.dumps(
            [
                {k: v for k, v in row.items() if k != 'coefficient_one_norm'}
                for row in out
            ]
        ),
        flush=True,
    )
    return out
