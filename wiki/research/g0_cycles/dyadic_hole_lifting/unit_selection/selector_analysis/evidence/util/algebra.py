"""Exact witnesses for real-small failure, zero classes and signed values."""
from fractions import Fraction as F
from functools import reduce
from itertools import product
from math import gcd

from .exact import cycle, gamma, load, need, norm, primitive, rule_lambda, strip


def real_small():
    out = []
    for w, expected in (((1, 1, 3), (5, 6, 1)), ((1, 1, 1, 1, 4), (13, 14, 7))):
        epsilon, D, d, ns, xs = cycle(w)
        G = gcd(*(n-ns[0] for n in ns))
        need(epsilon == 1 and min(xs) > 1 and (d, G, strip(G)) == expected,
             'literal counterexample has the stated real and norm lattice generators')
        need(G >= d and strip(G) < d, 'real-small nonvanishing fails although strict norm exists')
        out.append({'word': w, 'states': list(map(str, xs)), 'G': G, 'd': d, 'Q': strip(G)})
    return out


def zero_classes():
    w = [1, 1, 2, 2, 2, 2]
    epsilon, D, d, ns, xs = cycle(w)
    c = [1, -3, 0, 1, 2, -1]
    need(D == 295 and d == 59 and ns == [221, 361, 571, 443, 347, 275], 'six-state exact source')
    need(sum(c) == sum(a*n for a, n in zip(c, ns)) == 0 and gcd(*c) == 1, 'primitive exact zero')
    need(gamma(w, c) == 236, 'exact zero has a nonzero rule class')
    lam = rule_lambda(w, c)
    need(lam == [F(a, 5) for a in (-3, 3, 2, 1, -2, -1)], 'explicit non-formal rule coefficients')
    records = []
    for t in (1, 2, 10, 50):
        v = w*t+w[1:]+w[:1]
        epsilon, D, d, ns, xs = cycle(v)
        need(epsilon == 1 and min(xs) > 1 and d > 1 and primitive(v), 'primitive positive family source')
        need(xs[0] == F(221, 59)+F(700, 1024)/(1-F(729, 1024)**(t+1)), 'family fixed-point formula')
        need((D//d) % 5 == 0, 'nontrivial determinant cancellation')
        raw = [ns[1]-ns[3], ns[3]-ns[0], ns[0]-ns[1]]
        common = gcd(*raw)
        c = [0]*len(v)
        for j, a in zip((0, 1, 3), raw):
            c[j] = a//common
        need(sum(c) == sum(a*n for a, n in zip(c, ns)) == 0 and gcd(*c) == 1, 'family primitive zero')
        need(gamma(v, c) != 0, 'family zero is not rule-formal')
        records.append({'t': t, 'denominator_bits': d.bit_length(), 'g': D//d, 'gamma_over_d': gamma(v, c)//d})
    # Complete class enumeration is small here and is independent of zero search.
    classes = []
    for v in ([1, 1, 3], [1, 1, 2, 2, 2, 2], [1, 1, 1, 1, 4], [1, 2, 1, 3, 1, 3]):
        epsilon, D, d, ns, xs = cycle(v)
        h = reduce(gcd, (a-1 for a in v))
        M0 = strip((1 << h)-1)
        G = gcd(*(n-ns[0] for n in ns))
        Q = strip(G)
        need(G == gcd(*(n+epsilon*d for n in ns)), 'two ordinary gcd formulas agree')
        need(2*((1 << h)-1) % G == 0, 'exact ordinary gcd divides the exponent content')
        predicted = (abs(D)//d)*Q//M0
        # e0+r_i has sum zero and gamma one when a_i=1. Its value is
        # x0+epsilon; e0 alone is not in the zero-sum module.
        found = [a for a in range(abs(D)) if (a*(ns[0]+epsilon*d)) % (d*M0) == 0]
        need(len(found) == predicted, 'exact-zero subgroup cardinality on a full residue system')
        classes.append({'word': v, 'classes': len(found), 'D': D, 'd': d, 'Q': Q, 'M0': M0})
    # A non-formal class can acquire a formal signed translation.
    epsilon, D, d, ns, xs = cycle(w)
    base = [1, -1, 0, 0, 0, 0]
    phi = [-3, 2, -3, 4, 0, 0]
    moved = [a+b for a, b in zip(base, phi)]
    need(gamma(w, base) == gamma(w, moved) == 147, 'same non-formal class under formal translation')
    need(sum(a*x for a, x in zip(moved, xs))-sum(a*x for a, x in zip(base, xs)) == 2,
         'signed formal information is visible in non-formal values')
    for name in ('W1', 'W2', 'W3', 'W4', 'P'):
        epsilon, D, d, ns, xs = cycle(load(name))
        need(D == d and reduce(gcd, (a-1 for a in load(name))) == 1,
             'held large words are in the determinant-coprime stratum')
    return {'family': records, 'class_counts': classes}
