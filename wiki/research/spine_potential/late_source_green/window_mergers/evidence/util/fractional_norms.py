"""Fractional coalescence norms for actual original-price generation laws.

The source band is complete, all integer trajectories are exact, and finite
cycle tails are included. Output norms and sums are floating diagnostics.
"""

import json
import sys
import numpy as np
from window_core import advance

PS = (1.25, 4 / 3, 1.4, 1.5, 2.0)


def norms(x, w):
    ux, inv = np.unique(x, return_inverse=True)
    ww = np.bincount(inv, weights=w)
    H = np.array([int(y).bit_length() - 1 for y in ux])
    vals = {p: 0.0 for p in PS}
    for h in np.unique(H):
        a = ww[H == h]
        for p in PS:
            vals[p] += 2.0 ** (h * (1 - 1 / p)) * float((a**p).sum()) ** (1 / p)
    return ux, ww, vals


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
    w = a / (x.astype(float) + 1) ** 1.25
    sums = {p: 0.0 for p in PS}
    # Carry visits to 1 and 2 separately. Their two-step geometric tails
    # give an upper bound on sum N_p, by the triangle inequality. The
    # nonlinear norm is never passed through a signed cancellation.
    cyc = {1: 0.0, 2: 0.0}
    rows = []
    for g in range(200):
        for y in (1, 2):
            cyc[y] += float(w[x == y].sum())
        keep = x > 2
        x, w = x[keep], w[keep]
        if not len(x):
            break
        x, w, ns = norms(x, w)
        for p in PS:
            sums[p] += ns[p]
        rows.append(dict(g=g, l1=float(w.sum()), norms=ns))
        y, H, r = advance(x)
        x, w = y, w * r
    else:
        raise RuntimeError('generation guard')
    d = (3 / 4) ** 0.25
    for p in PS:
        wp = 2 ** (1 - 1 / p)
        # Delta_y has N_p weight 2^(h(y)(1-1/p)).
        sums[p] += cyc[1] * (1 + 1.5**0.25 * wp) / (1 - d)
        sums[p] += cyc[2] * (wp + 0.5**0.25) / (1 - d)
    print(
        json.dumps(dict(K=K, summed_norm_upper=sums, core_entry=cyc, rows=rows)),
        flush=True,
    )


if __name__ == '__main__':
    for K in map(int, sys.argv[1].split(',')):
        run(K)
