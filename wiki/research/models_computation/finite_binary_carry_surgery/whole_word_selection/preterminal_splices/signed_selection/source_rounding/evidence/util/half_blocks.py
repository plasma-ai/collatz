"""Source-only half-block crossover first test; all choices, exact heights.

No target word is supplied. This is a finite family determined by the full source,
with source-dependent and unbounded block length, not a fixed candidate radius.
"""
from .common import require
from itertools import product
from math import gcd
from .common import cycle, word_of, data, phases

def canonical(w):
    return min((w[i:] + w[:i] for i in range(len(w))))

def crossover_words(B, C, interior=False):
    """Choose each odd position by rank from one of the two parents."""
    p = len(B)
    u = [i for i, b in enumerate(B) if b == '1']
    v = [i for i, b in enumerate(C) if b == '1']
    require(len(u) == len(v), 'len(u) == len(v)')
    choices = [range(min(t), max(t) + 1) if interior else sorted(set(t)) for t in zip(u, v)]
    for pos in product(*choices):
        if any((a >= b for a, b in zip(pos, pos[1:]))):
            continue
        positions = set(pos)
        yield ''.join(('1' if i in positions else '0' for i in range(p)))

def run(d, x, a=3, interior=False):
    c = cycle(x, d, a)
    w = word_of(c)
    p = len(w)
    k = w.count('1')
    if p % 2 or k % 2:
        return dict(d=d, source=x, applicable=False, gcd=gcd(p, k))
    q = 2 ** (p // 2)
    aa = a ** (k // 2)
    D0 = q - aa
    H = q + aa
    pairs = 0
    target_words = set()
    hits = {}
    congruences = []
    for r in range(p):
        rot = w[r:] + w[:r]
        B = rot[:p // 2]
        C = rot[p // 2:]
        if B.count('1') != k // 2:
            continue
        pairs += 1
        SB = data(B, a)[1]
        SC = data(C, a)[1]
        require(d * (SB + SC) % D0 == 0, 'd * (SB + SC) % D0 == 0')
        require(d * (SB - SC) % H == 0, 'd * (SB - SC) % H == 0')
        require(d * (SB + SC) // D0 == c[r] + c[(r + p // 2) % p], 'd * (SB + SC) // D0 == c[r] + c[(r + p // 2) % p]')
        require(d * (SB - SC) // H == c[(r + p // 2) % p] - c[r], 'd * (SB - SC) // H == c[(r + p // 2) % p] - c[r]')
        if gcd(d, D0) == 1:
            require((SB + SC) % D0 == 0, '(SB + SC) % D0 == 0')
        congruences.append((r, SB, SC, (SB + SC) % D0, (SB - SC) % H))
        for W in crossover_words(B, C, interior):
            target_words.add(W)
            A, S, Q = data(W, a)
            require(Q - A == D0, 'Q - A == D0')
            if d * S % D0:
                continue
            labs = phases(W, d, a)
            require(all((t.denominator == 1 for t in labs)), 'all((t.denominator == 1 for t in labs))')
            if min(labs) <= 0 or max(labs) >= max(c):
                continue
            if canonical(W) == canonical('10' * (len(W) // 2)):
                continue
            key = canonical(W)
            if key not in hits:
                hits[key] = dict(W=W, cut=r, parents=(B, C), S=S, minimum=int(min(labs)), maximum=int(max(labs)), labels=[int(t) for t in labs], source_M=max(c), source_D=2 ** p - a ** k)
    print('crossover', dict(d=d, source=x, interior=interior, p=p, k=k, D0=D0, H=H, gcd_offset=gcd(d, D0), gcd_other=gcd(d, H), balanced_cuts=pairs, candidates=len(target_words), hits=len(hits), congruences=congruences[:4]))
    for h in hits.values():
        print(' hit', h)
    return hits

def main():
    h = run(233, 647)
    require(not h, 'endpoint-only crossover fails even on the offset233 calibration')
    h = run(149, 667)
    require(not h, 'not h')
    h = run(233, 647, interior=True)
    require(h, 'test rank-interval arithmetic repair, rather than more source examples')
    h = run(149, 667, interior=True)
    require(not h, 'not h')
    for d, x, a in [(1, 1, 3), (-1, 5, 3), (-1, 17, 3), (1, 13, 5), (1, 17, 5)]:
        print('primitive control', run(d, x, a))
    for d, x, a in [(-1, 5, 3), (-1, 17, 3), (1, 13, 5), (1, 17, 5), (5, 19, 3)]:
        w = word_of(cycle(x, d, a))
        require(set(crossover_words(w, w)) == {w}, 'set(crossover_words(w, w)) == {w}')
    print('identical-half repetition creates no new choices')
