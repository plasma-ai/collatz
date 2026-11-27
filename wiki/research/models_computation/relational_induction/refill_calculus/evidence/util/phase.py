"""Finite certificate for the all-even-work short-refill obstruction of L8239."""

from fractions import Fraction
import json
from .common import CYCLE5, CYCLE17, OUT, S, require
from functools import cache
from math import log


def run():

    @cache
    def F(p):
        v = (p - 1) ** 4
        h = int(4 * log(p - 1) / log(1.5))
        while 3 ** (h + 1) <= v * 2 ** (h + 1):
            h += 1
        while 3**h > v * 2**h:
            h -= 1
        return h

    DELTA = {
        2: 6,
        3: 3,
        4: 3,
        6: 1,
        11: 1,
        18: 1,
        16: 1,
        8: 1,
        9: 1,
        13: 1,
        19: 1,
        28: 1,
        14: 1,
    }

    def G(p):
        return F(p) + DELTA.get(p, 0)

    ends = []
    stack = [(97711, 13, 0, '')]
    nodes = 0
    early = None
    while stack:
        N, dd, qq, W = stack.pop()
        nodes += 1
        if dd == 0:
            ends.append((N, qq, W))
            continue
        ratio = Fraction(3 ** (115 - qq) * 2 ** (13 - dd), 2**181)
        early = ratio if early is None else min(early, ratio)
        stack.append((N, dd - 1, qq, W + 'E'))
        if (N + 2 ** (dd - 1)) % 3 == 0:
            stack.append(((N + 2 ** (dd - 1)) // 3, dd - 1, qq + 1, W + 'O'))
    require(nodes == 267 and len(ends) == 73, 'phase: nodes == 267 and len(ends) == 73')
    require(
        not any((p in (1, 5, 7, 10) for p, _, _ in ends)),
        'phase: not any((p in (1, 5, 7, 10) for p, _, _ in ends))',
    )
    require(
        early >= Fraction(3, 2) * Fraction(3**106, 2**168),
        'phase: early >= Fraction(3, 2) * Fraction(3 ** 106, 2 ** 168)',
    )
    for q0 in range(2, 100):
        if q0 not in (1, 5, 7, 10) and S(q0) not in (1, 5, 7, 10):
            require(
                G(q0) - G(S(q0)) <= (-4 if q0 % 2 else 7),
                'phase: G(q0) - G(S(q0)) <= (-4 if q0 % 2 else 7)',
            )
    roots = {p for p, _, _ in ends}
    cycle = set(CYCLE17)
    B = 100000
    cycles_seen = set()
    by_depth = {p: {} for p in roots}
    for h in range(2, B + 1):
        if h in (5, 7, 10):
            continue
        p = h
        k = 0
        seen = set()
        v = G(h)
        while p not in seen and p != 1:
            if p in roots:
                by_depth[p][k] = min(by_depth[p].get(k, v), v)
            seen.add(p)
            k += p % 2
            p = S(p)
            if len(seen) > 100000:
                raise AssertionError('unresolved trace')
        if p != 1:
            cc = []
            y = p
            while y not in cc:
                cc.append(y)
                y = S(y)
            cyc = frozenset(cc[cc.index(y) :])
            cycles_seen.add(tuple(sorted(cyc)))
            require(
                cyc in (frozenset(CYCLE5), frozenset(CYCLE17)),
                'phase: cyc in (frozenset(CYCLE5), frozenset(CYCLE17))',
            )
    print('depth certificates ready; terminal cycles', sorted(cycles_seen), flush=True)
    best = (Fraction(10**20), None)
    rows = []
    for p, q, W in ends:
        if p % 3 == 0:
            ratio = Fraction(3 ** (115 - q), 2**168)
            record = (ratio, (p, q, 'dead'))
        else:
            record = (Fraction(10**20), None)
            for t in range(7):
                kmin = 114 - q - t
                vals = [
                    v
                    for k, v in by_depth[p].items()
                    if k % 7 == kmin % 7 and (p in cycle or k >= kmin)
                ]
                gmin = min([F(B + 1)] + vals)
                E = (4 * (114 - q - t) + gmin - G(p) + 6) // 7
                require(E >= 0, 'phase: E >= 0')
                ratio = Fraction(3 ** (t + 1) * 2 ** (114 - q - t + E), 2**168)
                if ratio < record[0]:
                    record = (ratio, (p, q, t, gmin, G(p), E))
        if p % 3:
            require(record[0] >= Fraction(9, 8), 'phase: record[0] >= Fraction(9, 8)')
        rows.append([str(record[0]), record[1]])
        if record[0] < best[0]:
            best = record
    baseline = (Fraction(10**20), None)
    for p, q, W in ends:
        if p % 3 == 0:
            continue
        g = 114 - q
        for kk in range(g + 1):
            vals = [
                v
                for k, v in by_depth[p].items()
                if (k == kk if p not in cycle else k <= kk and k % 7 == kk % 7)
            ]
            gmin = min([F(B + 1)] + vals)
            E = max(0, (4 * kk + gmin - G(p) + 6) // 7)
            ratio = Fraction(3 ** (g - kk + 1) * 2 ** (kk + E), 2**168)
            if ratio < baseline[0]:
                baseline = (ratio, (p, q, kk, g - kk, gmin, G(p), E))
    print(
        'r15 all remaining odd budgets bound',
        str(baseline[0]),
        float(baseline[0]),
        baseline[1],
        flush=True,
    )
    require(baseline[0] >= Fraction(9, 8), 'phase: baseline[0] >= Fraction(9, 8)')
    require(
        best[0] == Fraction(3**106, 2**168) > Fraction(501, 500),
        'phase: best[0] == Fraction(3 ** 106, 2 ** 168) > Fraction(501, 500)',
    )
    epsilon = Fraction(97711 - 8192, 3**114) + Fraction(1, 2**101)
    require(epsilon < Fraction(1, 1000), 'phase: epsilon < Fraction(1, 1000)')
    print(
        'uniform r>=15 coefficient lower bound',
        str(best[0]),
        float(best[0]),
        best[1],
        flush=True,
    )
    (OUT / 'depth_phase.json').write_text(
        json.dumps(
            {
                'B': B,
                'best': [str(best[0]), best[1]],
                'rows': rows,
                'baseline': [str(baseline[0]), baseline[1]],
            },
            indent=2,
        )
        + '\n'
    )
