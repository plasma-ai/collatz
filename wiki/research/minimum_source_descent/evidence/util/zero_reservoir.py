"""Source-zero reservoir: b+1 = 2**e n / 3**q, H=1**e V.

If |V|=|W|, D(V)=C(W)+2**|W|, and O(V)=O(W)+q-e,
this head meets the original endpoint. The source guard is 3**q | n.
The price 2**e/3**q is the full original price.
"""
from pathlib import Path
from itertools import product
from fractions import Fraction as Q
import json
from .words import A, B, info, D1, follow
from .inverse import native_source

def decode(v, o, cap):
    w = []
    while v and len(w) <= cap:
        if v % 2:
            v -= 3 ** o
            if v < 0:
                return None
            v //= 2
            w.append('0')
        else:
            if o < 1:
                return None
            v //= 2
            o -= 1
            w.append('1')
    if v or len(w) + o > cap:
        return None
    return ''.join(w) + '1' * o

def scan(word):
    N, O, C = info(word)
    depot = C + 2 ** N
    out = []
    for j in range(N + 1):
        V = decode(depot, j, N)
        if V is None or len(V) != N:
            continue
        if not (D1(V) == depot and V.count('1') == j):
            raise ValueError('Exact evidence obligation failed')
        q = max(1, j - O)
        e = O + q - j
        while 2 ** e >= 3 ** q:
            q += 1
            e += 1
        p = Q(2 ** e, 3 ** q)
        H = '1' * e + V
        n = native_source(word, 0, q)
        b = p * n - 1
        if not (b.denominator == 1 and b > 0):
            raise ValueError('Exact evidence obligation failed')
        if not follow(int(b), H) == follow(n, word):
            raise ValueError('Exact evidence obligation failed')
        if not Q(3 ** O, 2 ** N) * Q(2 ** len(H), 3 ** H.count('1')) == p:
            raise ValueError('Exact evidence obligation failed')
        out.append(dict(word=word, V=V, q=q, e=e, p=str(p), head=H, source=str(n), donor=str(b)))
    return sorted(out, key=lambda r: r['q'])
