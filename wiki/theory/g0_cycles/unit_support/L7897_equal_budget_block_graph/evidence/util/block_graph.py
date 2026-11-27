"""Exact integer-state graph for arbitrary-length words in a fixed block set.

Blocks have a common length and exponent sum, a positive odd multiplier and odd offset,
and positive rational fixed points. The graph is complete within its proved
interval: both expanding and contracting cases use the convex-hull lemma.
"""

from __future__ import annotations

from fractions import Fraction
from math import ceil, floor

from .transfer_checks import data, literal, require


def rotations(word):
    return tuple(sorted({word[i:] + word[:i] for i in range(len(word))}))


def graph(blocks, m, q, cap=100000):
    blocks = tuple(sorted(set((tuple(w) for w in blocks))))
    require(bool(blocks) and m >= 3 and (m % 2 == 1) and (q % 2 == 1))
    length, exponent = (len(blocks[0]), sum(blocks[0]))
    require(all((len(w) == length and sum(w) == exponent for w in blocks)))
    xpow, ypow = (1 << exponent, m**length)
    denom = xpow - ypow
    require(denom != 0)
    numerators = [data(w, m)[0] for w in blocks]
    roots = [Fraction(q * c, denom) for c in numerators]
    require(all((r > 0 for r in roots)))
    lower, upper = (min(roots), max(roots))
    lo, hi = (ceil(lower), floor(upper))
    modulus = 2 * xpow
    inverse = pow(ypow, -1, modulus)
    edges, residues, candidates = ({}, [], 0)
    for w, c in zip(blocks, numerators):
        residue = inverse * (xpow - q * c) % modulus
        require(residue % 2 == 1)
        residues.append(dict(word=w, residue=residue))
        first = residue + (lo - residue + modulus - 1) // modulus * modulus
        for x in range(first, hi + 1, modulus):
            candidates += 1
            require(candidates <= cap, 'interval exceeds declared probe cap')
            require(x > 0 and x % 2 == 1)
            z, actual_word = (x, [])
            for a in w:
                zz = m * z + q
                require(zz > 0)
                aa = (zz & -zz).bit_length() - 1
                require(aa == a, (w, x, z, a, aa))
                z = zz >> aa
                actual_word.append(aa)
            y = (ypow * x + q * c) // xpow
            require(y == z and y % 2 == 1)
            if lo <= y <= hi:
                require(x not in edges or edges[x][0] == y, (x, edges.get(x), y))
                edges[x] = (y, w)
    cycles = set()
    done = set()
    for start in edges:
        path, seen = ([], {})
        n = start
        while n in edges and n not in done and (n not in seen):
            seen[n] = len(path)
            path.append(n)
            n = edges[n][0]
        if n in seen:
            cycle = tuple(path[seen[n] :])
            cycles.add(min((cycle[i:] + cycle[:i] for i in range(len(cycle)))))
        done.update(path)
    cycle_records = []
    for cy in sorted(cycles):
        word = sum((edges[x][1] for x in cy), ())
        whole = literal(word, q, m)
        require(tuple(whole[::length]) == cy)
        cycle_records.append(dict(boundaries=cy, word=word, ordinary_states=whole))
    return dict(
        m=m,
        q=q,
        blocks=blocks,
        length=length,
        exponent=exponent,
        X=xpow,
        Y=ypow,
        fixed_interval=[str(lower), str(upper)],
        odd_modulus=modulus,
        residues=residues,
        interval_candidates=candidates,
        edges=[dict(x=x, y=y, word=w) for x, (y, w) in sorted(edges.items())],
        cycles=cycle_records,
    )


def run():
    fixtures = [
        ('coupled_unit', ((1, 2, 2), (2, 2, 1)), 3, 1),
        ('coupled_offset59', ((1, 2, 2), (2, 2, 1)), 3, 59),
        ('T1_seed', ((2, 2),), 3, 1),
        ('R47_seed', rotations((1, 1, 1, 4, 2)), 3, 1),
        ('O47_seed', rotations((1, 1, 1, 4, 2)), 3, 47),
        ('O12643_seed', rotations((1, 1, 1, 4, 2)), 3, 12643),
        ('M5_seed', rotations((1, 2, 1)), 3, -1),
        ('M17_seed', rotations((1, 1, 1, 2, 1, 1, 4, 1)), 3, -1),
        ('F13_seed', rotations((1, 1, 5, 1, 4)), 5, 1),
        ('F17_seed', rotations((1, 3, 3, 1, 4)), 5, 1),
    ]
    results = {name: graph(blocks, m, q) for name, blocks, m, q in fixtures}
    require(not results['coupled_unit']['cycles'])
    require(
        any(
            (
                c['boundaries'] == (347, 361)
                for c in results['coupled_offset59']['cycles']
            )
        )
    )
    require(len(results['T1_seed']['cycles']) == 1)
    require(not results['O47_seed']['cycles'])
    require(results['O12643_seed']['cycles'])
    for name in ('M5_seed', 'M17_seed', 'F13_seed', 'F17_seed'):
        require(not results[name]['cycles'], name)
    return results
