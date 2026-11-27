"""Finite first test: annular content versus unrestricted zero-sum content."""

from math import gcd
from .cross_block import need, strip


def compositions(n, k):
    if k == 1:
        yield (n,)
    else:
        for a in range(1, n - k + 2):
            for tail in compositions(n - a, k - 1):
                yield (a, *tail)


def orbit(w):
    E, K = (sum(w), len(w))
    D = 2**E - 3**K
    n, den = (0, 1)
    for a in w:
        n = 3 * n + den
        den *= 2**a
    g = gcd(n, D)
    n, d = (n // g, D // g)
    ns = []
    for a in w:
        ns.append(n)
        z = 3 * n + d
        need(z % 2**a == 0 and z // 2**a % 2 == 1, 'literal exponent')
        n = z // 2**a
    need(n == ns[0], 'exact rational closure')
    return (d, ns)


def inspect(w):
    d, ns = orbit(w)
    if min(ns) <= d or len(set(ns)) != len(ns):
        return None
    H = max(((n // d).bit_length() - 1 for n in ns))
    ls = [1 << H - ((n // d).bit_length() - 1) for n in ns]
    odd = strip(gcd(*(n - ns[0] for n in ns)))
    if len(set(ls)) == 1:
        ann = odd
    else:
        need(1 in ls and 2 in ls, 'literal heights contain adjacent anchors')
        p, q = (ls.index(1), ls.index(2))
        vals = [
            (2 - ls[k]) * ns[p] + 2 * (ls[k] - 1) * ns[q] - ls[k] * ns[k]
            for k in range(len(w))
            if k not in (p, q)
        ]
        ann = strip(gcd(*vals))
    need(ann % odd == 0, 'annular values form a subideal of zero-sum values')
    return {
        'word': list(w),
        'denominator': d,
        'numerators': ns,
        'heights': ls,
        'odd_content': odd,
        'annular_content': ann,
    }


def run():
    count = 0
    different = []
    immune = []
    for K in range(2, 10):
        for E in range(K + 1, 2 * K):
            if 2**E <= 3**K:
                continue
            for w in compositions(E, K):
                if w != min((w[i:] + w[:i] for i in range(K))):
                    continue
                rec = inspect(w)
                if rec is None:
                    continue
                count += 1
                if rec['annular_content'] != rec['odd_content']:
                    different.append(rec)
                if rec['annular_content'] >= rec['denominator']:
                    immune.append(rec)
    return {'cycles_checked': count, 'different': different, 'annular_immune': immune}
