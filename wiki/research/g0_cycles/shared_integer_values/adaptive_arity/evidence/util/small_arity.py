"""Exact all-rank arity-two sums and all signed arity-three tests.

Three odd values have an odd signed sum, so only the 3-valuation matters.
No floating arithmetic or capped valuation is used.
"""

import numpy as np

from .common import core, require
from .four_value import levels


def verify(N, D):
    K = len(N)
    require(all(n > D and n % 2 and n % 3 for n in N), "single-value premise failed")
    order = sorted(range(K), key=N.__getitem__)
    checked = 0

    def check(inds, signs):
        nonlocal checked
        checked += 1
        x = sum(N[i] * s for i, s in zip(inds, signs))
        if x and core(x) < D:
            raise ValueError(f"small-arity detector: {inds}, {signs}")
        return False

    T = 1 << 50
    low = [i for i in order if N[i] < T * D]
    for u, i in enumerate(low):
        for j in low[u:]:
            if N[i] + N[j] >= T * D:
                break
            if check((i, j), (1, 1)):
                return
    for M in levels(T):
        groups = {}
        for i, x in enumerate(N):
            groups.setdefault(x % M, []).append(i)
        for i, x in enumerate(N):
            for j in groups.get((-x) % M, []):
                if j >= i and check((i, j), (1, 1)):
                    return
    print("PASS all-rank positive pair sums; exact candidates", checked, flush=True)
    # All nonzero odd combinations have v2=0. One modulus covers v3>=28.
    T = 3**28
    q = np.array([x // (D * T) for x in N], dtype=np.int64)
    require(max(map(int, q)) * 3 < 2**63, "triple key overflow")
    oi = np.argsort(q)
    sorted_q = q[oi]
    for i in range(K):
        pairq = q[i] + q[i:]
        left = np.searchsorted(sorted_q, pairq - 1, side="left")
        right = np.searchsorted(sorted_q, pairq + 2, side="right")
        for h in np.nonzero(left < right)[0]:
            j = i + int(h)
            for k in oi[left[h] : right[h]]:
                if k == i or k == j:
                    continue
                if check((i, j, int(k)), (1, 1, -1)):
                    return
    print("PASS real-close signed triples; exact candidates", checked, flush=True)
    low = [i for i in order if N[i] < T * D]
    for u, i in enumerate(low):
        for v in range(u, len(low)):
            j = low[v]
            for k in low[v:]:
                if N[i] + N[j] + N[k] >= T * D:
                    break
                if check((i, j, k), (1, 1, 1)):
                    return
    r = np.array([x % T for x in N], dtype=np.int64)
    for sign in [-1, 1]:
        targets = (-sign * r) % T
        oi = np.argsort(targets)
        sorted_r = targets[oi]
        for i in range(K):
            pairr = (r[i] + r[i:]) % T
            left = np.searchsorted(sorted_r, pairr, side="left")
            right = np.searchsorted(sorted_r, pairr, side="right")
            for h in np.nonzero(left < right)[0]:
                j = i + int(h)
                for k in oi[left[h] : right[h]]:
                    if check((i, j, int(k)), (1, 1, sign)):
                        return
        print(
            "PASS residue triples with final sign",
            sign,
            "exact candidates",
            checked,
            flush=True,
        )
    print("PASS all-rank signed arity <=3", flush=True)
