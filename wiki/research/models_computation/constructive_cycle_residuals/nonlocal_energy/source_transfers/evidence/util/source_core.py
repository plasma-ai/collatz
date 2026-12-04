"""Exact source arithmetic for joint energy certificates.

No corpus claims are imported and original conductors are retained.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from tools import Checker
CHECKER = Checker(quiet=True)

def require(ok, detail):
    if not CHECKER.check(str(detail), bool(ok)):
        raise ValueError(detail)

@dataclass(frozen=True)
class Block:
    word: tuple
    k: int
    a: int
    b: int

    @property
    def T(self):
        return 2 ** self.a

    @property
    def Q(self):
        return 3 ** self.k

    @property
    def D(self):
        return self.T - self.Q

    @property
    def fixed(self):
        return F(self.b, self.D)

    @property
    def lam(self):
        return F(self.Q, self.T)

    def cls(self, depth):
        mod = 2 ** depth
        return self.b * pow(self.D, -1, mod) % mod

@lru_cache(maxsize=100000)
def block(w):
    b = a = 0
    for e in w:
        b = 3 * b + 2 ** a
        a += e
    return Block(w, len(w), a, b)

def cat(u, v):
    return block(u.word + v.word)

@lru_cache(maxsize=100000)
def edge_data(uw, vw):
    u, v = (block(uw), block(vw))
    uv = cat(u, v)
    vu = cat(v, u)
    return (u, v, uv, vu, v.cls(v.a + 1), uv.cls(v.a + 1))

def edge(u, v, h=1, hn=1):
    u, v, uv, vu, cv, cuv = edge_data(u.word, v.word)
    den = u.T * h - u.Q * hn
    if den <= 0:
        return None
    p = F(u.b * h * hn, den)
    al = F(u.T * h + u.Q * hn, den)
    mod = 2 ** (v.a + 1)
    c = (hn * cv - h * cuv) % mod
    pos = c if c else mod
    neg = c - mod if c else -mod
    return dict(p=p, al=al, mod=mod, c=c, lo=p - al * pos / 2, hi=p - al * neg / 2, pos=pos, neg=neg)

def cert(blocks, weights):
    edges = [edge(u, blocks[(i + 1) % len(blocks)], weights[i], weights[(i + 1) % len(blocks)]) for i, u in enumerate(blocks)]
    if any((e is None for e in edges)):
        return None
    lo, hi = (max((e['lo'] for e in edges)), min((e['hi'] for e in edges)))
    nz = any((e['c'] for e in edges)) or len({e['p'] for e in edges}) > 1
    return dict(ok=lo < hi and nz, lo=lo, hi=hi, edges=edges, spread=max((e['p'] for e in edges)) - min((e['p'] for e in edges)))

def orbit(n, k):
    w, xs = ([], [n])
    for _ in range(k):
        b = 3 * n + 1
        e = (b & -b).bit_length() - 1
        n = b >> e
        w.append(e)
        xs.append(n)
    return (tuple(w), xs)

def compositions(a, k):
    if k == 1:
        yield (a,)
        return
    for e in range(1, a - k + 2):
        for tail in compositions(a - e, k - 1):
            yield ((e,) + tail)

def random_word(rng, k):
    a = (3 ** k).bit_length()
    cuts = sorted(rng.sample(range(1, a), k - 1))
    return tuple((y - x for x, y in zip([0] + cuts, cuts + [a])))

def centered(c, mod):
    return c if c <= mod // 2 else c - mod

def absolute_edge(u, v=None, h=1, hn=1):
    """Odd contraction-denominator constraint, optionally joined with lookahead."""
    H = u.T * h - u.Q * hn
    if H <= 0:
        return None
    p = F(u.b * h * hn, H)
    al = F(u.T * h + u.Q * hn, H)
    odd_class = hn * u.b * pow(u.T, -1, H) % H
    if v is None:
        M = 2
        c2 = 0
    else:
        old = edge(u, v, h, hn)
        M = old['mod']
        c2 = old['c']
    cl = c2 + M * ((odd_class - c2) * pow(M, -1, H) % H)
    mod = M * H
    pos = cl if cl else mod
    neg = cl - mod if cl else -mod
    return dict(p=p, al=al, c=cl, mod=mod, lo=p - al * pos / 2, hi=p - al * neg / 2, H=H, odd_class=odd_class, pos=pos, neg=neg)
