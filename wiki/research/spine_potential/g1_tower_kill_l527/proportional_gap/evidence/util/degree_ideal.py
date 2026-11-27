"""Price the degree-filtered residual ideal on the actual ten-stage grid."""

from __future__ import annotations

import json
import math

from flint import fmpq, fmpz_mat

from util.asymmetric_windows import (
    ONE,
    ZERO,
    coords,
    inv,
    monomial,
    mul,
    power,
    require,
    vp_int,
)
from util.covolume_dual import logq
from util.mixed_congruences import short_U
from util.rational_grid import evaluate
from util.three_grid import degree, det3, residual_ideal, subtract, times_linear


def ideal_det(ds):
    rows = [coords(mul(monomial(e), v)) for v in ds if v for e in range(20)]
    den = math.lcm(*(int(c.q) for row in rows for c in row))
    H = fmpz_mat([[int(c * den) for c in row] for row in rows]).hnf()
    return fmpq(math.prod(abs(int(H[i, i])) for i in range(20)), den**20)


def run(a, h=6):
    r = h - h // 6
    q = monomial(26, a)
    z = monomial(295, a**11)
    beta = ONE * fmpq(a, 2)
    E = [[[ONE if i == j else ZERO] for j in range(3)] for i in range(3)]
    records = []
    for k in range(1 - r, r + 1):
        degrees = [degree(row) for row in E]
        leading = [
            [P[d] if d < len(P) else ZERO for P in row] for d, row in zip(degrees, E)
        ]
        require(det3(leading) != ZERO, 'independent leading rows: predictable degree')
        char = ONE if k % 2 == 0 else mul(monomial(3), power(q, (k - 1) // 2))
        c = mul(power(beta, 2 * k - 12), char)
        U = short_U(k, q, z, beta, c)
        x = power(q, -k)
        v = [-U, -c, ONE]
        ds = [sum((mul(evaluate(P, x), b) for P, b in zip(row, v)), ZERO) for row in E]
        live = [i for i in range(3) if ds[i]]
        md = min(degrees[i] for i in live)
        low = [ds[i] for i in live if degrees[i] == md]
        idx = ideal_det(low) / ideal_det(ds)
        require(idx.q == 1 and idx >= 1, 'exact degree-filtered residual ideal index')
        away = int(idx)
        for p in (2, a):
            away //= p ** vp_int(away, p)
        losses, _, _ = residual_ideal(ds, a)
        pivot = min(live, key=lambda i: (degrees[i], losses[i], i))
        records.append(
            dict(
                k=k,
                degrees=degrees,
                minimum_degree=md,
                low_generators=sum(degrees[i] == md for i in live),
                index=str(idx),
                away_index=str(away),
                index_log=logq(idx),
                away_index_log=logq(fmpq(away)),
                two_order=vp_int(int(idx), 2),
                a_order=vp_int(int(idx), a),
            )
        )
        for i in range(3):
            if i != pivot and ds[i]:
                c = mul(ds[i], inv(ds[pivot]))
                E[i] = [subtract(P, Q, c) for P, Q in zip(E[i], E[pivot])]
        E[pivot] = [times_linear(P, x) for P in E[pivot]]
    result = dict(
        a=a,
        h=h,
        proper_stages=sum(r['index'] != '1' for r in records),
        max_index_log=max(r['index_log'] for r in records),
        records=records,
    )
    print(json.dumps({k: v for k, v in result.items() if k != 'records'}), flush=True)
    return result
