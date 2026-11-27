"""Exact k smallest binary cylinders using row minima, then heap expansion.

Each left subset sum defines the cyclically sorted list of sums with all
right subsets. The k smallest row minima contain every row that can contribute
to the global k smallest entries. No fixed per-row truncation is used.
"""

import bisect
import heapq
import math
import statistics

from .obligations import require


def gray_sums(gs, modulus):
    value = mask = 0
    yield (value, mask)
    for i in range(1, 1 << len(gs)):
        bit = (i & -i).bit_length() - 1
        mask ^= 1 << bit
        value = (value + (gs[bit] if mask & 1 << bit else -gs[bit])) % modulus
        yield (value, mask)


def records(n, keep):
    modulus = 1 << 7 * n
    inv = pow(243, -1, modulus)
    base = 0
    generators = []
    p = inv
    for _ in range(n):
        base = (base - 172 * p) % modulus
        generators.append(36 * p % modulus)
        p = p * 128 * inv % modulus
    h = n // 2
    right = sorted(gray_sums(generators[h:], modulus))
    rows = []
    for value, mask in gray_sums(generators[:h], modulus):
        value = (value + base) % modulus
        j = bisect.bisect_left(right, (modulus - value, -1)) % len(right)
        r = (value + right[j][0]) % modulus
        require(r > 0, "r > 0")
        item = (-r, value, mask, j)
        if len(rows) < keep:
            heapq.heappush(rows, item)
        elif r < -rows[0][0]:
            heapq.heapreplace(rows, item)
    frontier = [(-nr, value, mask, j, 0) for nr, value, mask, j in rows]
    heapq.heapify(frontier)
    result = []
    while len(result) < min(keep, 1 << n):
        r, value, mask, j, used = heapq.heappop(frontier)
        result.append((r, mask | right[j][1] << h))
        if used + 1 < len(right):
            jj = (j + 1) % len(right)
            rr = (value + right[jj][0]) % modulus
            require(rr > r, "rr > r")
            heapq.heappush(frontier, (rr, value, mask, jj, used + 1))
    return (result, base, generators)


def debt(n, r, mask):
    c = 172 - 36 * (mask & 1)
    rem, z = ((13 * r - c) % 128, (13 * r - c) // 128)
    require(rem == 0, "rem == 0")
    ones = 0
    for _ in range(7 * (n - 1)):
        if z % 2 == 0:
            ones += 1
            z = 3 * z // 2
        else:
            z = (z + 1) // 2
    return 5 * (n - 1) - ones


def stats(rows):
    ls = [math.log2(r) for r, _, _ in rows]
    ks = [k for _, _, k in rows]
    return dict(
        count=len(rows),
        mean_log2r=statistics.mean(ls),
        min_log2r=min(ls),
        max_log2r=max(ls),
        mean_K=statistics.mean(ks),
        sd_K=statistics.pstdev(ks),
        min_K=min(ks),
        max_K=max(ks),
        corr_log2r_K=statistics.correlation(ls, ks),
        max_SD_log2=max(
            (
                math.log2(115) + max(k - 2, 0) * math.log2(3) - math.log2(r)
                for r, _, k in rows
            )
        ),
    )
