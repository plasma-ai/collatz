"""Exact finite refutation screen for the finite-prime price obstruction.

This checks the coloring and both specializations, not the published
Matveev or Yu theorems. All rational operations use integers/Fractions.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

OUT = Path(__file__).resolve().parents[1] / 'assets'


def need(p, message):
    if not p:
        raise AssertionError(message)


def valuation(x, p):
    a = 0
    while x % p == 0:
        x //= p
        a += 1
    return a


def core(x):
    return x // (2**valuation(x, 2) * 3**valuation(x, 3))


def smooth(primes, cap):
    values = [1]
    for p in primes:
        nxt = []
        for x in values:
            while x <= cap:
                nxt.append(x)
                x *= p
        values = nxt
    return sorted(values)


def screen(cap=2**18):
    units = smooth((2, 3, 5, 7), cap)
    counts = {'coprime_pairs': 0, 'cheap_near': 0, 'cheap_small': 0}
    worst = {}
    for k, M in enumerate(units):
        for S in units[:k]:
            if gcd(M, S) != 1:
                continue
            counts['coprime_pairs'] += 1
            C = M-S
            CS = core(M)*core(S)*core(C)
            if 2*CS >= M:
                continue
            Q, D = max(S, C), min(S, C)
            need(M//2 < Q < M and 0 < D*2 < M, 'strict cheap geometry')
            p = 2 if M % 2 == 0 else 3
            r = 5-p
            i, j = valuation(M, p), valuation(Q, r)
            u, v = M//p**i, Q//r**j
            need(i > 0 and j > 0 and core(u*v*D) == u*v*D, 'native coloring')
            need(CS == u*v*D and M == u*p**i and Q == v*r**j, 'tuple factorization')
            branch = 'near' if S == Q else 'small'
            counts['cheap_'+branch] += 1
            if branch == 'near':
                need(F(CS,M) == u*v*F(D,M), 'real branch price identity')
                support = smooth((5,7), max(u,v))
                need(u in support and v in support, 'fixed real logarithm bases')
            else:
                need(gcd(M*D,r) == 1 and valuation(M-D,r) == j, 'exact p-adic valuation')
                need(F(u*D,2*r**j) < F(CS,M) < F(u*D,r**j), 'p-adic branch price sandwich')
                support = smooth((5,7), max(u,D))
                need(u in support and D in support, 'fixed p-adic logarithm bases')
            key = branch+'_p'+str(p)
            if key not in worst or F(CS,M) < F(worst[key]['CS'],worst[key]['M']):
                worst[key] = dict(M=M,S=S,Q=Q,D=D,p=p,r=r,i=i,j=j,u=u,v=v,CS=CS,
                                  price_over_max=str(F(CS,M)))
    need(all(counts['cheap_'+branch] for branch in ('near','small')), 'both orientations tested')
    need(len(worst) == 4, 'both native placements tested')
    return dict(cap=cap,non_native_primes=[5,7],units=len(units),counts=counts,worst=worst)
