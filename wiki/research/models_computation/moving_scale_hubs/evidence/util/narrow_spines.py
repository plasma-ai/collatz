"""Exact adversarial inverse components for the proposed tree-minimum bound.
Every inverse edge is checked with its ordinary-step peak, not just odd endpoints.
Only one finite component is enumerated, with every omitted edge excluded.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction

from util.graph import step
from util.pairs import odd_path


def make_word(turns):
    x = Fraction(4, 5)
    xs = [x]
    word = []
    nturn = 0
    while nturn < turns:
        if x >= Fraction(3, 16):
            x *= Fraction(2, 3)
            word.append(1)
            xs.append(x)
        else:
            x *= Fraction(8, 3)
            word.append(3)
            xs.append(x)
            x *= Fraction(4, 3)
            word.append(2)
            xs.append(x)
            nturn += 1
    word.append(1)
    xs.append(xs[-1] * Fraction(2, 3))
    return (word, xs)


def construct(turns):
    word, xs = make_word(turns)
    S, b = (0, 0)
    for i, e in enumerate(word):
        S += e
        b = (1 << e) * b + 3**i
    mod = 3 ** (len(word) + 1)
    residue = b * pow(1 << S, -1, mod) % mod
    if residue % 2 == 0:
        residue += mod
    modulus = 2 * mod
    K = mod.bit_length() + 16
    while True:
        H = 1 << K
        v0 = residue + (4 * H // 5 - residue) // modulus * modulus
        spine = [v0]
        okay = 0 < v0 < H and (3 * v0 + 1) // 2 >= H
        for e in word:
            v = spine[-1]
            okay &= ((1 << e) * v - 1) % 3 == 0
            u = ((1 << e) * v - 1) // 3
            okay &= u > 0 and u % 2 == 1 and ((1 << e - 1) * v < H)
            spine.append(u)
        okay &= spine[-1] % 3 == 0
        if okay:
            expected = set(spine)
            for v in spine[:-1]:
                if v % 3 == 0:
                    okay = False
                    break
                e = 1 if v % 3 == 2 else 2
                while (1 << e - 1) * v < H:
                    u = ((1 << e) * v - 1) // 3
                    if u not in expected:
                        if u % 3:
                            okay = False
                            break
                        expected.add(u)
                    e += 2
        if okay:
            break
        K += 8
        if mod.bit_length() + 200 < K:
            raise RuntimeError(('construction did not stabilize', turns))
    return (H, v0, spine, word)


def verify(turns):
    H, root, spine, word = construct(turns)
    A = H // 2
    a = (3 * root + 1) // 2
    vertices, stack = (set(), [root])
    parent = {}
    while stack:
        v = stack.pop()
        if not v not in vertices:
            raise ValueError(('repetition in exiting inverse component', v))
        vertices.add(v)
        if v % 3 == 0:
            continue
        e = 1 if v % 3 == 2 else 2
        while (1 << e - 1) * v < H:
            if not ((1 << e) * v - 1) % 3 == 0:
                raise ValueError('((1 << e) * v - 1) % 3 == 0')
            u = ((1 << e) * v - 1) // 3
            if not (u > 0 and u % 2 and (u < H)):
                raise ValueError('u > 0 and u % 2 and (u < H)')
            parent[u] = v
            stack.append(u)
            e += 2
    if not set(spine) <= vertices:
        raise ValueError('set(spine) <= vertices')
    if not all(v in set(spine) or v % 3 == 0 for v in vertices):
        raise ValueError('all((v in set(spine) or v % 3 == 0 for v in vertices))')
    if not min(vertices) * 16 > H:
        raise ValueError('min(vertices) * 16 > H')
    sources = [n for n in vertices if A <= n < H and n % 4 == 1 and (3 * n + 1 < 2 * H)]
    support = set()
    for n in sources:
        v = n
        seen = set()
        while H // 4 <= v < H:
            if not v not in seen:
                raise ValueError('v not in seen')
            seen.add(v)
            v = step(v, 3, 1)
        if 0 < v < H // 4:
            support.add(v)
    paths = {}
    for y in support:
        p, _, label = odd_path(y, H, 3, 1)
        if not label == a:
            raise ValueError('label == a')
        paths[y] = p
    G = len(support)
    if turns // 4 > G:
        raise ValueError('turn-to-entrance floor fails')
    mu = min(v for p in paths.values() for v in p) if paths else 0
    visit = Counter(v for p in paths.values() for v in p)
    Z = sum(
        (Fraction(2 * h * (G - h), 1 << v.bit_length() - 1) for v, h in visit.items()),
        Fraction(),
    )
    guaranteed = [b for b in spine if 16 * b >= 3 * H and 4 * b < H and (b % 3 == 2)]
    for b in guaranteed:
        n = (8 * b - 1) // 3
        if not (n in sources and b in support):
            raise ValueError('n in sources and b in support')
        if not [step(n, 3, 1), step(4 * b, 3, 1), step(2 * b, 3, 1)] == [
            4 * b,
            2 * b,
            b,
        ]:
            raise ValueError(
                '[step(n, 3, 1), step(4 * b, 3, 1), step(2 * b, 3, 1)] == [4 * b, 2 * b, b]'
            )
    if not (mu * 16 > H if mu else True):
        raise ValueError('mu * 16 > H if mu else True')
    if not H.bit_length() * G**2 >= 4 * Z:
        raise ValueError('4 * Z <= H.bit_length() * G ** 2')
    out = dict(
        turns=turns,
        steps=len(word),
        H_bits=H.bit_length() - 1,
        odd_vertices=len(vertices),
        sterile=sum(v % 3 == 0 for v in vertices),
        sources=len(sources),
        G=G,
        guaranteed=len(guaranteed),
        mu_over_A=str(Fraction(mu, A)),
        TU_ratio=str(Fraction(G * mu, A)),
        Z=str(Z),
        root=str(root),
        exit=str(a),
        H=str(H),
        word=word,
        support=[str(x) for x in sorted(support)],
    )
    return out
