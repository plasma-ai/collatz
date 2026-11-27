"""Exact arithmetic for the stated finite source-selection tests."""

from __future__ import annotations

from bisect import bisect_left
from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations_with_replacement

from tools.core.exactlog import log2_enclosure


def need(condition, message):
    if not condition:
        raise ValueError(message)


def numerators(word, multiplier=3):
    need(bool(word) and all(isinstance(a, int) and a > 0 for a in word), 'word domain')
    D = 2 ** sum(word) - multiplier ** len(word)
    C = P = 0
    for a in word:
        C = multiplier * C + 2**P
        P += a
    cs = [C]
    for a in word[:-1]:
        value = multiplier * cs[-1] + D
        need(value % 2**a == 0, 'rotated numerator division')
        cs.append(value // 2**a)
    need(multiplier * cs[-1] + D == cs[0] * 2 ** word[-1], 'full literal closure')
    need(all(c % 2 for c in cs), 'odd phase numerators')
    return D, cs


def strip(value, primes=(2, 3)):
    need(value != 0, 'numerical nonvanishing')
    value = abs(value)
    vals = []
    for prime in primes:
        count = 0
        while value % prime == 0:
            value //= prime
            count += 1
        vals.append(count)
    return value, vals


def factors(word, length):
    need(0 < length <= len(word), 'factor length domain')
    doubled = bytes(word) * 2
    return len({doubled[i : i + length] for i in range(len(word))})


def pools(cs, D, p, adaptive):
    order = sorted(range(len(cs)), key=lambda i: cs[i])
    triple = order[:64]
    pair = triple
    if adaptive:
        at = bisect_left([2 * cs[i] for i in order], 3 * cs[triple[32]])
        start = max(0, min(len(cs) - 256, at - 128))
        pair = order[start : start + 256]
    q = 3**p
    scale = q * D
    table = {}
    for i, j in combinations_with_replacement(pair, 2):
        S = cs[i] + cs[j]
        table.setdefault((S % q, S // scale), (i, j, S))
    occupied = set()
    hits = []
    count = 0
    for i, j, k in combinations_with_replacement(triple, 3):
        S = cs[i] + cs[j] + cs[k]
        cell = S % q, S // scale
        occupied.add(cell)
        if cell not in table:
            continue
        a, b, T = table[cell]
        N = S - T
        need(N % 2 == 1 and N % q == 0 and abs(N) < scale, 'five-term cell witness')
        core, vals = strip(N)
        need(core < D, 'full-divisor five-term strictness')
        count += 1
        if len(hits) < 4:
            hits.append(dict(phases=[i, j, k, a, b], valuations=vals))
    low = min(2 * min(cs[i] for i in pair), 3 * min(cs[i] for i in triple)) // scale
    high = max(2 * max(cs[i] for i in pair), 3 * max(cs[i] for i in triple)) // scale
    return dict(
        p=p,
        adaptive=adaptive,
        count=count,
        witnesses=hits,
        pair_cells=len(table),
        triple_cells=len(occupied),
        containing_cells=q * (high - low + 1),
    )


def next_odd(x, multiplier=3, forcing=1):
    y = multiplier * x + forcing
    need(y > 0, 'positive image')
    a = (y & -y).bit_length() - 1
    return y >> a, a


def cycles(vertices, multiplier=3, forcing=1):
    vertices = set(vertices)
    done = set()
    result = []
    for start in sorted(vertices):
        if start in done:
            continue
        path, at = [], {}
        x = start
        while x in vertices and x not in at and x not in done:
            at[x] = len(path)
            path.append(x)
            x = next_odd(x, multiplier, forcing)[0]
        if x in at:
            cycle = path[at[x] :]
            j = cycle.index(min(cycle))
            result.append(cycle[j:] + cycle[:j])
        done.update(path)
    return sorted(result)


def project(cs, D, prime, multiplier=3, forcing=1):
    result = []
    for p in range(1, 10):
        q = prime**p
        inv = pow(D, -1, q)
        ys = [c % q * inv % q for c in cs]
        ys = [y if y % 2 else y + q for y in ys]
        aligned = sum(
            next_odd(y, multiplier, forcing)[0] == ys[(i + 1) % len(ys)]
            for i, y in enumerate(ys)
        )
        result.append(
            dict(
                p=p,
                q=q,
                vertices=len(set(ys)),
                aligned_edges=aligned,
                cycles=cycles(ys, multiplier, forcing),
            )
        )
    return result


def arc_maximum(m, width):
    lo, hi = log2_enclosure(3, 80)
    pts = []
    for j in range(m + 1):
        a, b = j * lo, j * hi
        integer = a // 1
        need(b // 1 == integer, 'certified fractional part')
        pts.append((a - integer, b - integer, j))
    pts.sort()
    need(all(pts[i][1] < pts[i + 1][0] for i in range(m)), 'certified cyclic ordering')
    n = len(pts)
    pts += [(a + 1, b + 1, j) for a, b, j in pts]
    best = end = 0
    for start in range(n):
        end = max(end, start)
        while end < start + n:
            lower = pts[end][0] - pts[start][1]
            upper = pts[end][1] - pts[start][0]
            if upper < width:
                end += 1
            else:
                need(lower > width, 'certified arc endpoint separation')
                break
        best = max(best, end - start)
    need(lo > Fraction(79, 50), 'elementary logarithm bound')
    return best


@cache
def compare(u, v):
    if u < 0:
        return -compare(-u, -v)
    if v < 0:
        return 1
    a, b = 3**u, 2**v
    return (a > b) - (a < b)


def strip_count(length, numerator, denominator):
    states = {((0, 0), (0, 0)): 1}
    for _ in range(length):
        nxt = defaultdict(int)
        for (current, extent), count in states.items():
            for a in (1, 2, 3):
                z = current[0] + 1, current[1] + a
                if compare(*z) < 0:
                    nc = 0, 0
                    nr = extent[0] - z[0], extent[1] - z[1]
                else:
                    nc = z
                    nr = (
                        z if compare(z[0] - extent[0], z[1] - extent[1]) > 0 else extent
                    )
                if compare(denominator * nr[0], denominator * nr[1] + numerator) < 0:
                    nxt[nc, nr] += count
        states = nxt
    return sum(states.values())
