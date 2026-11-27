from collections import Counter, deque
from math import gcd
from fractions import Fraction as F
from checking import need
P = (1, 1, 0)
WORDS = [(1,) * a + (1, 0) * b for a in (1, 2) for b in (1, 2)]

def native_cycles(b):
    resolved = set()
    cycles = set()
    for start in range(1, 6 * b, 2):
        path, where = ([], {})
        x = start
        while x > 0 and x not in resolved and (x not in where):
            need(len(path) < 100000 and x.bit_length() < 4096, ('unresolved native orbit', b, start))
            where[x] = len(path)
            path.append(x)
            x = (3 * x - b) // 2 if x & 1 else x // 2
        if x in where:
            cyc = path[where[x]:]
            k = sum((z & 1 for z in cyc))
            if 3 * k == 2 * len(cyc):
                cut = cyc.index(min(cyc))
                cycles.add(tuple(cyc[cut:] + cyc[:cut]))
        resolved.update(path)
    return sorted(cycles)

def emit(a, b, state, word):
    d, m = state
    output = []
    for e in word:
        f = e + m & 1
        dn = d + e - f
        if d >= 0:
            raw = 3 ** e * m + b * 3 ** dn * f - a * e if dn >= 0 else 3 * m + b - 3 * a * e
        else:
            raw = 3 ** f * m + b * f - a * 3 ** (-dn) * e
        need(raw % 2 == 0, 'raw % 2 == 0')
        d, m = (dn, raw // 2)
        output.append(f)
    return ((d, m), tuple(output))

def affine(a, b, state):
    d, m = state
    return (F(a, b) / F(3) ** d, F(m, b * 3 ** max(d, 0)))

def check_row(a, b, state, word):
    end, out = emit(a, b, state, word)
    l, c = affine(a, b, state)
    sl, sc, tl, tc = (F(1), F(0), F(1), F(0))
    for e, f in zip(word, out):
        sl, sc = (3 ** e * sl / 2, (3 ** e * sc + e) / 2)
        tl, tc = (3 ** f * tl / 2, (3 ** f * tc + f) / 2)
    le, ce = affine(a, b, end)
    need(le * sl == tl * l and le * sc + ce == tl * c + tc, 'le * sl == tl * l and le * sc + ce == tl * c + tc')
