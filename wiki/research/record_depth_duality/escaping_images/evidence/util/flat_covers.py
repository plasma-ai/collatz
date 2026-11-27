"""Exact author checks for the narrowed cylinder barrier and dyadic witness.

No asymptotic floor or depth assertion is inferred from this finite script.
"""
from .common import require
from itertools import product
from pathlib import Path
import json
import sys
from .forest import forest, native

def ceildiv(a, b):
    return -(-a // b)

def gap_domain_checks():
    prefix = 'BABABBABABBA'
    rows = []
    for n in range(1, 9):
        word = prefix[:n]
        survivors = []
        for d in range(3 ** n):
            x = d
            for letter in word:
                if letter == 'A':
                    if x % 3:
                        break
                    x = 2 * x // 3
                else:
                    x = (4 * x + 1) // 3
            else:
                survivors.append(d)
        require(len(survivors) == 3 ** word.count('B'), 'certificate obligation')
        rows.append(dict(word=word, modulus=3 ** n, survivors=len(survivors)))
    require(native(3, 1, 3) == 5 and native(3, 1, 6) == 3, 'certificate obligation')
    require(native(3, 1, 5) == 8 and (4 * 5 + 1) // 3 == 7, 'certificate obligation')
    return rows

def cylinder_family(j):
    Q = 9 ** j
    q = (24 * Q - 1).bit_length()
    Y = 1 << q
    low = ceildiv(2 * Y, 3)
    high = (3 * Y - 1) // 4
    sources = set()
    maps = set()
    for digits in product((7, 10), repeat=j):
        P, den, C = (1, 1, 0)
        for digit in digits:
            P, den, C = (8 * P, 9 * den, 8 * C + digit * den)
        require(den == Q, 'certificate obligation')
        r = C * pow(P, -1, Q) % Q
        if r % 2 == 0:
            r += Q
        root = r + 2 * Q * ceildiv(low - r, 2 * Q)
        require(low <= root <= high, 'certificate obligation')
        require(root % 2 == 1 and native(3, 1, root) >= Y, 'certificate obligation')
        x = root
        path = [x]
        for digit in digits:
            for letter in 'OEO' if digit == 7 else 'OOE':
                nxt = 2 * x if letter == 'E' else (2 * x - 1) // 3
                require(native(3, 1, nxt) == x, 'certificate obligation')
                require(0 < nxt < Y, 'certificate obligation')
                x = nxt
                path.append(x)
        require(x == (P * root - C) // Q, 'certificate obligation')
        require(len(set(path)) == len(path) == 3 * j + 1, 'certificate obligation')
        require(root not in sources, 'certificate obligation')
        sources.add(root)
        maps.add((P, Q, C))
    require(len(maps) == len(sources) == 2 ** j, 'certificate obligation')
    return dict(j=j, q=q, Y=Y, depth=3 * j, distinct_words=2 ** j, least_root=min(sources), largest_root=max(sources))

def dyadic_witness(q, b, m):
    large = forest(3, 1, 1 << q)
    small = forest(3, 1, 1 << q - 1)
    S = {x for x in large[3] if large[1][x] >= m + b}
    U = {x for x in small[3] if small[1][x] >= m}
    low_new = sorted((x for x in S - U if x < 1 << q - 1))
    witnesses = []
    for v in low_new[:3]:
        x = large[2][v]
        path = [x]
        while x != v:
            x = native(3, 1, x)
            path.append(x)
        require(len(path) - 1 == large[1][v], 'certificate obligation')
        require(max(path) < 1 << q, 'certificate obligation')
        require(large[1][v] >= m + b, 'certificate obligation')
        witnesses.append(dict(v=v, large_height=large[1][v], small_height=small[1][v] if small[0][v] == 3 else None, path=path))
    return dict(q=q, b=b, m=m, large_count=len(S), small_count=len(U), intersection=len(S & U), new_lower_vertices=low_new, large_vertices=sorted(S), small_vertices=sorted(U), witnesses=witnesses)
