"""Bounded carries and all lower-rank words in the declared same-count cells."""

from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import gcd, lcm

from .lap_algebra import literal, matrix, need, odd, period, prefixes


def compositions(A, K):
    for cuts in combinations(range(1, A), K - 1):
        bounds = (0,) + cuts + (A,)
        yield tuple(bounds[i + 1] - bounds[i] for i in range(K))


def carries(K):
    def dfs(j, used, c):
        if j == K:
            yield tuple(c)
            return
        for z in range(3):
            bit = 1 << ((j - z) % K)
            if not used & bit:
                c.append(z)
                yield from dfs(j + 1, used | bit, c)
                c.pop()

    return list(dfs(0, 0, []))


def search(name, w, m, b, short_only):
    K, A = len(w), sum(w)
    D = 2**A - m**K
    X = literal(w, m, b)
    q = X[0].denominator
    inverse = matrix(w).inv()
    den = lcm(*(int(x.q) for x in inverse))
    nums = [[int(inverse[j, t] * den) for t in range(K)] for j in range(K)]
    dodd = odd(den)
    outside = dodd
    while (g := gcd(outside, abs(D))) > 1:
        outside //= g
    dpart = dodd // outside
    cs = carries(K)
    result = dict(
        name=name,
        K=K,
        A=A,
        D=D,
        source_q=q,
        carries=len(cs),
        same_count_target_scope='primitive <= K/2'
        if short_only
        else 'all strictly lower original rank',
        inverse_odd_denominator=dodd,
        inverse_D_part=dpart,
        inverse_outside_D_part=outside,
    )
    counts = Counter()
    examples = {}
    words = 0
    cond_words = 0
    for k in range(2, K + 1):
        if K % k or A * k % K or (short_only and 2 * k > K):
            continue
        for primitive in compositions(A * k // K, k):
            if period(primitive) != k:
                continue
            v = primitive * (K // k)
            Y = literal(v, m, b)
            if min(Y) <= 0 or (k, max(Y)) >= (K, max(X)):
                continue
            words += 1
            conductor = q % Y[0].denominator == 0
            cond_words += conductor
            H = prefixes(v)
            shift = max(0, -min(H(j - z) for j in range(K) for z in range(3)))
            table = [
                [m**z * 2 ** (H(j - z) + shift) for z in range(3)] for j in range(K)
            ]
            for c in cs:
                U = [table[j][c[j]] for j in range(K)]
                Bn = [sum(a * u for a, u in zip(row, U)) for row in nums]
                bg = gcd(*Bn)
                cone = min(Bn) >= 0
                dlocal = bg % dpart == 0
                other = bg % outside == 0
                dyadic = bg % dodd == 0
                need(dyadic == (dlocal and other), 'all odd denominator split')
                if dyadic:
                    need(conductor, 'dyadic convolution must inherit conductor')
                key = f'cone={cone},Dlocal={dlocal},other={other},conductor={conductor}'
                counts[key] += 1
                if key not in examples:
                    examples[key] = dict(
                        target=list(primitive),
                        carries=list(c),
                        target_q=Y[0].denominator,
                        min_coefficient=str(Q(min(Bn), den * 2**shift)),
                        bad_coefficient=gcd(dodd // gcd(dodd, bg), abs(D)),
                    )
    result.update(
        target_words=words,
        conductor_compatible_words=cond_words,
        pairs=sum(counts.values()),
        counts=dict(counts),
        examples=examples,
    )
    print(json.dumps(result), flush=True)
    return result


def run():
    rows = [
        ('retained', (1,) * 12 + (2, 3, 7), 3, 1, True),
        ('minus5', (1, 2), 3, -1, False),
        ('minus17', (1, 1, 1, 2, 1, 1, 4), 3, -1, False),
        ('five13', (1, 1, 5), 5, 1, False),
        ('five17', (1, 3, 3), 5, 1, False),
        ('five1', (1, 4), 5, 1, False),
        ('offset59', (1, 2, 1, 2, 1, 3), 3, 59, False),
    ]
    ans = [search(*r) for r in rows]
    return ans
