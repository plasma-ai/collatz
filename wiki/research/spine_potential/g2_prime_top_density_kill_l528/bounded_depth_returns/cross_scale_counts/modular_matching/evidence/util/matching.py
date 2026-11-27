"""Ordered matchings in the original integer translation residue graph."""

from collections import Counter

from .cylinders import require


def matching_modulus(bands, modulus, details=False, statistics=False):
    aggregates = {}
    for F, P in bands:
        fs = Counter(a % modulus for a in F)
        ps = Counter(p % modulus for p in P)
        for u, f in fs.items():
            for v, p in ps.items():
                n = f * p
                values = aggregates.setdefault((u - v) % modulus, [0, 0, 0])
                values[0] += n
                values[1] -= n * (f + p - 1)
                values[2] += 2 * n * (f * f + p * p + 3 * f * p - 3 * f - 3 * p + 2)
    count = largest = 0
    for n, c2, c3 in aggregates.values():
        cell = n * n * n + 3 * n * c2 + c3
        require(cell >= 0 and cell % 6 == 0, "nonnegative ordered cell matching count")
        count += cell
        largest = max(largest, cell)
    if details:
        return {r: n * n * n + 3 * n * c2 + c3 for r, (n, c2, c3) in aggregates.items()}
    if statistics:
        return count, largest
    return count


def matching_count(bands, k, details=False):
    if details:
        return matching_modulus(bands, 2**k, details=True)
    return matching_modulus(bands, 2**k, statistics=True)
