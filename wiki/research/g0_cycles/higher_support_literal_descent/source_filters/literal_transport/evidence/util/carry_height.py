"""Test the span-two maximum bound on full native and rational cells."""

from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction as Q
from math import lcm

from .lap_algebra import literal, matrix, need, prefixes
from .window_search import carries, compositions


def run(name, w, m, b):
    K, A = len(w), sum(w)
    X = literal(w, m, b)
    source_max = max(X)
    S = prefixes(w)
    inv = matrix(w).inv()
    den = lcm(*(int(x.q) for x in inv))
    rows = [[int(inv[j, t] * den) for t in range(K)] for j in range(K)]
    stats = Counter()
    examples = {}
    sources = {w[i:] + w[:i] for i in range(K)}
    for v in compositions(A, K):
        Y = literal(v, m, b)
        H = prefixes(v)
        destmax = max(Y)
        shift = max(0, -min(H(j - c) for j in range(K) for c in range(3)))
        table = [[m**c * 2 ** (H(j - c) + shift) for c in range(3)] for j in range(K)]
        for c in carries(K):
            stats['pairs'] += 1
            U = [table[j][c[j]] for j in range(K)]
            Bn = [sum(x * y for x, y in zip(row, U)) for row in rows]
            if min(Bn) < 0:
                continue
            stats['positive_cone'] += 1
            compatible = X[0].denominator % Y[0].denominator == 0
            ordinary = X[0].denominator == Y[0].denominator == 1
            if b == 1:
                need(destmax <= source_max + Q(1, 2), 'span-two real bound')
                if ordinary:
                    need(destmax <= source_max, 'integer maximum bound')
                    if v not in sources:
                        need(
                            destmax < source_max,
                            'changed ordinary target strict maximum',
                        )
            if compatible:
                stats['conductor_compatible'] += 1
            if ordinary:
                stats['ordinary_pairs'] += 1
            if v not in sources:
                stats['changed_pairs'] += 1
            if ordinary and v not in sources:
                stats['changed_ordinary_pairs'] += 1
            kind = None
            if compatible and destmax > source_max:
                kind = 'conductor_compatible_height_increase'
            elif ordinary and v not in sources:
                kind = 'ordinary_strict_descent'
            if kind and kind not in examples:
                B = [Q(z, den * 2**shift) for z in Bn]
                Uq = [Q(z, 2**shift) for z in U]
                errors = []
                for j in range(K):
                    avg = (
                        sum(B[t] * Q(2) ** S(j - t) * X[(j - t) % K] for t in range(K))
                        / Uq[j]
                    )
                    E = (Y[(j - c[j]) % K] - avg) / b
                    explicit = Q(0)
                    if c[(j + 1) % K] - c[j] == 2:
                        explicit += Q(2) ** (H(j - 1 - c[j]) - H(j - c[j]))
                    if c[j] - c[(j - 1) % K] == 2:
                        explicit -= Q(2) ** (H(j + 1 - c[j]) - H(j - c[j])) / (m * m)
                    need(explicit == E, 'span-two adjacent crossing formula')
                    need(Q(1, 2) >= E, 'positive crossing at most one half')
                    errors.append(str(E))
                examples[kind] = dict(
                    source=w,
                    target=v,
                    m=m,
                    b=b,
                    carries=c,
                    B=list(map(str, B)),
                    E=errors,
                    source_phases=list(map(str, X)),
                    target_phases=list(map(str, Y)),
                    source_max=str(source_max),
                    target_max=str(destmax),
                    source_q=X[0].denominator,
                    target_q=Y[0].denominator,
                )
    ans = dict(name=name, source=w, m=m, b=b, statistics=dict(stats), examples=examples)
    print(json.dumps(ans), flush=True)
    return ans
