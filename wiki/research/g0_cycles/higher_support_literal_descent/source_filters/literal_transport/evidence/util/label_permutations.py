"""Exact all-label first test of span-seven positive reconstruction."""

from __future__ import annotations

import itertools
import json
from collections import Counter
from fractions import Fraction as Q
from math import gcd, lcm

from .lap_algebra import literal, matrix, need, period, prefixes


def solve(w, v, m=3, b=1):
    K, A = len(w), sum(w)
    S, H = prefixes(w), prefixes(v)
    X, Y = literal(w, m, b), literal(v, m, b)
    inv = matrix(w).inv()
    den = lcm(*(int(z.q) for z in inv))
    rows = [[int(inv[i, j] * den) for j in range(K)] for i in range(K)]
    table = [[m**c * 2 ** (H(j - c) + A) for c in range(K)] for j in range(K)]
    stats = Counter()
    witness = None
    rotations = {w[i:] + w[:i] for i in range(K)}
    for p in itertools.permutations(range(K)):
        cs = tuple((j - p[j]) % K for j in range(K))
        U = [table[j][cs[j]] for j in range(K)]
        stats['permutations'] += 1
        Bn = [sum(z * u for z, u in zip(row, U)) for row in rows]
        if min(Bn) < 0:
            continue
        span = max(cs) - min(cs)
        stats['positive_span_' + str(span)] += 1
        if witness is None or span < witness['span']:
            B = [Q(z, den * 2**A) for z in Bn]
            alpha = sum(bt * Q(m) ** (-t) for t, bt in enumerate(B)) / (Q(U[0], 2**A))
            gamma = Y[-cs[0] % K] - alpha * X[0]
            errors = []

            def sigma(j):
                return j - cs[j % K]

            for j in range(K):
                uj = Q(m) ** cs[j] * Q(2) ** H(sigma(j))
                mass = sum(bt * Q(2) ** S(j - t) for t, bt in enumerate(B))
                need(mass == uj, 'every exact window equation')
                avg = (
                    sum(
                        bt * Q(2) ** S(j - t) * X[(j - t) % K] for t, bt in enumerate(B)
                    )
                    / uj
                )
                E = Q(0)
                # The carry span makes every crossing shorter than K here.
                for i in range(j - K, j + K + 1):
                    term = Q(m) ** (sigma(j) - sigma(i) - 1) * Q(2) ** (
                        H(sigma(i)) - H(sigma(j))
                    )
                    if i > j and sigma(i) < sigma(j):
                        E += term
                    if i < j and sigma(i) > sigma(j):
                        E -= term
                need(Y[sigma(j) % K] == avg + b * E, 'literal crossing identity')
                need(
                    Q(m, 2) ** max(0, span - 1) - 1 >= E if m == 3 else True,
                    'carry-span upper bound',
                )
                errors.append(str(E))
            aa, gg = alpha, gamma
            k = -cs[0] % K
            for j in range(K):
                f = v[(k + j) % K]
                need(aa * X[j] + gg == Y[(k + j) % K], 'actual affine image')
                an = aa * Q(2) ** (w[j] - f)
                gn = (m * gg + b * (1 - aa)) / 2**f
                need(aa * m / 2**f == an * m / 2 ** w[j], 'incident linear coefficient')
                need(
                    (m * gg + b) / 2**f == an * b / 2 ** w[j] + gn, 'incident constant'
                )
                aa, gg = an, gn
            need((aa, gg) == (alpha, gamma), 'entire formal return closes')
            witness = dict(
                source=w,
                target=v,
                carries=cs,
                B=list(map(str, B)),
                span=span,
                coefficient_bad=gcd(lcm(*(z.denominator for z in B)), abs(2**A - m**K)),
                projection_bad=gcd(
                    lcm(alpha.denominator, gamma.denominator), abs(2**A - m**K)
                ),
                alpha=str(alpha),
                gamma=str(gamma),
                source_q=X[0].denominator,
                target_q=Y[0].denominator,
                source_max=str(max(X)),
                target_max=str(max(Y)),
                E=errors,
                is_source_rotation=v in rotations,
                rank_down=(period(v), max(Y)) < (period(w), max(X)),
            )
            need(X[0].denominator % Y[0].denominator == 0, 'actual target conductor')
    ans = dict(source=w, target=v, statistics=dict(stats), witness=witness)
    print(json.dumps(ans), flush=True)
    return ans
