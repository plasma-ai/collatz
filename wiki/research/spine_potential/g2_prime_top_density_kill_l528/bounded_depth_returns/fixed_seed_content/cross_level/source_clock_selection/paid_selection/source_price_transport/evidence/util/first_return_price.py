"""Exact K=1 odd-coset minimum, full content and literal source transport.
No claimed optimum for primitive quality, no infinite-source conclusion.
"""
from shared import need, OUTPUT
import json
import sys
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from general_coset import prefixes, v2

def balanced(S, e):
    digits = []
    for _ in range(e - 1):
        d = (S + 1) % 3 - 1
        digits.append(d)
        S = (S - d) // 3
    return digits + [S]

def near_int(x):
    v = x.numerator // x.denominator
    return {v - 1, v, v + 1, v + 2}

def near_odd(x):
    return {2 * k + 1 for k in near_int((x - 1) / 2)}

def price(q, e, m, s, t):
    need(s % 2, 'first_return_price: s % 2')
    r = 2 * m * t
    S = s * (1 + 3 ** e * q) - 3 ** e * r
    return q * abs(s) + abs(r) + sum(map(abs, balanced(S, e)))

def min_s(q, e, m, t):
    c = 3 ** (e - 1)
    r = 2 * m * t
    candidates = []
    for s0 in range(1, 2 * c, 2):
        low = balanced(s0, e)[:-1]
        L = sum((d * 3 ** j for j, d in enumerate(low)))
        D0 = (s0 * (1 + 3 ** e * q) - 3 ** e * r - L) // c
        roots = [F(-s0, 2 * c), F(-D0, 2 * (1 + 3 ** e * q))]
        for root in roots:
            for u in near_int(root):
                s = s0 + 2 * c * u
                candidates.append((price(q, e, m, s, t), s, t))
    return min(candidates)

def min_t(q, e, m, s):
    c = 3 ** (e - 1)
    low = balanced(s, e)[:-1]
    L = sum((d * 3 ** j for j, d in enumerate(low)))
    D0 = (s * (1 + 3 ** e * q) - L) // c
    candidates = []
    for root in [F(0), F(D0, 6 * m)]:
        for t in near_odd(root):
            candidates.append((price(q, e, m, s, t), s, t))
    return min(candidates)

def optimum(q, e, m):
    b = 3 ** e
    s0 = min(near_odd(F(2 * b * m, 1 + b * q)), key=lambda s: price(q, e, m, s, 1))
    B0 = price(q, e, m, s0, 1)
    best = (B0, s0, 1)
    if (B0 // (2 * m) + 1) * 3 ** (e - 1) < B0 // q + 1:
        for t in range(1, B0 // (2 * m) + 1, 2):
            best = min(best, min_s(q, e, m, t))
    else:
        for s in range(1, B0 // q + 1, 2):
            best = min(best, min_t(q, e, m, s))
    need(q + 2 * m <= best[0] <= 4 * m + 4 * q + e + 1, 'first_return_price: q + 2 * m <= best[0] <= 4 * m + 4 * q + e + 1')
    return best

def data(z, T):
    ps, ys = prefixes(z, T)
    y = ys[-1]
    if y % 2:
        return None
    e = v2(y)
    q = y >> e
    b = 3 ** e
    K = v2(b * q - 1)
    if K != 1:
        return None
    k = e + 1
    N = T + k
    w = (b * q + 1) // 2
    conductor = 4 * w - 3
    aT, ET = ps[T]
    m = 3 * aT
    B, s, t = optimum(q, e, m)
    r = 2 * m * t
    U = s - 2 * 3 ** (e - 1) * r
    V = r - 3 * q * s
    cs = balanced(s * (1 + b * q) - b * r, e) + [r, -s * q]
    need(sum(map(abs, cs)) == B, 'first_return_price: sum(map(abs, cs)) == B')
    ps, ys = prefixes(z, N + 1)
    fs = [tuple((sum((cs[j] * ps[T + j + i][c] for j in range(k + 1))) for c in range(2))) for i in range(2)]
    need(fs[0][0] * z + fs[0][1] == 0 and fs[0][0] % 2, 'first_return_price: fs[0][0] * z + fs[0][1] == 0 and fs[0][0] % 2')
    need(fs[1] == (m * U, 3 * ET * U + 2 ** (T + e) * V), 'first_return_price: fs[1] == (m * U, 3 * ET * U + 2 ** (T + e) * V)')
    value = fs[1][0] * z + fs[1][1]
    need(value == -2 ** N * m * conductor * t, 'first_return_price: value == -2 ** N * m * conductor * t')
    g = gcd(*fs[1])
    need(g == m * gcd(U, conductor * t), 'first_return_price: g == m * gcd(U, conductor * t)')
    need((value - 2 ** N * m) % (2 ** (N + 1) * m) == 0, 'first_return_price: (value - 2 ** N * m) % (2 ** (N + 1) * m) == 0')
    f = tuple((v // g for v in fs[1]))
    quality = F(2 ** N, sum(map(abs, f)))
    proxy = F(aT, w * B)
    need(proxy <= F(1, 6 * w), 'first_return_price: proxy <= F(1, 6 * w)')
    need(quality <= z, 'first_return_price: quality <= z')
    return dict(z=z, T=T, e=e, q=q, w=w, a=aT, N=N, B=B, s=s, t=t, g=g, extra_content=g // m, primitive=f, Q=str(quality), proxy=str(proxy))

def small_brute():
    checks = 0
    for e in range(1, 5):
        for q in range(1, 25, 2):
            if v2(3 ** e * q - 1) != 1:
                continue
            for a in [1, 3, 9, 27]:
                m = 3 * a
                best = optimum(q, e, m)
                cap = best[0]
                brute = min(((price(q, e, m, s, t), s, t) for s in range(-cap // q - 2, cap // q + 3) if s % 2 for t in range(-cap // (2 * m) - 2, cap // (2 * m) + 3) if t % 2))
                need(best[0] == brute[0], 'first_return_price: best[0] == brute[0]')
                checks += 1
    return checks

def main():
    print('small exhaustive comparisons', small_brute(), flush=True)
    sources = [38, 61356, 69026, 4592, 6812, 397066, 695043993217074413482397858526745180]
    rows = []
    for z in sources:
        for T in range(150):
            r = data(z, T)
            if r:
                rows.append(r)
    out = OUTPUT / 'first_return_price.json'
    out.write_text(json.dumps(rows, indent=2) + '\n')
    print('literal original anchors', len(rows), flush=True)
    for z, T in [(61356, 8), (69026, 5), (4592, 0), (6812, 0), (397066, 0), (695043993217074413482397858526745180, 126), (695043993217074413482397858526745180, 133)]:
        print('control', data(z, T), flush=True)
    print('PASS', flush=True)
if __name__ == '__main__':
    main()
