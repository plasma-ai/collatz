"""Backward coefficient descent and its positive-size bound on actual sources."""

import json
from fractions import Fraction as Q

from residual_helpers import EV, least_odd, require, source, vals


def run():
    w = json.loads((EV / 'assets/mountain_word.json').read_text())['word']
    D, ns, labels = source(w)
    K = len(w)
    N0 = ns[labels.index('q970')] - ns[11] + ns[968]
    k = 1
    while w[(970 + k - 1) % K] == 1:
        k += 1
    v, c = {970: 1, 11: -(1 << k), 968: 1 << k}, 1
    F0, scale = Q((1 << k) * N0, D), Q(1)
    ratios = []
    depths = []
    for step in range(5):
        N = sum(co * ns[i] for i, co in v.items()) + c * D
        F = Q(N, D)
        require(F == F0 * scale, 'backward descent exact affine image')
        a, b, _ = vals(N)
        S = sum(abs(co) * ns[i] for i, co in v.items()) + abs(c) * D
        ratios.append(Q(S, D * (1 << a) * 3**b))
        depths.append(b)
        E = max(w[(i - 1) % K] for i in v)
        nv, C = {}, (1 << E) * c
        for i, co in v.items():
            j = (i - 1) % K
            nv[j] = co * (1 << (E - w[j]))
            C += nv[j]
        if C % 3:
            break
        v, c = nv, C // 3
        scale *= Q(1 << E, 3)
    require(depths == [3, 2, 1, 0], 'exact descent depth from coefficients')
    require(
        all(a >= b for a, b in zip(ratios, ratios[1:])),
        'monotone normalized crude size',
    )
    require(all(r > 1629 for r in ratios), 'crude descent fails to cross one')
    controls = [
        (3, -1, [1, 2]),
        (3, -1, [1, 1, 1, 2, 1, 1, 4]),
        (5, 1, [1, 1, 5]),
        (5, 1, [1, 3, 3]),
        (3, 1, [2]),
        (3, 1, [2, 2, 2]),
    ]
    for p, c, w in controls:
        D, ns, _ = source(w, p, c)
        for b in range(1, 16):
            for n in ns:
                require(
                    abs(least_odd(n, D, p**b)) * D <= n, 'native local realizations'
                )
    D, ns, _ = source([1, 2], 3, -1)
    require(ns[0] == 5 * D and ns[1] == 7 * D, 'negative-offset control source')
    require(Q(4, 3) * (5 - 2) == 7 - 3, 'negative-offset descent identity')
    require(Q(10, 4) > Q(7, 3), 'negative-offset crude monotonicity counterexample')
    print(
        'verified coefficient descent, local realization fixtures and native controls',
        flush=True,
    )
