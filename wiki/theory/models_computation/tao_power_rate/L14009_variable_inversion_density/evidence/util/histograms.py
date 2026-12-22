"""Certify the finite four-bit inequalities in the smooth profile argument."""

from __future__ import annotations

from functools import cache
from itertools import combinations
from math import comb


def shapes():
    # cost[t] is the unique number of ordered marks reaching t modulo 16.
    cost = [None] * 16
    for k in range(5):
        for slots in combinations(range(4), k):
            t = sum(pow(3, -j, 16) * 2**b for j, b in enumerate(slots)) % 16
            if not (cost[t] is None):
                raise ArithmeticError('cost[t] is None')
            cost[t] = k
    if not (cost == [0, 1, 1, 4, 1, 3, 3, 2, 1, 2, 2, 3, 2, 2, 2, 3]):
        raise ArithmeticError(
            'cost == [0, 1, 1, 4, 1, 3, 3, 2, 1, 2, 2, 3, 2, 2, 2, 3]'
        )
    # Translate the input maximum to index zero, with height 4.
    outputs = {tuple(4 - c for c in cost)}
    for i in range(1, 16):
        additions = set()
        for e in outputs:
            for h in range(1, 5):
                additions.add(
                    tuple(max(e[j], h - cost[(j - i) % 16]) for j in range(16))
                )
        outputs.update(additions)
    result = set()
    for e in outputs:
        x = tuple(min(e[j] + cost[(j - i) % 16] for j in range(16)) for i in range(16))
        if not (max(x) == 4):
            raise ArithmeticError('max(x) == 4')
        result.add(
            (tuple(x.count(j) for j in range(5)), tuple(e.count(j) for j in range(5)))
        )
    return len(outputs), sorted(result)


def nonnegative(b, depth=0):
    # Bernstein coefficients of a polynomial on [0,1], with common scale.
    if min(b) >= 0:
        return True
    if min(b[0], b[-1]) < 0 or depth == 16:
        return False
    left, right = [b[0]], [b[-1]]
    while len(b) > 1:
        b = [x + y for x, y in zip(b, b[1:])]
        left.append(b[0])
        right.append(b[-1])
    left = [x << (8 - j) for j, x in enumerate(left)]
    right = [x << (8 - j) for j, x in enumerate(right)]
    return nonnegative(left, depth + 1) and nonnegative(right[::-1], depth + 1)


@cache
def variance(a):
    # Check 7 A(z)^2 - 10 sum_{i<j} a_i a_j (i-j)^2 z^(i+j) >= 0.
    c = [0] * 9
    for i in range(5):
        for j in range(5):
            c[i + j] += (7 - 5 * (i - j) ** 2) * a[i] * a[j]
    # z=t/(1-t), multiply by (1-t)^8, common Bernstein scale 280.
    return nonnegative([x * (280 // comb(8, k)) for k, x in enumerate(c)])


def dominates(a, b):
    # Compare sum_i (a_i-b_i) P(t+i) for every interval mass vector
    # whose successive ratios are in [1/2,2]. Minimize from right to left.
    delta = [u - v for u, v in zip(a, b)]
    score = 0
    for k in range(4, 0, -1):
        score = min(4 * score, score) + (sum(delta[k:]) << (4 - k))
    return score >= 0


def witness(x, e):
    a = tuple(4 * j for j in x)
    b = tuple(4 * j for j in e)
    for c in (a, b):
        if variance(c) and dominates(c, a) and dominates(b, c):
            return c
    # The bounds in this search only restrict the witnesses we try.
    for h0 in range(9):
        for h1 in range(17):
            for h2 in range(65 - h0 - h1):
                for h3 in range(65 - h0 - h1 - h2):
                    c = (h0, h1, h2, h3, 64 - h0 - h1 - h2 - h3)
                    if dominates(c, a) and dominates(b, c) and variance(c):
                        return c
    raise ValueError((x, e))


if __name__ == '__main__':
    n, pairs = shapes()
    print('Output vectors', n, 'histogram pairs', len(pairs), flush=True)
    if not (n == 58662 and len(pairs) == 155):
        raise ArithmeticError('n == 58662 and len(pairs) == 155')
    for x, e in pairs:
        c = witness(x, e)
        if not (len(c) == 5 and min(c) >= 0 and sum(c) == 64):
            raise ArithmeticError('len(c) == 5 and min(c) >= 0 and sum(c) == 64')
        if not (dominates(c, [4 * j for j in x]) and dominates([4 * j for j in e], c)):
            raise ArithmeticError(
                'dominates(c, [4*j for j in x]) and dominates([4*j for j in e], c)'
            )
        if not (variance(c)):
            raise ArithmeticError('variance(c)')
    print('All histogram comparisons certified')
