"""Exact owned arithmetic checks; finite scope is stated on the evidence page."""

from __future__ import annotations

from pathlib import Path

from .history_support import check as _check

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
import math
from pathlib import Path

import gmpy2
from gmpy2 import mpz


def lg(x):
    x = abs(mpz(x))
    b = x.bit_length()
    s = max(0, b - 64)
    return math.log2(int(x >> s)) + s


def v2(x):
    return int(gmpy2.bit_scan1(abs(mpz(x))))


def out23(x):
    x = abs(mpz(x))
    x >>= gmpy2.bit_scan1(x)
    return gmpy2.remove(x, 3)[0]


def build(M, edges):
    M = mpz(M)
    _check(M > 0 and gmpy2.gcd(M, 6) == 1, 'ordinary unit source')
    m, B, E = ([M], [0], [0])
    for d, k, c in edges:
        _check(d >= 2 and k >= 2 and c > 0, 'edge domain')
        q, r = divmod(mpz(3) ** d * m[-1] + c, mpz(1) << k)
        _check(
            r == 0 and q > 0 and (gmpy2.gcd(q, 6) == 1) and (gmpy2.gcd(c, 6) == 1),
            'history_common: r == 0 and q > 0 and (gmpy2.gcd(q, 6) == 1) and (gmpy2.gcd(c, 6) == 1)',
        )
        m.append(q)
        B.append(B[-1] + k)
        E.append(E[-1] + d)
    return (m, B, E)


def crt_ones(ks):
    N = sum(ks)
    Y, B = (mpz(0), 0)
    for k in ks:
        Y = mpz(3) ** k * Y + (mpz(1) << B)
        B += k
    mod = mpz(1) << N + 1
    s = ((mpz(1) << N) - Y) * gmpy2.invert(mpz(3) ** N, mod) % mod
    if s % 3 == 0:
        s += mod
    return (s, [(k, k, mpz(1)) for k in ks])


def three_term(u, v, w):
    """u+v+w=0 nonzero; corpus selective rule. Returns dict or None."""
    if u == 0 or v == 0 or w == 0:
        return None
    g = gmpy2.gcd(gmpy2.gcd(u, v), w)
    z = [u // g, v // g, w // g]
    vals = [v2(t) for t in z]
    sig = max(vals) - min(vals)
    top = max(vals)
    cands = [i for i in range(3) if vals[i] == top]
    best = None
    for i in cands:
        rest = [z[l] for l in range(3) if l != i]
        Q = out23(rest[0]) * out23(rest[1])
        H = max(abs(rest[0]), abs(rest[1]))
        if best is None or Q < best[0]:
            best = (Q, H)
    Q, H = best
    exact_gain = mpz(1) << 100 * sig > Q**100 * H
    return {
        'sigma': sig,
        'logQ': lg(Q),
        'logH': lg(H),
        'gain': sig - lg(Q) - 0.01 * lg(H),
        'positive_exact': bool(exact_gain),
    }
