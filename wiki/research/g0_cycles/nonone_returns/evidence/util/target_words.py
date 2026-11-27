"""Exact fixed-count targets modulo the entire source cancellation divisor.
Enumerates by number of non-one exponents, up to cyclic rotation.
"""

from __future__ import annotations

from .closed_arithmetic import rho
from .extension_support import require


def comps(N, k, lower=0):
    if k == 1:
        if N >= lower:
            yield (N,)
    else:
        for a in range(lower, N - lower * (k - 1) + 1):
            for tail in comps(N - a, k - 1, lower):
                yield ((a,) + tail)


def search(K, A, g, maxb):
    B = A - K
    pow3 = [pow(3, i, g) for i in range(K + 1)]
    pow2 = [pow(2, i, g) for i in range(A + 1)]
    checked = []
    for b in range(1, min(maxb, B, K) + 1):
        N = 0
        hit = None
        incs = list(comps(B, b, 1))
        for gap in comps(K - b, b):
            lens = tuple((a + 1 for a in gap))
            forces = [(pow3[l] - pow2[l]) % g for l in lens]
            for inc in incs:
                E = 0
                r = 0
                for l, d, z in zip(lens, inc, forces):
                    r = (pow3[l] * r + pow2[E] * z) % g
                    E += l + d
                N += 1
                if r == 0:
                    v = []
                    for a, d in zip(gap, inc):
                        v.extend([1] * a + [d + 1])
                    require(
                        len(v) == K and sum(v) == A and (rho(v) % g == 0),
                        'len(v) == K and sum(v) == A and (rho(v) % g == 0)',
                    )
                    hit = v
                    break
            if hit is not None:
                break
        checked.append([b, N, hit is not None])
        if hit is not None:
            return (hit, checked)
    return (None, checked)
