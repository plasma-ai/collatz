"""Exact finite tests of the inherited parity-image transfer.

No assertion here is uniform in H. Moment ratios are exact rational numbers;
decimal displays are diagnostics. Every sampled guard uses the original z.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from math import comb, log2
from pathlib import Path
import json
import sys

def step(x, a=3, b=1):
    return (a * x + b) // 2 if x & 1 else x // 2

def window(x, a=3, b=1):
    k = max(1, x.bit_length() - 1)
    o = 0
    y = x
    for _ in range(k):
        o += y & 1
        y = step(y, a, b)
    return (y, k, o)

def valuation(x, p):
    n = 0
    while x % p == 0:
        x //= p
        n += 1
    return n

def image_transfer(H):
    f = Counter({(0, 0): 1})
    for j in range(H):
        nxt = Counter()
        for (o, b), mult in f.items():
            for t in (0, 1):
                y = b + t * 3 ** o
                nxt[o + (y & 1), step(y)] += mult
        f = nxt
        if not sum(f.values()) == 2 ** (j + 1):
            raise ValueError('Failed mathematical obligation: sum(f.values()) == 2 ** (j + 1)')
    direct = Counter()
    for a in range(2 ** H):
        x = a
        o = 0
        for _ in range(H):
            o += x & 1
            x = step(x)
        direct[o, x] += 1
    if not direct == f:
        raise ValueError('Failed mathematical obligation: direct == f')
    if not all((sum((n for (o, _), n in f.items() if o == s)) == comb(H, s) for s in range(H + 1))):
        raise ValueError('Failed mathematical obligation: all((sum((n for (o, _), n in f.items() if o == s)) == comb(H, s) for s in range(H + 1)))')
    return dict(H=H, states=len(f), sources=2 ** H, largest_multiplicity=max(f.values()))

def moments(H):
    hist = defaultdict(Counter)
    alive_hist = defaultdict(Counter)
    counts = [2 ** H, 0, 0]
    relaxed = 0
    weighted = [0.0, 0.0, 0.0]
    cache = {}
    boundary = None
    for z in range(2 ** H, 2 ** (H + 1)):
        y, k, o = window(z)
        if not k == H:
            raise ValueError('Failed mathematical obligation: k == H')
        if y not in cache:
            cache[y] = window(y)
        v, k2, o2 = cache[y]
        hist[o][k2, o2] += 1
        wz = 2.0 ** (1.4 * valuation(z + 1, 3)) * (z + 1) ** (-1.75)
        weighted[0] += wz
        if 2 * y > z:
            counts[1] += 1
            weighted[1] += wz
            alive_hist[o][k2, o2] += 1
            if 2 * v > z:
                counts[2] += 1
                weighted[2] += wz
        if y > 2 ** (H - 1) and v > 2 ** (H - 1):
            relaxed += 1
        if boundary is None and 2 * y > z:
            u = z
            for i in range(H):
                u = step(u)
                if 2 * u <= z:
                    boundary = dict(z=z, first_crossing=i + 1, crossing=u, endpoint=y)
                    break
    out = []
    for o, h in sorted(hist.items()):
        n = sum(h.values())
        m = sum((Fraction(c * 2 ** (s + k), 3 ** k) for (k, s), c in h.items()), Fraction()) / n
        m15 = sum((Fraction(c * 3 ** s * 2 ** (2 * k - s), 5 ** k) for (k, s), c in h.items()), Fraction()) / n
        ah = alive_hist[o]
        an = sum(ah.values())
        am = sum((Fraction(c * 2 ** (s + k), 3 ** k) for (k, s), c in ah.items()), Fraction()) / an if an else None
        out.append(dict(o=o, count=n, ratio=str(m), ratio_float=float(m), ratio15=str(m15), ratio15_float=float(m15), surviving=an, survivor_ratio=str(am), survivor_ratio_float=float(am) if am else None))
    return dict(H=H, counts=counts, relaxed_count=relaxed, weighted_survival=[v / weighted[0] for v in weighted], ordinary_crossing_boundary=boundary, conditional=out)

def main():
    data = {'transfer': [image_transfer(H) for H in range(1, 13)], 'bands': [moments(H) for H in range(8, int(sys.argv[2]) + 1)]}
    Path(sys.argv[1]).write_text(json.dumps(data, indent=2) + '\n')
    for d in data['bands']:
        H = d['H']
        rows = [(q['o'], round(q['ratio_float'], 5), q['count']) for q in d['conditional'] if 0.59 * H <= q['o'] <= 0.75 * H]
        print(H, d['counts'], 'relaxed', d['relaxed_count'], 'near critical', rows, flush=True)
    print('last transfer', data['transfer'][-1])
    print('ordinary crossing', data['bands'][-1]['ordinary_crossing_boundary'])
if __name__ == '__main__':
    main()
