"""Original-capital budget for new normalized coalescence, p=7/5.

Floating diagnostics of an analytic monotonicity theorem. Every original
source is retained in the capital sum of its current group. The positive
cycle is retained until no further merges are possible, then its later
coalescence injection is identically zero.
"""

import json
import sys
import numpy as np
from window_core import advance

P = 7 / 5
GAMMA = 5 * P / 4 - 1


def run(K):
    x = np.arange(1 << K, 1 << (K + 1), dtype=np.int64)
    u = x + 1
    a = np.ones(len(x))
    while True:
        d = u % 3 == 0
        if not d.any():
            break
        a[d] *= 2
        u[d] //= 3
    b = a / (x.astype(float) + 1) ** 1.25 / x.astype(float) ** 0.25
    c = b.copy()
    total = float(c.sum())
    initial_energy = float((c**P).sum())
    capacity = total**P - initial_energy
    budget = capital_budget = spatial = 0.0
    max_error = 0.0
    rows = []
    for g in range(300):
        if x.max() <= 2:
            break
        y, H, r = advance(x)
        d = r * (x.astype(float) / y.astype(float)) ** 0.25
        if d.max() > 1 + 1e-13:
            raise RuntimeError('positive normalized weight grew')
        before = b * d
        z, inv = np.unique(y, return_inverse=True)
        b1 = np.bincount(inv, weights=before)
        c1 = np.bincount(inv, weights=c)
        dp = b1**P - np.bincount(inv, weights=before**P)
        dc = c1**P - np.bincount(inv, weights=c**P)
        err = max(0, float((-dp).max()), float((dp - dc).max()))
        max_error = max(max_error, err)
        if err > 1e-11 * max(1, total**P):
            raise RuntimeError('monotonicity error')
        dp = np.maximum(dp, 0)
        dc = np.maximum(dc, 0)
        db = float(dp.sum())
        cap = float(dc.sum())
        sp = float(np.dot(z.astype(float) ** GAMMA, dp))
        budget += db
        capital_budget += cap
        spatial += sp
        rows.append(
            dict(
                g=g,
                new_merger_budget=db,
                capital_increment=cap,
                weighted_merger_budget=sp,
                group_count=len(z),
                max_endpoint=int(z.max()),
            )
        )
        x, b, c = z, b1, c1
    else:
        raise RuntimeError('generation guard')
    telescope = float((c**P).sum()) - initial_energy
    if abs(telescope - capital_budget) > 1e-10 * max(1, total**P):
        raise RuntimeError('capital telescope')
    print(
        json.dumps(
            dict(
                K=K,
                normalized_source_mass=total,
                capacity=capacity,
                new_merger_budget=budget,
                capital_budget=capital_budget,
                weighted_merger_budget=spatial,
                crude_spatial_capacity=2.0 ** (K * GAMMA) * total**P,
                max_float_error=max_error,
                rows=rows,
            )
        ),
        flush=True,
    )


if __name__ == '__main__':
    for K in map(int, sys.argv[1].split(',')):
        run(K)
