"""Exact finite subset dominance and complete two-prime residue searches.

All lists are in strictly increasing slope order. A point is
(slope numerator, forcing numerator, value numerator, occurrence mask).
"""

from __future__ import annotations

from bisect import bisect_right
from itertools import combinations

from gmpy2 import mpz

from .exact import affine, core_numerator, require, valuation


def points(word, numerators, start, length, max_size=None, multiplier=3, force=1):
    us, vs, total = affine(word, length, start, multiplier, force)
    if max_size is None:
        out = [(0, 0, 0, 0)]
        for j, (u, v) in enumerate(zip(us, vs)):
            n = numerators[(start + j) % len(numerators)]
            out += [(a + u, b + v, t + n, mask | (1 << j)) for a, b, t, mask in out]
    else:
        out = []
        for size in range(max_size + 1):
            for inds in combinations(range(length), size):
                out.append(
                    (
                        sum(us[j] for j in inds),
                        sum(vs[j] for j in inds),
                        sum(numerators[(start + j) % len(numerators)] for j in inds),
                        sum(1 << j for j in inds),
                    )
                )
    out.sort()
    require(all(a[0] < b[0] for a, b in zip(out, out[1:])), 'distinct subset slopes')
    return out, total


def height(ps):
    tails = []
    for _, forcing, _, _ in ps:
        index = bisect_right(tails, forcing)
        if index == len(tails):
            tails.append(forcing)
        else:
            tails[index] = forcing
    return len(tails)


def minimum_gap(ps, colors=None):
    """Dominance minimum, optionally requiring different binary colors."""
    ranks = {b: j + 1 for j, b in enumerate(sorted({p[1] for p in ps}))}
    trees = [[None] * (len(ranks) + 1) for _ in range(2 if colors else 1)]
    answer = None
    for _, b, n, mask in ps:
        color = colors[mask] if colors else 0
        tree = trees[1 - color] if colors else trees[0]
        j, previous = ranks[b], None
        while j:
            item = tree[j]
            if item is not None and (previous is None or item[0] > previous[0]):
                previous = item
            j -= j & -j
        if previous is not None:
            difference = n - previous[0]
            require(difference > 0, 'positive shared-value dominance gap')
            if answer is None or difference < answer[0]:
                answer = difference, previous[1], mask
        tree, j = trees[color], ranks[b]
        while j < len(tree):
            if tree[j] is None or n > tree[j][0]:
                tree[j] = n, mask
            j += j & -j
    return answer


def gap(ps, modulus=1):
    buckets = {}
    for point in ps:
        buckets.setdefault(point[2] % modulus, []).append(point)
    candidates = [
        g
        for bucket in buckets.values()
        if len(bucket) > 1
        if (g := minimum_gap(bucket)) is not None
    ]
    return min(candidates, default=None)


def common_valuation(ps, prime):
    base, exponent, modulus = ps[0][2], None, None
    for point in ps[1:]:
        difference = point[2] - base
        if not difference or (modulus is not None and difference % modulus == 0):
            continue
        exponent = valuation(difference, prime)
        if exponent == 0:
            return 0
        modulus = mpz(prime) ** exponent
    return exponent


def search(ps, denominator):
    """Find a comparable subunit-core pair; no valuation cutoff is used."""
    require(
        denominator > 0 and denominator % 2 and denominator % 3,
        'positive denominator prime to six',
    )

    def ternary(part, a, colors):
        if len({colors[p[3]] for p in part}) < 2:
            return None
        b = common_valuation(part, 3)
        if b is None:
            return None
        candidate = minimum_gap(part, colors)
        if candidate is None:
            return None
        if candidate[0] < denominator * 2**a * 3**b:
            return candidate
        groups = [[], [], []]
        power = mpz(3) ** b
        for point in part:
            groups[point[2] // power % 3].append(point)
        for child in groups:
            if len(child) > 1:
                hit = ternary(child, a, colors)
                if hit is not None:
                    return hit
        return None

    def binary(part):
        a = common_valuation(part, 2)
        if a is None:
            return None
        colors = {p[3]: int(p[2] >> a & 1) for p in part}
        hit = ternary(part, a, colors)
        if hit is not None:
            return hit
        groups = [[], []]
        for point in part:
            groups[colors[point[3]]].append(point)
        for child in groups:
            if len(child) > 1:
                hit = binary(child)
                if hit is not None:
                    return hit
        return None

    result = binary(ps)
    if result is not None:
        require(0 < core_numerator(result[0]) < denominator, 'detector core')
    return result
