"""Exact arithmetic for paired anchors, reusing balanced closure operations."""

import importlib.util
from math import gcd
from pathlib import Path

from flint import fmpz_mat, fmpz_poly

BASE = Path(__file__).resolve().parents[3] / 'balanced_returns' / 'evidence' / 'util' / 'algebra.py'
SPEC = importlib.util.spec_from_file_location('balanced_closure_arithmetic', BASE)
if SPEC is None or SPEC.loader is None:
    raise ImportError(str(BASE))
ALGEBRA = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ALGEBRA)
balanced = ALGEBRA.balanced
core = ALGEBRA.core
forced_source = ALGEBRA.forced_source
norm = ALGEBRA.norm
normalize = ALGEBRA.normalize
primitive = ALGEBRA.primitive
require = ALGEBRA.require
stabilize = ALGEBRA.stabilize


def numerators(word):
    k, total = len(word), sum(word)
    d = 2**total - 3**k
    n, s = 0, 0
    for a in word:
        n = 3*n + 2**s
        s += a
    out = [n]
    for a in word:
        n, remainder = divmod(3*n+d, 2**a)
        require(remainder == 0, 'unreduced numerator transport')
        out.append(n)
    require(out[0] == out[-1], 'exact numerator closure')
    return d, out[:-1]


def polynomial(values, eps):
    s = [0]
    for e in eps:
        s.append(s[-1]+e)
    return fmpz_poly([values[i]*2**s[i] for i in reversed(range(len(eps)))])


def sylvester_resultant(f, g):
    n, m = f.degree(), g.degree()
    ff = list(reversed([int(f[i]) for i in range(n+1)]))
    gg = list(reversed([int(g[i]) for i in range(m+1)]))
    rows = [[0]*j+ff+[0]*(m-1-j) for j in range(m)]
    rows += [[0]*j+gg+[0]*(n-1-j) for j in range(n)]
    return int(fmpz_mat(rows).det())


def generic_stabilize(f, eps, m):
    require(min(f) >= 0 and 2**sum(eps) > m**len(eps), 'dissipative nonnegative input')
    h = list(f)
    for _ in range(100000):
        changed = False
        for i, exponent in enumerate(eps):
            count = h[i]//2**exponent
            if count:
                h[i] -= count*2**exponent
                h[(i+1) % len(h)] += m*count
                changed = True
        if not changed:
            return h
    raise ArithmeticError('incomplete stabilization')


def generic_core(n, m):
    n = abs(int(n))
    for p in (2, m):
        while n and n % p == 0:
            n //= p
    return n


def generic_norm(h, eps, m, added):
    degree = len(eps)+int(added)
    f = fmpz_poly([-2**sum(eps)*(m if added else 1)]+[0]*(degree-1)+[1])
    return generic_core(f.resultant(polynomial(h, eps)), m)


def minus(a, eps):
    k, total = len(eps), sum(eps)
    first = fmpz_poly([-2**total]+[0]*(k-2)+[3])
    return core(first.resultant(polynomial(a, eps)))


def inspect(word, force=1):
    w, eps, ff = normalize(list(word))
    f = [force*x for x in ff]
    d, ns = numerators(w)
    g = gcd(d, force*ns[0])
    a, b = core(norm(f, eps, added=True)), minus(f, eps)
    c = gcd(a, b)
    h, _ = stabilize(f, eps)
    aa, bb = (a, b) if h == f else (core(norm(h, eps, added=True)), minus(h, eps))
    neutral = core(norm(h, eps))
    stable = gcd(c, aa, bb, neutral)
    require(b > 0 and bb > 0 and c % g == 0 and stable % g == 0,
            'nonvanishing and every true closure prime power')
    return dict(word=list(word), force=force, D=d, g=g, minimum=[force*min(ns), d],
                original_plus=a, original_minus=b, entry_pair=c,
                h=h, stable_plus=aa, stable_minus=bb, stable_neutral=neutral,
                stable_pair=stable)
