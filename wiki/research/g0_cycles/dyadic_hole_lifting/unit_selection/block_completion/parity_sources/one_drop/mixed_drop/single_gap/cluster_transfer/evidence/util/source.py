"""Exact literal BOD source, original primitive family and gap coefficients."""
from itertools import combinations, product
from collections import Counter
from math import gcd
from math import log2 as flog2
import json
import random
import sys

import gmpy2 as g
from gmpy2 import mpz

BLOCKS = ((1, 1, 1, 3), (1, 1, 3, 1), (1, 3, 1, 1), (3, 1, 1, 1))
L3 = flog2(3)


def log2(n):
    return float(g.log2(g.mpfr(abs(mpz(n)))))


def require(ok, msg):
    if not ok:
        raise AssertionError(msg)


def val(n, p):
    require(n, 'valuation of zero')
    return int(g.remove(abs(mpz(n)), p)[1])


def strip(n):
    n = abs(mpz(n))
    if n:
        n = g.remove(n, 2)[0]
        n = g.remove(n, 3)[0]
    return n


def mixed_word(seed):
    """Read the retained literal word; seed is an input label."""
    from pathlib import Path
    words = json.loads((Path(__file__).resolve().parent.parent / 'assets/literal_words.json').read_text())
    word = words[str(seed)]
    toggles = [int(word[i:i+4] == [1,1,1,1]) for i in range(0, len(word)-1, 4)]
    require(sum(word) == 24727 and len(word) == 15601, 'declared source dimensions')
    require(all(tuple(word[i:i+4]) in BLOCKS or word[i:i+4] == [1,1,1,1]
                for i in range(0, len(word)-1, 4)), 'literal block alphabet')
    return word, toggles


def literal(word):
    K, E = len(word), sum(word)
    D = (mpz(1) << E) - mpz(3) ** K
    require(D > 0, 'positive denominator')
    n0, S = mpz(0), 0
    for i, e in enumerate(word):
        n0 += mpz(3) ** (K - 1 - i) << S
        S += e
    n = [n0]
    for i in range(K - 1):
        z = 3 * n[-1] + D
        require(z % (mpz(1) << word[i]) == 0 and (z >> word[i]) % 2, 'exact exponent')
        n.append(z >> word[i])
    require((3 * n[-1] + D) >> word[-1] == n0, 'closure')
    h = []
    for x in n:
        require(x >= D, 'states at least one')
        t = x.bit_length() - D.bit_length()
        if x < (D << t):
            t -= 1
        h.append(t)
    P = [0]
    for e in word:
        P.append(P[-1] + e)
    byh = {}
    for i, t in enumerate(h):
        byh.setdefault(t, []).append(i)
    return dict(K=K, E=E, D=D, n=n, h=h, P=P, byh=byh, w=word)


def canonical(src, labels):
    hs, nums = src['h'], src['n']
    hh = max(hs[t] for t in labels)
    labs = sorted(labels, key=lambda t: (nums[t] << (hh - hs[t]), t))
    ls = [mpz(1) << (hh - hs[t]) for t in labs]
    cc = [ls[1] - ls[2], ls[2] - ls[0], ls[0] - ls[1]]
    if not any(cc):
        cc = [mpz(1), mpz(-2), mpz(1)]
    gg = g.gcd(g.gcd(cc[0], cc[1]), cc[2])
    return {t: c // gg for t, c in zip(labs, cc)}


def bounded(tri, pair, p, q):
    cs = {t: q * c for t, c in tri.items()}
    cs[pair[0]] = cs.get(pair[0], mpz(0)) + p
    cs[pair[1]] = cs.get(pair[1], mpz(0)) - p
    gg = mpz(0)
    for c in cs.values():
        gg = g.gcd(gg, c)
    if gg:
        cs = {t: c // gg for t, c in cs.items()}
    return {t: c for t, c in cs.items() if c}


def esum(src, a, b):
    """Exponent sum of steps a, a+1, ..., b-1 taken cyclically."""
    K, P = src['K'], src['P']
    if a <= b:
        return P[b] - P[a]
    return P[K] - P[a] + P[b]


def sgr(src, T, l, f):
    K, D, n, E = src['K'], src['D'], src['n'], src['E']
    gsteps = (f - l) % K or K
    FG = esum(src, l, f)
    FW = E - FG
    num = (mpz(1) << FG) * n[f] - mpz(3) ** gsteps * n[l]
    require(num % D == 0, 'integral gap constant')
    gamma = num // D
    A = mpz(0)
    for m, c in T.items():
        nu = (m - f) % K
        Phi = esum(src, f, m) if m != f else 0
        require(Phi <= FW, 'label inside complementary arc')
        A += c * mpz(3) ** nu << (FW - Phi)
    DT = sum(c * n[m] for m, c in T.items())
    B = DT - A * gamma
    return dict(A=A, B=B, gamma=gamma, DT=DT, steps=gsteps, FG=FG)
