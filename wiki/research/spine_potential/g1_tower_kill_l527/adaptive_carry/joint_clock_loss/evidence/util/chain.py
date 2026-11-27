"""Exact actual-chain utilities for the first test (shortcut 3x+1 map, y=x+1 chart)."""

from checks import require
import math
from itertools import combinations

LOG2_3 = math.log2(3)

def lg(n):
    n = abs(n)
    if n == 0:
        return float('-inf')
    b = n.bit_length()
    if b <= 1000:
        return math.log2(n)
    s = b - 60
    return s + math.log2(n >> s)

def v2(n):
    require(n != 0, "v2 requires a nonzero integer")
    return (n & -n).bit_length() - 1

def v3(n):
    require(n != 0, "v3 requires a nonzero integer")
    c = 0
    while n % 3 == 0:
        n //= 3; c += 1
    return c

def out(n):
    require(n != 0, "outside part requires a nonzero integer")
    n = abs(n)
    n >>= v2(n)
    while n % 3 == 0:
        n //= 3
    return n

def realizer(word):
    """Least x0>=1 whose T-parity word starts with `word` (list of 0/1)."""
    r, v, o = 0, 0, 0   # x0 mod 2^j, T^j(r), odd count so far (v = T^j(r) exactly for r)
    for j, a in enumerate(word):
        if (v & 1) != a:
            r += 1 << j
            v += 3 ** o
        if a:
            v = (3 * v + 1) // 2; o += 1
        else:
            v //= 2
    if r == 0:
        r = 1 << len(word)
    return r

def word_from_blocks(depths, stretches):
    """Anchor runs 1^d_i followed by stretch_i (stretch starts with 0, ends with 0).
    len(stretches)==len(depths); the last stretch closes the last run."""
    w = []
    for d, s in zip(depths, stretches):
        w += [1] * d + list(s)
    return w

def stretch_map(s):
    """y-map of a stretch: y -> (3^o y + A)/2^G."""
    a, b, g = 1, 0, 0
    for ch in s:
        if ch:
            a, b = 3 * a, 3 * b
        else:
            b = b + (1 << g)
        g += 1
    o = sum(s)
    require(a == 3 ** o, 'chain: a == 3 ** o')
    return o, b, g

def chain(depths, stretches, M):
    """Exact chain data for anchors with given depths, stretches (stretch_l between anchor l and l+1),
    initial bank M. Returns dict with per-reset data and the composed terms."""
    k = len(depths) - 1
    require(M > 0 and M % 2 == 1, "positive odd original bank")
    require(len(stretches) == k, "one complete stretch per reset")
    require(all(d >= 1 for d in depths), "positive selected depths")
    require(all(st and st[0] == st[-1] == 0 for st in stretches), "complete stretch endpoints")
    state = (M << depths[0]) - 1
    for bit in word_from_blocks(depths, list(stretches) + [[0]]):
        require((state & 1) == bit, "every prescribed parity letter")
        state = (3 * state + 1) // 2 if bit else state // 2
    banks = [M]
    A, o, G = [], [], []
    for l in range(k):
        ol, Al, Gl = stretch_map(stretches[l])
        A.append(Al); o.append(ol); G.append(Gl)
        num = 3 ** (depths[l] + ol) * banks[-1] + Al
        den = 1 << (Gl + depths[l + 1])
        require(num % den == 0, (l, 'not integral'))
        m = num // den
        require(m % 2 == 1, (l, 'bank even'))
        banks.append(m)
    Dl = [depths[l] + o[l] for l in range(k)]
    Kl = [G[l] + depths[l + 1] for l in range(k)]
    D, K = sum(Dl), sum(Kl)
    alpha = [sum(Dl[l + 1:]) for l in range(k)]
    beta = [sum(Kl[:l]) for l in range(k)]
    terms = [3 ** D * M] + [3 ** alpha[l] * 2 ** beta[l] * A[l] for l in range(k)]
    X = sum(terms)
    require(X == (1 << K) * banks[-1], 'chain: X == (1 << K) * banks[-1]')
    return dict(k=k, D=D, K=K, A=A, o=o, G=G, banks=banks, terms=terms, X=X,
                alpha=alpha, beta=beta, Dl=Dl, Kl=Kl)

def grouping_data(terms, groups):
    """groups: list of lists of term indices (index 0 = bank). Returns primitive budget data."""
    ys = [sum(terms[i] for i in g) for g in groups]
    C = 0
    for y in ys:
        C = math.gcd(C, y)
    prim = [y // C for y in ys]
    Bprim = v2(C) + sum(lg(out(p)) for p in prim)
    Braw = min(v2(y) for y in ys) + sum(lg(out(y)) for y in ys)
    us = [p // out(p) for p in prim]           # S-unit parts of primitive coordinates
    gu = 0
    for u in us:
        gu = math.gcd(gu, u)
    hx = lg(max(us) // gu) if max(us) // gu > 1 else 0.0   # height of the S-unit point
    hc = max(lg(out(p)) for p in prim)          # coefficient (moving-target) height
    hy = lg(max(prim))                           # height of the primitive point
    return dict(Bprim=Bprim, Braw=Braw, outC=out(C), hx=hx, hc=hc, hy=hy)

def best_consecutive(terms, K, r):
    n = len(terms)
    best = None
    for cuts in combinations(range(1, n), r - 1):
        b = (0,) + cuts + (n,)
        groups = [list(range(b[i], b[i + 1])) for i in range(r)]
        g = grouping_data(terms, groups)
        g['cuts'] = cuts
        g['margin'] = K - g['Bprim']
        if best is None or g['margin'] > best['margin']:
            best = g
    return best

def set_partitions(items, r):
    """All partitions of items into exactly r nonempty blocks."""
    if r == 0:
        if not items:
            yield []
        return
    if len(items) < r:
        return
    first, rest = items[0], items[1:]
    for p in set_partitions(rest, r - 1):
        yield [[first]] + p
    for p in set_partitions(rest, r):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]

def best_any(terms, K, r):
    best = None
    for groups in set_partitions(list(range(len(terms))), r):
        g = grouping_data(terms, groups)
        g['groups'] = groups
        g['margin'] = K - g['Bprim']
        if best is None or g['margin'] > best['margin']:
            best = g
    return best
