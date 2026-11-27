"""Check all paid repetitions in the retained finite filter library.

Every evaluated source is unchanged across the complete available endpoint.
The exceptional affine source is checked explicitly, including a zero difference.
"""

import random
from fractions import Fraction as Q
from itertools import product

from .filter_checks import R, cylinder, native, need


def coefficients():
    out = [(1,)]
    for d in range(1, 5):
        out.extend((1,) + c for c in product((-1, 0, 1), repeat=d) if c[-1])
    out.append((-208, 87, 87))
    return out


def tail_norm(c):
    vals, u = [], Q(0)
    for v in c:
        u = (8 * u + v) / 9
        vals.append(u)
    return sum(map(abs, vals[:-1])) + 9 * abs(vals[-1])


def evaluate(g, wanted=None):
    vals, bits = native(g)
    if wanted is not None:
        need(bits[: len(wanted)] == wanted, "unchanged prescribed cylinder source")
    L = len(bits)
    powers = [R**i for i in range(L + 1)]
    b = [Q(0)]
    for e in bits:
        b.append((9 * b[-1] + e) / 8)
    counts = dict(repetitions=0, zero_differences=0, positive_floors=0)
    best, zero_example = None, None
    for c in coefficients():
        d = len(c) - 1
        if d + 2 > L:
            continue
        cp = sum(c[j] * powers[j] for j in range(d + 1))
        need(cp != 0, "filter nonzero at 9/8")
        U = tail_norm(c)
        Av = [sum(c[j] * vals[n + j] for j in range(d + 1)) for n in range(L - d + 1)]
        s = [sum(c[j] * bits[n + j] for j in range(d + 1)) for n in range(L - d)]
        need(all(8 * Av[n + 1] - 9 * Av[n] == s[n] for n in range(len(s))), "complete exact filtered recurrence")
        for u in range(len(s)):
            for v in range(u + 1, len(s)):
                m = 0
                while v + m < len(s) and s[u + m] == s[v + m]:
                    m += 1
                if not m:
                    continue
                counts["repetitions"] += 1
                diff = Av[v] - Av[u]
                need(diff % 8**m == 0, "repetition divisibility includes last available endpoint")
                scale = cp * (powers[v] - powers[u])
                offset = sum(c[j] * (b[v + j] - b[u + j]) for j in range(d + 1))
                need(diff == scale * g + offset, "one original source affine difference")
                exceptional = -offset / scale
                if diff == 0:
                    counts["zero_differences"] += 1
                    need(exceptional == g, "exact source exception retained")
                    if zero_example is None:
                        zero_example = dict(c=c, u=u, v=v, m=m, exceptional_source=str(exceptional))
                    continue
                lower = (8**m - 2 * U) / abs(scale) - 1
                need(lower < g, "full tail-norm and scalar-price source bound")
                if lower > 0:
                    counts["positive_floors"] += 1
                    if best is None or lower > Q(best["floor"]):
                        best = dict(c=c, u=u, v=v, m=m, floor=str(lower), scale=str(scale), U=str(U), exceptional_source=str(exceptional), difference=diff)
    return dict(g=g, word="".join(map(str, bits)), length=L, counts=counts, best=best, zero_example=zero_example)


def check():
    rng = random.Random(378205)
    bits = [1, 1]
    for _ in range(94):
        bits.append(1 if bits[-2:] == [0, 0] else rng.randrange(2))
    sources = [5568, 9664, 434769975929407, 984228754703373248, cylinder(bits)]
    out = dict(filters=len(coefficients()), rows=[evaluate(g) for g in sources])
    need(any(r["counts"]["zero_differences"] for r in out["rows"]), "zero-source exceptions actually exercised")
    need(all(r["best"] is not None for r in out["rows"]), "positive paid certificate on each sample")
    need(out['filters'] == 82 and out['rows'][-1]['length'] == 98,
         'complete filter library and finite long-source lifetime')
    best = out['rows'][-1]['best']
    need(best['c'] == (1, 0, 0, 0, 1) and (best['u'], best['v'], best['m']) == (6, 7, 14),
         'best tested long-source certificate at its exact endpoints')
    need(best['floor'] == '12592977287639046134821/1887855579'
         and best['exceptional_source'] == '-2997349201/5663566737',
         'retained rational price and exceptional source')
