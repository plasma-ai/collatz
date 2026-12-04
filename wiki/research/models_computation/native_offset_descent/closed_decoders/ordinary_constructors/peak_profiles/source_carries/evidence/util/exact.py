"""Small exact word and finite-prefix operations."""

import json
from fractions import Fraction as F
from math import inf
from pathlib import Path

from .checks import require

ASSETS = Path(__file__).resolve().parents[1] / "assets"
P = (1, 2, 1, 2, 2)
Q = (1, 2, 1, 2, 1, 2, 2)
ZF = 759037952
XF = F(93312 * ZF + 319, 13)


def read(name):
    return json.loads((ASSETS / name).read_text())


def v2(x):
    x = F(x)
    if not x:
        return inf

    def integer(a):
        return (abs(a) & -abs(a)).bit_length() - 1

    return integer(x.numerator) - integer(x.denominator)


def compose(f, g):
    return f[0] * g[0], f[0] * g[1] + f[1]


def value(f, x):
    return f[0] * x + f[1]


def data(word):
    n = E = N = 0
    for e in word:
        require(isinstance(e, int) and e > 0, "positive exponent")
        N = 3 * N + 2**E
        n += 1
        E += e
    return n, E, N


def affine(word, multiplier=3, offset=1):
    f = F(1), F(0)
    for e in word:
        f = compose((F(multiplier, 2**e), F(offset, 2**e)), f)
    return f


def lines(word, start=(F(1), F(0))):
    result = []
    for e in word:
        prod = 3 * start[0], 3 * start[1] + 1
        result.append(prod)
        start = prod[0] / 2**e, prod[1] / 2**e
    return result


def follow(x, word, ordinary=False):
    products = []
    for e in word:
        prod = 3 * x + 1
        require(x > 0 and v2(x) == 0, "positive odd input")
        if ordinary:
            require(x.denominator == 1, "ordinary phase")
        require(v2(prod) == e, "exact native division")
        products.append(prod)
        x = prod / 2**e
    return x, products


def escape(z, full_pq=False):
    """Compute a finite forbidden prefix; failure to find one is an error."""
    alphabet = (P, Q) if full_pq else (P + Q, P + P + Q)
    x = F(93312 * z + 319, 13)
    prefix = ()
    word = []
    for j in range(1, 257):
        prod = 3 * x + 1
        require(prod != 0, "nonzero source-root production")
        e = v2(prod)
        require(e >= 1, "odd source-root trajectory")
        prefix += (e,)
        word.append(e)
        if not any(w[: len(prefix)] == prefix for w in alphabet):
            return j, sum(word), word
        if prefix in alphabet:
            prefix = ()
        x = prod / 2**e
    raise ValueError("source escape not proved within finite certificate limit")
