"""Exact literal cycles and primitive rank; no search state is an input."""
from fractions import Fraction as F
import itertools

def compositions(A, K):
    # all K-tuples of positive ints summing to A
    for cuts in itertools.combinations(range(1, A), K - 1):
        prev = 0; out = []
        for c in cuts + (A,):
            out.append(c - prev); prev = c
        yield tuple(out)


def canon(w):
    return min(w[i:] + w[:i] for i in range(len(w)))


def prefix(w):
    s = [0]
    for e in w[:-1]:
        s.append(s[-1] + e)
    return s


def S_m(w, m):
    K = len(w); s = prefix(w)
    return sum(m ** (K - 1 - j) * 2 ** s[j] for j in range(K))


def check(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def primitive(w):
    for t in range(1, len(w) + 1):
        if len(w) % t == 0 and w == w[:t] * (len(w) // t):
            return w[:t]
    raise RuntimeError("period")


def phases(w, m=3, b=1):
    d = 2 ** sum(w) - m ** len(w)
    x = F(b * S_m(w, m), d)
    out = []
    for a in w:
        out.append(x)
        x = (m * x + b) / 2 ** a
        check(x.numerator % 2 and x.denominator % 2, "literal parity")
    check(x == out[0], "closing edge")
    return out


def rank(w, m=3, b=1):
    v = primitive(w)
    return len(v), max(phases(v, m, b))
