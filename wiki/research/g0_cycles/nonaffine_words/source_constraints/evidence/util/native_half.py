"""Discover native equal-half sources, then certify the shorter-count query.

Discovery bounds do not certify completeness. A missing target is certified
only by the separate finite minimum bound and exact t-step replay.
"""
from pathlib import Path
HERE = Path(__file__).resolve().parents[1] / 'assets'
import json
import sys
from math import gcd
from pathlib import Path
from fractions import Fraction as Q
from carry_surgery import canon, carry, cycle

def minimum_bound(t, R, d):

    def excluded(B):
        return (3 * B + d) ** t < B ** t << R
    lo, hi = (0, 1)
    while not excluded(hi):
        lo, hi = (hi, 2 * hi)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if excluded(mid):
            hi = mid
        else:
            lo = mid
    return hi
