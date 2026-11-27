"""First test of proper literal cuts as a clock-flexible half-source repair."""
from pathlib import Path
HERE = Path(__file__).resolve().parents[1] / 'assets'
import json
import sys
from math import gcd
from pathlib import Path
from fractions import Fraction as Q
from carry_surgery import canon, cycle

def cuts(w, d):
    K = len(w)
    targets = {}
    for i in range(K):
        c = 0
        b = 1
        mk = 1
        for r in range(1, K):
            e = w[(i + r - 1) % K]
            c = 3 * c + b
            b <<= e
            mk *= 3
            D = b - mk
            if D <= 0 or d * c % D:
                continue
            f = (w + w)[i:i + r]
            ys, v = cycle(f, 3, d)
            if len(v) > 1:
                key = canon(v)
                targets[key] = dict(i=i, length=r, word=v, period=len(v), clock=sum(v), maximum=str(Q(max(ys), d)), conductor=d // gcd(d, ys[0]))
    return list(targets.values())
