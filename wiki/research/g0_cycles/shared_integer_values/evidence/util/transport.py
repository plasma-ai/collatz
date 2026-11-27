from math import gcd

from .arithmetic import core


def push(c, word):
    K = len(c)
    d = [0] * K
    for i in range(K):
        d[(i + 1) % K] = (1 << word[i]) * c[i]
    return d


def chain(P, Q, word, relation, steps):
    c = [0] * len(P)
    for i, sign in relation:
        c[i] += sign
    if not (sum(c) == 0 and sum((x * y for x, y in zip(c, P))) == 0):
        raise ValueError(
            'Exact invariant failed: sum(c) == 0 and sum((x * y for x, y in zip(c, P))) == 0'
        )
    b = 0
    out = []
    for t in range(steps):
        raw = sum((x * y for x, y in zip(c, P)))
        if not raw == Q * b:
            raise ValueError('Exact invariant failed: raw == Q * b')
        g = gcd(*c)
        if not (g > 0 and g & g - 1 == 0):
            raise ValueError('Exact invariant failed: g > 0 and g & g - 1 == 0')
        if not b % g == 0:
            raise ValueError('Exact invariant failed: b % g == 0')
        normalized = b // g
        out.append(
            {
                't': t,
                'g': g,
                'sigma': sum(c),
                'b': b,
                'normalized_evaluation': normalized,
                'ratio': None if normalized == 0 else core(normalized),
            }
        )
        b = 3 * b + sum(c)
        c = push(c, word)
    return out
