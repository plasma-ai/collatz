"""Exact cyclic balance and legal stabilization routines."""
from io_paths import ASSETS, OUT, require
import itertools, random, sys
from fractions import Fraction as F
from math import prod, gcd
from collections import Counter

def thr(a):
    return tuple((1 << a[i - 1] for i in range(len(a))))

def applyL(Q, m, v):
    r = len(Q)
    return tuple((Q[i] * v[i] - m * v[i - 1] for i in range(r)))

def solveL(Q, m, c):
    """Exact L^{-1} c for (Lv)_i = Q_i v_i - m v_{i-1} (any sign of D)."""
    r = len(Q)
    slope, off = (F(1), F(0))
    for i in range(r):
        slope, off = (m * slope / Q[i], (m * off + c[i]) / Q[i])
    vlast = off / (1 - slope)
    out, prev = ([], vlast)
    for i in range(r):
        prev = (m * prev + c[i]) / Q[i]
        out.append(prev)
    require(out[-1] == vlast, 'out[-1] == vlast')
    return tuple(out)

def stab(c, Q, m):
    r = len(Q)
    c, u = (list(c), [0] * r)
    while True:
        ch = False
        for i in range(r):
            n = c[i] // Q[i]
            if n:
                ch = True
                c[i] -= n * Q[i]
                c[(i + 1) % r] += n * m
                u[i] += n
        if not ch:
            return (tuple(c), tuple(u))

def rev_stab(c, Q, m):
    """Reverse network: type-i reverse firing consumes m at i+1, emits Q_i at i."""
    r = len(Q)
    c, u = (list(c), [0] * r)
    while True:
        ch = False
        for i in range(r):
            j = (i + 1) % r
            n = c[j] // m
            if n:
                ch = True
                c[j] -= n * m
                c[i] += n * Q[i]
                u[i] += n
        if not ch:
            return (tuple(c), tuple(u))
