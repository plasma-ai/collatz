"""Exact ordinary minimum cylinders for a bounded ratio cycle.

Each leaf is one native prefix, its affine map, a dyadic residue of the
original integer h, and the exact interval on which every visited phase
lies in [h, K*h+B]. No rational phase is rounded and no local integer
realizers are mixed. Empty tree proves absence for the whole input interval.
"""
import json
import math
import sys
import time
from fractions import Fraction as F
from pathlib import Path

from .band_language import req

HERE = Path(__file__).resolve().parent.parent / 'output'


def linear_interval(lo, hi, a, b):
    """Intersect a*h+b >= 0 with the integer interval [lo,hi]."""
    if a > 0:
        lo = max(lo, -(-(-b)//a))
    elif a < 0:
        hi = min(hi, b//(-a))
    elif b < 0:
        return 1, 0
    return lo, hi


def check_cycle(w, h, m, c):
    x = h
    xs = []
    P, C, V = 1, 0, 0
    for a in w:
        req(x not in xs, 'primitive return')
        xs.append(x)
        z = m*x+c
        req(z > 0 and (z & -z) == (1 << a), 'actual native exponent')
        x = z >> a
        P, C, V = m*P, m*C+c*(1 << V), V+a
    req(x == h and min(xs) == h, 'ordinary cycle at its minimum')
    D = (1 << V)-P
    req(D*h == C, 'full conductor at original offset')
    return dict(h=h, m=m, c=c, phases=xs, word=w, D=D, C=C)


def run(lo, hi, K=F(3), B=1, m=3, c=1, maxdepth=100):
    started = time.time()
    K = F(K)
    req(lo > 0 and K >= 1 and B >= 0, 'positive height range')
    # 2**a <= m*K+(m*B+c)/h whenever both input and target lie in range.
    # Its maximum is at lo for m*B+c>=0, otherwise at hi.
    edge = lo if m*B+c >= 0 else hi
    upper = m*K+F(m*B+c, edge)
    amax = upper.numerator.bit_length()-upper.denominator.bit_length()
    while (1 << amax) > upper:
        amax -= 1
    while (1 << (amax+1)) <= upper:
        amax += 1
    stack = [(1, 0, 0, lo, hi, 1, ())]
    counts, live, found = {}, [], []
    tested = 0
    while stack:
        P, C, V, low, high, residue, w = stack.pop()
        depth = len(w)
        counts[depth] = counts.get(depth, 0)+1
        if depth == maxdepth:
            live.append(dict(word=w, lo=low, hi=high, residue=residue, V=V))
            continue
        pp, cc = m*P, m*C+c*(1 << V)
        mod = 1 << (V+1)
        req((pp*residue+cc) % mod == 0, 'prefix congruence compatibility')
        quotient = (pp*residue+cc)//mod
        for a in range(1, amax+1):
            tested += 1
            vv = V+a
            power = 1 << vv
            mask = (1 << a)-1
            j = (((1 << (a-1))-quotient)*pow(pp, -1, 1 << a)) & mask
            res = residue+mod*j
            modulus = 2*power
            den = power-pp
            if den and cc % den == 0:
                h = cc//den
                if low <= h <= high and h % modulus == res:
                    found.append(check_cycle(w+(a,), h, m, c))
            # A nonreturn phase is odd and strictly above its odd minimum:
            # y-h >= 2. Upper bound is q*y <= p*h+q*B.
            l, u = linear_interval(low, high, pp-power, cc-2*power)
            l, u = linear_interval(l, u, K.numerator*power-K.denominator*pp,
                                   K.denominator*(B*power-cc))
            if l > u:
                continue
            first = l+(res-l) % modulus
            last = u-(u-res) % modulus
            if first > last:
                continue
            stack.append((pp, cc, vv, first, last, res, w+(a,)))
    return dict(lo=lo, hi=hi, K=str(K), B=B, m=m, c=c, amax=amax,
                nodes=sum(counts.values()), nodes_by_depth=counts,
                longest_live_prefix=max(counts), tested_branches=tested,
                cycles=found, unresolved=live, seconds=time.time()-started)


def scalar(lo, hi, K, B, m, c, cap=1000):
    out = []
    for h in range(lo+(1-lo % 2), hi+1, 2):
        x, xs, w = h, set(), []
        while x not in xs and h <= x <= K*h+B and len(w) < cap:
            xs.add(x)
            y = m*x+c
            a = (y & -y).bit_length()-1
            w.append(a)
            x = y >> a
            if x == h:
                out.append((h, tuple(w)))
                break
    return out


def first_tests():
    out = {'controls': []}
    for m, c, K in [(3, 1, 3), (3, -1, 6), (5, 1, 7)]:
        case = run(1, 1001, K, 1, m, c)
        req(not case['unresolved'], 'control cylinder tree emptied')
        expected = scalar(1, 1001, K, 1, m, c)
        actual = sorted((x['h'], tuple(x['word'])) for x in case['cycles'])
        req(actual == expected, 'cylinders agree with literal ordinary orbits')
        out['controls'].append(case)
    out['finite_band'] = []
    for lo, hi in ((3, 10**10), (328190936991, 802957416616)):
        case = run(lo, hi)
        req(not case['cycles'] and not case['unresolved'], 'whole certified band height interval emptied')
        out['finite_band'].append(case)

    return out
