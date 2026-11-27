"""Native negative-cycle reservoirs above the high ternary zero cell.

This tests exact resonances at the original source, and pays the entire
cycle prehistory. No source may select a ternary residue after the fact.
"""
from pathlib import Path
from fractions import Fraction as Q
import json, time
from .words import A, B, info, follow, T
from .zero_reservoir import decode
from .inverse import native_source
CYCLES = [[1], [5, 7, 10], [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]]
for cyc in CYCLES:
    for i, x in enumerate(cyc):
        if not -T(-x) == cyc[(i + 1) % len(cyc)]:
            raise ValueError('Exact evidence obligation failed')

def scan(word, companion):
    N, O, C = info(word)
    admission = word + '1' if companion else word
    if companion:
        FW = ''.join((A if word[t:t + 3] == A else '011' for t in range(0, N, 3)))
        _, FO, FC = info(FW)
        if not FO == O:
            raise ValueError('Exact evidence obligation failed')
        Pnum = 15 * 3 ** O + 2 * FC
        l = N + 1
        unit = 5
    else:
        FW = word
        Pnum = C
        l = N
        unit = 1
    hits = []
    for cyc in CYCLES:
        for phase, k in enumerate(cyc):
            for j in range(l + 1):
                V = decode(Pnum + (k - 1) * 3 ** j + 2 ** l, j, l)
                if V is None or len(V) != l:
                    continue
                a = r = 0
                pre = ''
                k0 = k
                while r + j - O < 0 or unit * 2 ** a >= 3 ** (r + j - O) or unit * 2 ** a <= k0:
                    a += 1
                    k0 = cyc[(phase - a) % len(cyc)]
                    bit = k0 % 2
                    r += bit
                    pre = str(bit) + pre
                q = r + j - O
                p = Q(unit * 2 ** a, 3 ** q)
                H = pre + V
                n = native_source(admission, 0, q)
                b = p * n - k0
                if not (b.denominator == 1 and b > 0 and (p < 1)):
                    raise ValueError('Exact evidence obligation failed')
                target = follow(5 * (n + 3) // 2, FW) if companion else follow(n, word)
                if not follow(int(b), H) == target:
                    raise ValueError('Exact evidence obligation failed')
                clock = (Q(5, 2) if companion else 1) * Q(3 ** O, 2 ** N)
                if not clock * Q(2 ** len(H), 3 ** H.count('1')) == p:
                    raise ValueError('Exact evidence obligation failed')
                hits.append(dict(companion=companion, word=word, admission=admission, cycle=cyc, phase=k, initial=k0, tail=V, prefix=pre, q=q, p=str(p), head=H, source=str(n), donor=str(b)))
    return sorted(hits, key=lambda r: r['q'])
