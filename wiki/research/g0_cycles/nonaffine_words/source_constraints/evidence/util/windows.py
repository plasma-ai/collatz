"""Exact integer-window helpers using the retained word constructors.

Output uses unit-rational phase magnitudes as a *hypothetical* ordinary
bound. A repeated sufficiently long window excludes q=1, never q>1.
"""
from pathlib import Path
HERE = Path(__file__).resolve().parents[1] / 'assets'
import sys
import json
from pathlib import Path
from fractions import Fraction as Q
from math import gcd
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'state_rewrites/evidence'))
from util import chainfree_family as cf, mixed_swap as ms

def data(w, m=3, d=1):
    C, B = (0, 1)
    for e in w:
        C = m * C + B
        B <<= e
    D = B - m ** len(w)
    xs, c = ([], C)
    for e in w:
        xs.append(c)
        n = m * c + D
        if not n % (1 << e) == 0:
            raise ValueError('n % (1 << e) == 0')
        c = n >> e
    if not c == C:
        raise ValueError('c == C')
    if D < 0:
        xs, D = ([-c for c in xs], -D)
    xs = [d * c for c in xs]
    return (xs, D)

def complexity(w, n):
    b = bytes(w) * 2
    return len({b[i:i + n] for i in range(len(w))})

def forward_cut(w, H, D):
    pref = [0]
    for e in w + w:
        pref.append(pref[-1] + e)
    lo, hi = (0, len(w))
    while lo < hi:
        mid = (lo + hi) // 2
        smin = min((pref[i + mid] - pref[i] for i in range(len(w))))
        if D << smin + 1 > H:
            hi = mid
        else:
            lo = mid + 1
    return lo
