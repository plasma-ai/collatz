"""Rotation, prefix, and primitive-power identities with all native controls."""
from functools import lru_cache
from itertools import combinations, product
from math import gcd
import json

from .core import affine, need


def words(p, k):
    for positions in combinations(range(p), k):
        w = ['0']*p
        for j in positions:
            w[j] = '1'
        yield ''.join(w)


def least_period(w):
    return next(j for j in range(1, len(w)+1)
                if len(w) % j == 0 and w == w[:j]*(len(w)//j))


def zero_words(p, k, m, d):
    D = 2**p-m**k
    need(D != 0, 'nonzero critical modulus')
    return [w for w in words(p, k) if (d*affine(w, m)[1]) % abs(D) == 0]


def test(p, k, m, d):
    D = 2**p-m**k
    N = abs(D)//gcd(abs(D), d)
    inv2 = pow(2, -1, N)

    @lru_cache(None)
    def f(L, K, r):
        if K < 0 or K > L:
            return 0
        if K == 0:
            return int(r % N == 0)
        return (f(L-1, K, inv2*r % N)
                + f(L-1, K-1, inv2*(r-m**(K-1)) % N))

    zs = zero_words(p, k, m, d)
    Z = len(zs)
    need(f(p, k, 0) == Z, 'full-modulus zero recurrence')
    for w in zs:
        S = affine(w, m)[1]
        e = int(w[0])
        rotated = w[1:]+w[0]
        Sr = affine(rotated, m)[1]
        need(2*Sr == m**e*S+e*D, 'exact rotation numerator')
        need(rotated in zs, 'rotation-invariant zero fiber')
    prefixes = {}
    for ell in range(min(3, p)+1):
        for bits in product('01', repeat=ell):
            b = ''.join(bits)
            h = b.count('1')
            actual = sum(w.startswith(b) for w in zs)
            if h <= k:
                residual = -m**(k-h)*affine(b, m)[1]*pow(2**ell, -1, N) % N
                calculated = f(p-ell, k-h, residual)
            else:
                calculated = 0
            need(calculated == actual, 'full prefix fiber formula')
            prefixes[b] = actual
    need(p*prefixes['0'] == (p-k)*Z, 'even child balance')
    need(p*prefixes['1'] == k*Z, 'odd child balance')
    if p >= 2:
        need(prefixes['01'] == prefixes['10'], 'cyclic transitions balance')
        need(p*(prefixes['11']-prefixes['00']) == (2*k-p)*Z,
             'exact excess balance')
    primitive = [w for w in zs if least_period(w) == p]
    need(len(primitive) % p == 0, 'primitive zero words form full rotation orbits')
    decomposition = []
    for a in range(1, gcd(p, k)+1):
        if p % a or k % a:
            continue
        q, j = p//a, k//a
        base = zero_words(q, j, m, d)
        count = sum(least_period(w) == q for w in base)
        decomposition.append(dict(repetition=a, p=q, k=j, primitive=count))
    need(sum(row['primitive'] for row in decomposition) == Z,
         'power decomposition across own critical moduli')
    return dict(p=p, k=k, multiplier=m, offset=d, D=D, effective_modulus=N,
                zero_words=Z, primitive_zero_words=len(primitive), prefixes=prefixes,
                decomposition=decomposition)


def main():
    cases = [(2, 1, 3, 1), (4, 2, 3, 1), (6, 3, 3, 1),
             (5, 3, 3, 1), (10, 6, 3, 1),
             (5, 3, 3, 5), (10, 6, 3, 5),
             (3, 2, 3, -1), (11, 7, 3, -1), (7, 3, 5, 1)]
    results = [test(*case) for case in cases]
    need([(r['zero_words'],r['primitive_zero_words']) for r in results]
         == [(2,2),(2,0),(2,0),(0,0),(0,0),(10,10),(10,0),(3,3),(11,11),(14,14)],
         'all stated primitive and repeated control counts')
    need(results[5]['zero_words'] == 10 and results[5]['D'] == 5,
         'native all-word fiber preserves balances while violating unit bound')
    need(results[-1]['primitive_zero_words'] == 14,
         'both native 5x+1 control cycles survive')
    for row in results:
        print(json.dumps(row), flush=True)
