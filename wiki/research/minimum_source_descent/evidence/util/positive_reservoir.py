"""Complete positive-integer formal-basepoint test on a Z9 prefix.

Only new heads (not already supplied by the word-determined class) are
at issue. Source formal basepoints are in {1,...,6}, or {1,...,9} for F.
Deleting a positive 1-2 cycle improves the price, so each native starting
orbit need be followed only through the first occurrence of each state.
The companion's short q=1 half-integer exception is explicitly outside
this classifier, as are negative formal basepoints.
"""
from pathlib import Path
from fractions import Fraction as Q
import json, time
from .words import A, B, info, follow, T
from .zero_reservoir import decode
from .inverse import native_source

def scan(word, companion):
    N, O, C = info(word)
    admission = word + '1' if companion else word
    if companion:
        FW = ''.join((A if word[t:t + 3] == A else '011' for t in range(0, N, 3)))
        _, _, FC = info(FW)
        Pnum = 15 * 3 ** O + 2 * FC
        l = N + 1
        unit = 5
    else:
        FW = word
        Pnum = C
        l = N
        unit = 1
    upper = Q(Pnum, unit * 3 ** O)
    hits = []
    for b0 in range(1, (upper.numerator - 1) // upper.denominator + 1):
        z = b0
        pre = ''
        r = 0
        seen = set()
        while z not in seen:
            seen.add(z)
            a = len(pre)
            for j in range(l + 1):
                depot = Pnum - (z + 1) * 3 ** j + 2 ** l
                if depot < 0:
                    break
                V = decode(depot, j, l)
                if V is None or len(V) != l:
                    continue
                q = r + j - O
                if q < 1:
                    continue
                p = Q(unit * 2 ** a, 3 ** q)
                if p >= 1:
                    continue
                H = pre + V
                n = native_source(admission, 0, q)
                b = p * n + b0
                if not (b.denominator == 1 and b > 0):
                    raise ValueError('Exact evidence obligation failed')
                tau = follow(5 * (n + 3) // 2, FW) if companion else follow(n, word)
                if not follow(int(b), H) == tau:
                    raise ValueError('Exact evidence obligation failed')
                hits.append(dict(companion=companion, word=word, basepoint=b0, q=q, p=str(p), head=H, source=str(n), donor=str(b)))
            bit = z % 2
            pre += str(bit)
            r += bit
            z = T(z)
    return hits
