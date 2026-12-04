"""Exact finite-depth inverse envelopes and complete source-cutoff queries."""
from bisect import bisect_left
from functools import lru_cache
from itertools import product

from .blocks import block, require, v2


def words(depth, d=3, c=1):
    ceiling = (d**depth).bit_length() - depth
    rows = []
    for length in range(1, depth + 1):
        for word in product(range(1, ceiling + 1), repeat=length):
            A = C = 0
            for a in word:
                C = d*C + c*(1 << A)
                A += a
            rows.append((1 << A, d**length, C, word))
    return rows


def envelope(y, rows):
    best = y
    for power, modulus, carry, _ in rows:
        numerator = power*y - carry
        if numerator > 0 and numerator % modulus == 0:
            z = numerator // modulus
            require(z % 2 == 1, 'positive native odd ancestor')
            best = min(best, z)
    return best


def grouped(rows):
    cells = {}
    for power, modulus, carry, _ in rows:
        residue = carry * pow(power, -1, modulus) % modulus
        cells.setdefault((power, modulus, residue), set()).add(carry)
    return {cell: sorted(support) for cell, support in cells.items()}


def grouped_envelope(y, cells):
    best = y
    for (power, modulus, residue), support in cells.items():
        if y % modulus == residue:
            i = bisect_left(support, power*y) - 1
            if i >= 0:
                best = min(best, (power*y - support[i]) // modulus)
    return best


def smaller_ancestor(y, cutoff, depth, d=3, c=1):
    """Complete query, with no valuation or beam truncation.

    The cutoff is odd and sources are strictly smaller. The cap bounds
    every r-edge forward image of a source at most cutoff-2.
    """
    require(cutoff > 1 and cutoff % 2 == 1, 'odd source cutoff')
    caps = [(d**r*(cutoff-2) + c*(d**r-2**r)//(d-2)) // 2**r
            for r in range(depth+1)]

    @lru_cache(maxsize=None)
    def visit(n, remaining):
        if n < cutoff:
            return (n,)
        if remaining == 0 or n > caps[remaining]:
            return None
        power_n = 2*n
        bound = d*caps[remaining-1] + c
        while power_n <= bound:
            numerator = power_n-c
            if numerator > 0 and numerator % d == 0:
                z = numerator//d
                require(z % 2 == 1, 'odd inverse source')
                tail = visit(z, remaining-1)
                if tail is not None:
                    return (n,) + tail
            power_n *= 2
        return None

    path = visit(y, depth)
    if path:
        for n, z in zip(path, path[1:]):
            require((d*z+c) >> v2(d*z+c) == n, 'native inverse replay')
    return path


def checks(quick=False):
    depths = (1, 2, 3, 4) if quick else (1, 2, 3, 4, 6)
    panels = []
    for depth in depths:
        rows = words(depth)
        cells = grouped(rows)
        expected = {1: (1, 1), 2: (6, 6), 3: (14, 14), 4: (120, 118), 6: (5460, 3838)}
        require((len(rows), len(cells)) == expected[depth], 'complete basis and cell counts')
        ys = list(range(3, 128 if quick else 1024, 2))
        ys += [(1 << h)+2*k+1 for h in (40, 80, 128, 512)
               for k in (0, 1, 2, 3, 5, 8, 13, 21, 34)]
        for y in ys:
            m = envelope(y, rows)
            require(m == grouped_envelope(y, cells), 'exact carry predecessor cells')
            if m > 1:
                require(smaller_ancestor(y, m, depth) is None, 'complete minimum exclusion')
            require(smaller_ancestor(y, m+2, depth) is not None, 'minimum attainment')
        panels.append(dict(depth=depth, words=len(rows), cells=len(cells), endpoints=len(ys)))
    rows2 = words(2)
    for y in range(1, 2**(10 if quick else 14), 2):
        residue = y % 9
        expected = ((2*y-1)//3 if residue in (2, 5) else
                    (4*y-5)//9 if residue == 8 else
                    (8*y-5)//9 if residue == 4 else y)
        require(envelope(y, rows2) == expected, 'complete two-edge residue formula')
    bases = {d: words(d) for d in range(7)}
    transfers = strict = 0
    for y in range(3, 128, 2):
        native = block(y)
        for depth in range(7-native.t):
            left = envelope(native.end, bases[depth+native.t])
            right = envelope(y, bases[depth])
            require(left <= right, 'native block envelope transfer')
            transfers += 1
            strict += left < right
    require((transfers, strict) == (209, 190), 'finite transfer panel')
    controls = []
    for d, c, ys in ((3, -1, (5, 17)), (5, 1, (5, 13, 17, 27))):
        rows = words(4, d, c)
        for y in ys:
            m = envelope(y, rows)
            controls.append(dict(d=d, c=c, y=y, minimum=m))
            require(smaller_ancestor(y, m+2, 4, d, c) is not None, 'control attainment')
            if m > 1:
                require(smaller_ancestor(y, m, 4, d, c) is None, 'control minimum')
    # Independent forward enumeration checks completeness of the inverse query.
    comparisons = 0
    for d, c in ((3, 1), (3, -1), (5, 1)):
        for x in range(3, 32 if quick else 64, 2):
            for depth in (1, 2, 5):
                reached = set()
                for source in range(1, x, 2):
                    n = source
                    reached.add(n)
                    for _ in range(depth):
                        n = (d*n+c) >> v2(d*n+c)
                        reached.add(n)
                for y in range(x, 128 if quick else 1024, 2):
                    require((smaller_ancestor(y, x, depth, d, c) is not None)
                            == (y in reached), 'independent forward/inverse agreement')
                    comparisons += 1
    require(comparisons == (7560 if quick else 138384), 'independent comparison coverage')
    return dict(panels=panels, transfers=transfers, strict=strict,
                controls=controls, independent_comparisons=comparisons)
