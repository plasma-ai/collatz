"""Sparse positive dyadic images under binomials and small products.

Arithmetic is exact in Z[pi], pi^K=2. Enumerate all coprime primitive
source words through K=9, cleared at minimal forcing. Every positive
power-of-two image is decoded, and every admitted target is checked by
all literal rows, the full source residual E, and original rank.
"""

from __future__ import annotations

import json
from collections import Counter
from itertools import combinations_with_replacement
from math import gcd
from pathlib import Path

from .common import canon, carry, comps, literal, need, primitive, rank

HERE = Path(__file__).resolve().parents[1] / 'output'


def mul(a, b):
    K = len(a)
    c = [0] * K
    for i, x in enumerate(a):
        if not x:
            continue
        for j, y in enumerate(b):
            if y:
                c[(i + j) % K] += x * y * (2 if i + j >= K else 1)
    return tuple(c)


def power_sparse(a):
    return all(x > 0 and x & (x - 1) == 0 for x in a)


def form(e):
    K = len(e)
    A = sum(e)
    S = 0
    c = [0] * K
    for i, v in enumerate(e):
        ex = K * S + A * (K - 1 - i)
        c[ex % K] = 1 << (ex // K)
        S += v
    norm = min(x.bit_length() - 1 for x in c)
    return tuple(x >> norm for x in c)


def decode(c, A):
    K = len(c)
    ss = []
    for i in range(K):
        j = A * (K - 1 - i) % K
        h = c[j].bit_length() - 1
        diff = K * h + j - A * (K - 1 - i)
        need(diff % K == 0, 'decoded prefix integer')
        ss.append(diff // K)
    e = tuple(ss[i + 1] - ss[i] for i in range(K - 1)) + (A - ss[-1] + ss[0],)
    if min(e) < 1:
        return None
    need(
        form(e) == tuple(x >> min(z.bit_length() - 1 for z in c) for x in c),
        'power coordinates recompose',
    )
    return e


def multipliers(K):
    fs = []
    for j in range(1, K):
        for s in (-1, 1):
            f = [0] * K
            f[0] = s
            f[j] = 1
            fs.append((f'pi^{j}{s:+d}', tuple(f)))
    fs.append(('(pi-1)^-1', (1,) * K))
    seen = {}
    for name, f in fs:
        seen.setdefault(f, name)
    for (an, a), (bn, b) in combinations_with_replacement(fs, 2):
        seen.setdefault(mul(a, b), an + ' * ' + bn)
    # Monomials are rotation/scaling and have no new sparse content.
    return [(name, f) for f, name in seen.items() if sum(x != 0 for x in f) > 1]


def main():
    stats = Counter()
    hits = []
    families = Counter()
    for K in range(2, 10):
        factors = multipliers(K)
        for A in range(K + 1, 2 * K):
            D = (1 << A) - 3**K
            if D <= 0 or gcd(K, A) > 1:
                continue
            for e in comps(A, K):
                if not primitive(e) or canon(e) != e:
                    continue
                f = form(e)
                b = D // gcd(D, carry(e, 3))
                E = D // gcd(D, b)
                xs = literal(e, 3, b)
                stats['sources'] += 1
                stats['ordinary_sources'] += b == 1
                for name, gamma in factors:
                    stats['products'] += 1
                    g = mul(gamma, f)
                    if not power_sparse(g):
                        continue
                    stats['positive_power_images'] += 1
                    v = decode(g, A)
                    families[name] += 1
                    hit = dict(e=e, b=b, E=E, f=f, gamma=gamma, name=name, g=g, v=v)
                    if v is not None:
                        stats['word_images'] += 1
                        ys = literal(v, 3, b)
                        need(ys is not None, 'ideal preserves full integrality')
                        need(carry(v, 3) % E == 0, 'full E, not first-order')
                        hit.update(
                            xs=xs,
                            ys=ys,
                            source_rank=rank(e, xs),
                            target_rank=rank(v, ys),
                        )
                        hit['lower'] = rank(v, ys) < rank(e, xs)
                        hit['new'] = canon(v) != e
                        stats['new_words'] += hit['new']
                        stats['rank_decreases'] += hit['lower']
                        stats['E>1_word_images'] += E > 1
                    if len(hits) < 100:
                        hits.append(hit)
        print('K', K, dict(stats), flush=True)
    (HERE / 'dyadic.json').write_text(
        json.dumps(dict(stats=stats, families=families, hits=hits), indent=1) + '\n'
    )
    print('FINAL', dict(stats), 'families', dict(families), flush=True)


if __name__ == '__main__':
    main()
