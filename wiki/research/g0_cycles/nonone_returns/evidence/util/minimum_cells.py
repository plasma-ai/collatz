"""Complete small-denominator cells using an exact cycle-minimum bound."""

from __future__ import annotations

from math import gcd

from .closed_arithmetic import rho, src_counts, src_cycle_w
from .extension_support import require


def cap(k, a, q):
    """First integer B with (3B+q)^k < 2^a B^k."""
    high = 1
    while (3 * high + q) ** k >= 2**a * high**k:
        high *= 2
    low = 0
    while high - low > 1:
        mid = (high + low) // 2
        if (3 * mid + q) ** k < 2**a * mid**k:
            high = mid
        else:
            low = mid
    return high


def cell(k, a, q):
    bound = cap(k, a, q)
    hits = []
    for initial in range(1, bound, 2):
        n = initial
        word = []
        total = 0
        for _ in range(k):
            z = 3 * n + q
            e = (z & -z).bit_length() - 1
            total += e
            n = z >> e
            word.append(e)
            if total > a:
                break
        if n == initial and len(word) == k and total == a:
            require(
                rho(word) * q == initial * (2**a - 3**k),
                'complete integer cell closure',
            )
            hits.append(word)
    return bound, hits


def run():
    cases = [
        ('011121101211', 2, 127, 727, None),
        ('011121101211', 3, 1753, 10029, [1] * 7 + [2, 1, 4, 1, 5]),
        ('011121101211', 4, 1, None, None),
        ('011121101211', 6, 1, None, None),
        ('011121101211', 12, 1, None, None),
        ('000112001220011001', 3, 95, 262, None),
        ('000112001220011001', 4, 4759, 13090, [1] * 6 + [2, 1, 2, 1, 2, 7]),
    ]
    for source, r, expected_q, expected_cap, target in cases:
        labels = list(map(int, source))
        k, a = src_counts(labels)
        delta = 2**a - 3**k
        q = src_cycle_w(labels)[0].denominator
        g = delta // q
        small = 2 ** (a // r) - 3 ** (k // r)
        gr = g // gcd(g, delta // small)
        require(gr == small // gcd(q, small), 'all-prime proper-divisor identity')
        permitted = gcd(q, small)
        require(permitted == expected_q, 'exact permitted denominator')
        bound, hits = cell(k // r, a // r, permitted)
        if expected_cap is not None:
            require(bound == expected_cap, 'exact integer minimum bound')
        if target is None:
            require(not hits, 'complete empty target cell')
        else:
            require(
                target in hits and rho(target) % gr == 0,
                'displayed complete-conductor cell witness',
            )
