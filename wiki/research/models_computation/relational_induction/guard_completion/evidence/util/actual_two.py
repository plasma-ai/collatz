"""Find (not exhaust all) two-odd-run heads of the fixed 631-bit integer.

Input is reconstructed from its full native guard. Even exponents <= cap
are an explicit finite exploratory restriction. A success is fully replayed.
"""
from .check import require, WORDS

import json
import sys
from pathlib import Path
from .common import reachable, step as T, follow

def v3(n):
    require(n > 0, 'actual_two.py: n > 0')
    a = 0
    while n % 3 == 0:
        a += 1
        n //= 3
    return a

def run(cap=64):
    u, y, n = reachable(15, 87, 11, 4)
    p3 = [3 ** k for k in range(2 * n.bit_length() + cap + 10)]
    z = n
    hits = []
    examined = 0
    scanned = 0
    for clock in range(1161):
        require(z >= n, 'actual_two.py: z >= n')
        found = None
        for f in range(cap + 1):
            q = (z << f) + 1
            for b in range(1, v3(q) + 1):
                z1 = (q // p3[b] << b) - 1
                for e in range(1, cap + 1):
                    qq = (z1 << e) + 1
                    a = min(v3(qq), n.bit_length() - 1)
                    examined += 1
                    if not a:
                        continue
                    h = (qq // p3[a] << a) - 1
                    if 0 < h < n:
                        word = 'O' * a + 'E' * e + 'O' * b + 'E' * f
                        require(follow(h, word) == z, 'actual_two.py: follow(h, word) == z')
                        found = dict(clock=clock, a=a, e=e, b=b, f=f, head=str(h), endpoint=str(z), height_numerator=z, height_denominator=n)
                        break
                if found:
                    break
            if found:
                break
        scanned += 1
        if found:
            hits.append(found)
            break
        z = T(z)
    out = dict(cap=cap, source=str(n), U=str(u), Y=str(y), scanned=scanned, examined=examined, hits=hits)
    return out
