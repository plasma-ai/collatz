"""Exact word numerators, decoding, compositions and primitive periods."""
from fractions import Fraction
from functools import lru_cache

def rho(w, m):
    l = len(w)
    S = 0
    r = 0
    for i, e in enumerate(w):
        r += m ** (l - 1 - i) * 2 ** S
        S += e
    return r

def sig(w, c, m):
    return rho(w, m) - c * (2 ** sum(w) - m ** len(w))

def decode(r, l, s, m):
    if isinstance(r, Fraction):
        if r.denominator != 1:
            return None
        r = r.numerator
    w = []
    S = 0
    for i in range(l):
        t = r - m ** (l - 1 - i)
        if i == l - 1:
            if t != 0:
                return None
            e = s - S
            if e < 1:
                return None
            w.append(e)
            return tuple(w)
        if t <= 0:
            return None
        v = (t & -t).bit_length() - 1
        if v < 1:
            return None
        w.append(v)
        S += v
        if S > s - (l - 1 - i):
            return None
        r = t >> v
    return None

@lru_cache(maxsize=None)
def compositions(s, l):
    if l == 1:
        return [(s,)] if s >= 1 else []
    out = []
    for a in range(1, s - l + 2):
        for rest in compositions(s - a, l - 1):
            out.append((a,) + rest)
    return out

def prim_period(w):
    K = len(w)
    for d in range(1, K + 1):
        if K % d == 0 and all((w[i] == w[(i + d) % K] for i in range(K))):
            return d
    return K

def rand_word(K, A, rng):
    cuts = sorted(rng.sample(range(1, A), K - 1))
    pts = [0] + cuts + [A]
    return [pts[i + 1] - pts[i] for i in range(K)]
