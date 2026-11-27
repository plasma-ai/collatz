"""Test the root-pair and immediate-merge p-energy bounds, p=7/5.

Exact integer paths and original weights, floating norms. The original-source
cutoff is one full dyadic band. Cycle tails are paid using a positive l1
majorant after arrival, not discarded. This is an arithmetic supplier test.
"""

import json
import sys
import numpy as np
from window_core import advance

P = 1.4
B = P - 1
Q = P / (P - 1)
THETA = 1 / Q


def band_norms(y, e):
    H = np.array([int(z).bit_length() - 1 for z in y])
    return sum(
        2.0 ** (h * THETA) * float(e[H == h].sum()) ** (1 / P) for h in np.unique(H)
    )


def run(K):
    m = np.arange(1 << K, 1 << (K + 1), dtype=np.int64)
    x = m.copy()
    u = m + 1
    a = np.ones(len(m))
    while True:
        d = u % 3 == 0
        if not d.any():
            break
        a[d] *= 2
        u[d] //= 3
    w = a / (m.astype(float) + 1) ** 1.25
    actual = pair = local = 0.0
    core1 = core2 = 0.0
    rows = []
    for g in range(300):
        core1 += float(w[x == 1].sum())
        core2 += float(w[x == 2].sum())
        keep = x > 2
        x, w = x[keep], w[keep]
        if not len(x):
            break
        y, inv = np.unique(x, return_inverse=True)
        mu = np.bincount(inv, weights=w)
        eta = np.bincount(inv, weights=w**B)
        ac = band_norms(y, mu**P)
        pa = band_norms(y, mu * eta)
        actual += ac
        pair += pa
        # A separate local-merge bound: first coalesce the current law,
        # then pair only distinct current inputs in the NEXT incoming row.
        z, hh, rr = advance(y)
        oz, iv = np.unique(z, return_inverse=True)
        b = mu * rr
        b1 = np.bincount(iv, weights=b)
        bb = np.bincount(iv, weights=b**B)
        lp = band_norms(oz, b1 * bb)
        nx = band_norms(oz, b1**P)
        local += lp
        rows.append(
            dict(
                g=g,
                actual=ac,
                root_pair=pa,
                pair_ratio=pa / ac,
                next_actual=nx,
                next_local_pair=lp,
                local_ratio=lp / nx,
                max_merge=int(np.bincount(iv).max()),
                original_remaining=len(x),
                distinct_current=len(y),
            )
        )
        # Keep individual original sources for the root-pair calculation.
        xnext, hh, rr = advance(x)
        x, w = xnext, w * rr
    else:
        raise RuntimeError('generation guard')
    cyc = (core1 * (1 + 1.5**0.25 * 2**THETA) + core2 * (2**THETA + 0.5**0.25)) / (
        1 - (3 / 4) ** 0.25
    )
    print(
        json.dumps(
            dict(
                K=K,
                actual_with_cycle=actual + cyc,
                root_pair_with_cycle=pair + cyc,
                summed_local_next=local,
                cycle_bound=cyc,
                rows=rows,
            )
        ),
        flush=True,
    )


if __name__ == '__main__':
    for K in map(int, sys.argv[1].split(',')):
        run(K)
