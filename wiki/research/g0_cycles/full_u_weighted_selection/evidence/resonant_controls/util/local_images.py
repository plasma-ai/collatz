"""Exact same-source ordinary local windows for all four prime images.

This tests local compatibility only. The endpoints are deliberately not
identified; no ordinary cyclic source is claimed.
"""
from support import need
import json
from math import gcd
from fractions import Fraction as F
from pathlib import Path
from arithmetic import GSTAR, rho, BASE
row = json.loads((BASE / 'assets/template.json').read_text())
good = next((s['maximal_good'] for s in row['spectra'] if not s['boxed']))
images = []
for d in (11, 13, 191, 36791):
    e = next((e for e in good if e['modulus'] % (GSTAR // d) == 0))
    R = rho(e['word']) + row['c']
    u = R // (GSTAR // d)
    need(gcd(u, d) == 1 and u % 2 == 0, 'gcd(u, d) == 1 and u % 2 == 0')
    images.append((d, u, e['word']))
ls = [4, 5, 4, 6, 4, 4, 5]
P, T, a = (1, 0, 0)
for l in ls:
    P, T, a = (3 ** (21 + l) * P, 3 ** (21 + l) * T + 2 ** (a + l) * GSTAR, a + 36 + l)
modulus = 2 ** (a + 4)
base = -T * pow(P, -1, modulus) % modulus
N = base + modulus * ((1 - base) * pow(modulus, -1, GSTAR) % GSTAR)
need(N > 0 and N % GSTAR == 1, 'N > 0 and N % GSTAR == 1')
start = N
sign = 1
physical_steps = 0
for l in ls:
    Nn = F(3 ** (21 + l) * N + 2 ** l * GSTAR, 2 ** (36 + l))
    need(Nn.denominator == 1 and N & -N == 2 ** l, 'Nn.denominator == 1 and N & -N == 2 ** l')
    S = F(848 * N - 5)
    states = [[sign * 2, sign * 3]] * l + [[sign * h, sign * u] for h, u in row['states']]
    alpha = [1] * l + row['alpha']
    for i, e in enumerate(alpha):
        h, u = states[i]
        hn, un = states[i + 1]
        Sn = (3 * S + 1 + 2 ** abs(h)) / 2 ** e
        x = (S + u) / 2 ** (max(-h, 0) + 1)
        xx = (S - u) / 2 ** (max(h, 0) + 1)
        xn = (Sn + un) / 2 ** (max(-hn, 0) + 1)
        xxn = (Sn - un) / 2 ** (max(hn, 0) + 1)
        es = [e + max(-hn, 0) - max(-h, 0), e + max(hn, 0) - max(h, 0)]
        for cur, nxt, ee in [(x, xn, es[0]), (xx, xxn, es[1])]:
            need(cur > 0 and nxt > 0 and (cur.denominator == nxt.denominator == 1), 'cur > 0 and nxt > 0 and (cur.denominator == nxt.denominator == 1)')
            need(int(cur) % 2 == int(nxt) % 2 == 1 and (3 * cur + 1) / 2 ** ee == nxt, 'int(cur) % 2 == int(nxt) % 2 == 1 and (3 * cur + 1) / 2 ** ee == nxt')
            physical_steps += 1
        S = Sn
    need(S + 5 == 848 * Nn, 'S + 5 == 848 * Nn')
    for d, u, w in images:
        Y = u * N - d
        need(Y > 0 and Y % 2 and (gcd(Y, d) == 1), 'Y > 0 and Y % 2 and (gcd(Y, d) == 1)')
        for e in [1] * l + w:
            v = 3 * Y + d
            need(v & -v == 2 ** e, 'v & -v == 2 ** e')
            Y = v // 2 ** e
            need(Y > 0 and Y % 2 and (gcd(Y, d) == 1), 'Y > 0 and Y % 2 and (gcd(Y, d) == 1)')
        need(Y == u * Nn - d, 'Y == u * Nn - d')
    N = int(Nn)
    sign = -sign
need(N != start, 'N != start')
print('Simultaneous ordinary local images pass:', len(ls), 'blocks,', physical_steps, 'physical steps; no cyclic closure.')
for p in (5, 7, 11):
    for k in (1, 2, 3):
        g = p ** k

        def truncated_v(x):
            for j in range(k):
                if x % p:
                    return j
                x //= p
            return k
        for x in range(g):
            y = (3 ** 7 * x + 2 ** 4 * g) * pow(2 ** 13, -1, g) % g
            need(truncated_v(x) == truncated_v(y), 'truncated_v(x) == truncated_v(y)')
print('Truncated valuation invariance passes prime powers through exponent three.')
for mul, f, cycle in [(3, -1, [5, 7]), (3, -1, [17, 25, 37, 55, 41, 61, 91]), (5, 1, [13, 33, 83]), (5, 1, [17, 43, 27]), (3, 1, [-5, -7])]:
    es = []
    for x, y in zip(cycle, cycle[1:] + cycle[:1]):
        q = mul * x + f
        e = (q & -q).bit_length() - 1
        need(q // 2 ** e == y, 'q // 2 ** e == y')
        es.append(e)
    print('native control', mul, f, cycle, 'exponents', es)
