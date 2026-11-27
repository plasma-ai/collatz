"""Complete pair certificate from exact prime-adic residues and real bounds."""

from shared_exact import need, OUTPUT, UTIL
from itertools import combinations
from array import array
from collections import defaultdict
from pathlib import Path
import json
import pickle
import sys
import time

from source import strip


def maximum_valuation(residues, p, cap):
    def collision(e):
        mod = p**e
        return len({r % mod for r in residues}) < len(residues)

    need(not collision(cap), "raise the residue precision; no valuation bound yet")
    lo, hi = 0, cap
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if collision(mid):
            lo = mid
        else:
            hi = mid
    return lo


def forward_bounds(w):
    """Exact largest forward pair valuation, using cyclic rotation order."""
    K = len(w)
    values = {a: j for j, a in enumerate(sorted(set(w)))}
    rank = array("i", [values[a] for a in w])
    tables = [rank]
    order = list(range(K))
    length = 1
    while length < K:
        order.sort(key=lambda i: (rank[i], rank[(i + length) % K]))
        new = array("i", [0]) * K
        r = 0
        previous = None
        for i in order:
            key = rank[i], rank[(i + length) % K]
            if previous is not None and key != previous:
                r += 1
            new[i] = r
            previous = key
        rank = new
        tables.append(rank)
        length *= 2
    need(len(set(rank)) == K, "pair_bounds: len(set(rank)) == K")
    prefix = array("i", [0])
    for a in w + w:
        prefix.append(prefix[-1] + a)
    maxima = array("i", [0]) * K
    for i, j in zip(order, order[1:]):
        matched = 0
        for t in range(len(tables) - 1, -1, -1):
            block = 1 << t
            if (
                matched + block < K
                and tables[t][(i + matched) % K] == tables[t][(j + matched) % K]
            ):
                matched += block
        need(
            w[(i + matched) % K] != w[(j + matched) % K],
            "pair_bounds: w[(i + matched) % K] != w[(j + matched) % K]",
        )
        v = (
            prefix[i + matched]
            - prefix[i]
            + min(w[(i + matched) % K], w[(j + matched) % K])
        )
        maxima[i] = max(maxima[i], v)
        maxima[j] = max(maxima[j], v)
    return maxima


def backward_bounds(w, n0, d, cap=4096):
    """Upper bounds from exact 3-adic residue cylinders, no probabilistic keys."""
    modulus = 3**cap
    n = n0 % modulus
    dm = d % modulus
    inverse = {a: pow(modulus, -1, 1 << a) for a in set(w)}
    residues = []
    for a in w:
        residues.append(n)
        value = 3 * n + dm
        carry = (-value * inverse[a]) % (1 << a)
        n = ((value + carry * modulus) >> a) % modulus
    need(n == n0 % modulus, "pair_bounds: n == n0 % modulus")
    remaining = list(range(len(w)))
    bounds = array("i", [0]) * len(w)
    k = 8
    while remaining and k <= cap:
        buckets = defaultdict(list)
        mod = 3**k
        for i in remaining:
            buckets[residues[i] % mod].append(i)
        following = []
        for group in buckets.values():
            if len(group) == 1:
                bounds[group[0]] = k - 1
            else:
                following.extend(group)
        remaining = following
        k *= 2
    need(not remaining, "raise cap; backward valuation bounds not established")
    return bounds


def check(data, w):
    d, low, heights, residues, mantissa, info = data
    v2s = forward_bounds(w)
    print("forward bounds", max(v2s), flush=True)
    v3s = backward_bounds(w, low[0], d)
    print("backward bounds", max(v3s), flush=True)
    nbits, mant_lo, mant_hi = mantissa

    def mant(i):
        return (mant_hi[i] << 64) + mant_lo[i]

    order = sorted(range(len(heights)), key=lambda i: (nbits[i], mant(i)))
    bound_failures = []
    high_intervals = 0
    for i, j in zip(order, order[1:]):
        if i in low and j in low:
            continue
        high_intervals += 1
        shift = max(0, nbits[i] - 128)
        v2 = max(v2s[i], v2s[j])
        v3 = max(v3s[i], v3s[j])
        threshold = (d << v2) * 3**v3
        need(shift > v2, "pair_bounds: shift > v2")
        lower_gap_mantissa = (mant(j) << (nbits[j] - nbits[i])) - mant(i) - 1
        target = (threshold >> shift) + 1
        if lower_gap_mantissa < target:
            bound_failures.append((i, j))
    need(not bound_failures, ("real-gap bound incomplete", bound_failures[:5]))
    strict = []
    least = None
    low_count = 0
    for i, j in combinations(low, 2):
        s = strip(low[i] - low[j])
        need(s, "pair_bounds: s")
        low_count += 1
        if least is None or s < least:
            least = s
        if s < d:
            strict.append([i, j])
    return dict(
        source=info,
        maximum_v2=max(v2s),
        maximum_v3_bound=max(v3s),
        high_adjacent_intervals=high_intervals,
        checked_low_pairs=low_count,
        pairs_covered=len(heights) * (len(heights) - 1) // 2,
        strict_pairs=strict,
        least_low_norm_upper_millionths=(least * 10**6 + d - 1) // d,
    )
