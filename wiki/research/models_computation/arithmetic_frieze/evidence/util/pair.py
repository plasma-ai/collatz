"""Rank-two terminal slice, with coefficient monomial normalization.

The full seed checker separately compares this reduction in degrees 1--3.
For larger degrees this is a proposed frozen-slice computation, not an
unconditional assertion that every full-seed hat has been accounted for.
"""
from math import prod
import argparse
import sympy as s
from .lp import primitive_laurent

def mutate_pair(fs, slots, allvars, m, k):
    t = s.Symbol('t')
    hs = []
    for i, f in enumerate(fs):
        h = f
        for j, g in enumerate(fs):
            if i == j:
                continue
            num = s.fraction(s.cancel(f.subs(slots[j], g / t)))[0]
            exponent = 0
            while True:
                q, r = s.div(num, g, *allvars, m, t)
                if r != 0:
                    break
                exponent += 1
                num = q
            h /= slots[j] ** exponent
        hs.append(s.cancel(h))
    out = list(fs)
    for j, f in enumerate(fs):
        if j == k or not f.has(slots[k]):
            continue
        h0 = s.cancel(hs[k].subs(slots[j], 0))
        g = primitive_laurent(f.subs(slots[k], h0 / slots[k]), allvars)
        h = primitive_laurent(h0, allvars)
        while True:
            d = s.gcd(g, h)
            if d in (1, -1):
                break
            g = s.cancel(g / d)
        out[j] = primitive_laurent(g, allvars)
    return (tuple(out), s.cancel(hs[k] / slots[k]))
