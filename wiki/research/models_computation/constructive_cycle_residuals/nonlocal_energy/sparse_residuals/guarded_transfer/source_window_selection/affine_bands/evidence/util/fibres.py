"""Exact zero and nonzero near-band multiplicities of pair sums."""

from collections import defaultdict
from gmpy2 import mpq
from .source import need


def count(d, rows, modulus):
    # One atom for every unordered pair of coordinate indices, repetitions allowed.
    fibres = defaultdict(dict)
    atoms = 0
    for a, (ka, na) in enumerate(rows):
        for kb, nb in rows[a:]:
            s = na + nb
            r = int(s % modulus)
            atoms += 1
            if s in fibres[r]:
                fibres[r][s][0] += 1
            else:
                fibres[r][s] = [1, ka, kb]
    zero = 0
    nonzero = 0
    best = None
    distinct = 0
    threshold = d * modulus
    for values in fibres.values():
        items = sorted(values.items())
        distinct += len(items)
        left = 0
        weight = 0
        for j, (s, data) in enumerate(items):
            multiplicity = data[0]
            zero += multiplicity * multiplicity
            while left < j and s - items[left][0] >= threshold:
                weight -= items[left][1][0]
                left += 1
            nonzero += 2 * weight * multiplicity
            if j:
                prev, pdata = items[j - 1]
                gap = s - prev
                if best is None or gap < best[0]:
                    best = (
                        gap,
                        [(1, data[1]), (1, data[2]), (-1, pdata[1]), (-1, pdata[2])],
                    )
            weight += multiplicity
    need(zero >= atoms, 'diagonal zero collisions retained')
    out = dict(
        coordinates=len(rows),
        atoms=atoms,
        distinct_pair_sums=distinct,
        modulus=int(modulus),
        near_band_including_zero=zero + nonzero,
        exact_zero_fibre=zero,
        nonzero_band=nonzero,
        closest_distinct_normalized=str(mpq(best[0], threshold)) if best else None,
        witness=[[c, list(key)] for c, key in best[1]] if best else None,
    )
    return out
