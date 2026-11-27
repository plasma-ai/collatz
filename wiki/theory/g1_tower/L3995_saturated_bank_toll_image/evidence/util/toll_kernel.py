"""Exact finite reset fixtures; no infinite integer realizer is asserted."""
import random

def segment(word):
    o = 0
    c = 0
    g = 0
    for w in word:
        if w == 1:
            c = 3 * c + (1 << g)
            o += 1
        g += 1
    return (o, c, g)

def anchors(blocks):
    rows = []
    for i, (d, gap) in enumerate(blocks[:-1]):
        o, c, g = segment([1] * d + gap)
        og, cg, G = segment(gap)
        dn = blocks[i + 1][0]
        A = cg + (1 << G) - 3 ** og
        rows.append(dict(D=d + og, K=G + dn, A=A))
    return rows

def cumulative(rows, bank):
    N = 0
    S = 0
    C = 0
    out = [dict(N=0, S=0, C=0)]
    for r in rows[bank:]:
        C = 3 ** r['D'] * C + (1 << N) * r['A']
        N += r['K']
        S += r['D']
        out.append(dict(N=N, S=S, C=C))
    return out

def tm_blocks(n):
    d = 4
    out = []
    for i in range(n):
        out.append((d, [0]))
        d = d + 1 + (bin(i).count('1') & 1)
    return out

def random_blocks(n, seed):
    rng = random.Random(seed)
    d = 6
    out = []
    for i in range(n):
        dn = d + rng.choice([0, 1, 1, 2])
        G = rng.randint(1, max(1, dn // 2))
        gap = [0] + [rng.randint(0, 1) for _ in range(G - 1)]
        out.append((d, gap))
        d = dn
    return out
