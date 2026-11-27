"""Complete bounded menu of primitive inhomogeneous source minors."""

from itertools import combinations
from math import gcd, lcm
from flint import fmpq, fmpq_mat
from util.checks import require
from util.gaussian import source_residue
from util.words import v2


def tables(depth, top):
    q = fmpq(3, 2)
    aa, bb = ([fmpq(-(3 ** depth(0)))], [fmpq(-1)])
    for j in range(1, top + 1):
        r = q ** depth(j)
        aa.append(aa[-1] * r)
        bb.append(bb[-1] * r - 2**j)
    return (aa, bb)


def source(depth, bits):
    mod = 1 << bits
    return -source_residue(depth, bits) * pow(3, -depth(0), mod) % mod


def minor(aa, bb, idx, n, rho_cache, depth):
    am = fmpq_mat([[aa[idx[i][j]] for j in range(n)] for i in range(n)])
    bm = fmpq_mat([[bb[idx[i][j]] for j in range(n)] for i in range(n)])
    lead = am.det()
    if not lead:
        return None
    poly = (-am.solve(bm)).charpoly() * lead
    den = lcm(*(int(c.denominator) for c in poly))
    cs = [int(c * den) for c in poly]
    g = gcd(*cs)
    cs = [c // g for c in cs]
    H = sum((abs(c) for c in cs)).bit_length()
    bits = 2 * H + 200
    while True:
        if bits not in rho_cache:
            rho_cache[bits] = source(depth, bits)
        rho = rho_cache[bits]
        mod = 1 << bits
        val = 0
        for c in reversed(cs):
            val = (val * rho + c) % mod
        if val:
            return (v2(val), H, len(cs) - 1)
        bits *= 2
        if bits > 400000:
            raise ArithmeticError(
                'minor contact is not certified at available precision'
            )


def menu(family, n, rmax, ellmax):
    depths = {
        'ramp': lambda i: 4 + i,
        'alternating': lambda i: 4 + i + i % 2,
        'tm': lambda i: 4 + i + i.bit_count() % 2,
    }
    depth = depths[family]
    aa, bb = tables(depth, ellmax + 2 * rmax + 2)
    offsets = [(0,) + s for s in combinations(range(1, rmax + 1), n - 1)]
    cache, margins = {}, []
    count = singular = 0
    best = None
    for ell in range(ellmax + 1):
        for i, rows in enumerate(offsets):
            # Swapping rows and columns transposes the full pencil.
            for cols in offsets[i:]:
                idx = [[ell + r + c for c in cols] for r in rows]
                ans = minor(aa, bb, idx, n, cache, depth)
                count += 1
                if ans is None:
                    singular += 1
                    continue
                valuation, height, degree = ans
                margin = valuation - height
                margins.append(margin)
                if best is None or margin > best['margin']:
                    best = {
                        'margin': margin,
                        'V': valuation,
                        'H': height,
                        'degree': degree,
                        'ell': ell,
                        'rows': rows,
                        'cols': cols,
                    }
    require(margins, 'nonempty adaptive menu')
    margins.sort()
    return {
        'family': family,
        'n': n,
        'count': count,
        'singular': singular,
        'best': best,
        'median': margins[len(margins) // 2],
    }


def adaptive_tests():
    result = []
    for family, cases in (
        ('tm', ((3, 6, 2, 7), (4, 8, 3, 3), (5, 9, 3, -8))),
        ('ramp', ((3, 6, 2, 39), (4, 8, 3, 87), (5, 9, 3, 164))),
        ('alternating', ((4, 8, 3, 73),)),
    ):
        for n, rmax, ellmax, best in cases:
            row = menu(family, n, rmax, ellmax)
            require(row['best']['margin'] == best, 'complete primitive menu maximum')
            if family == 'tm':
                require(
                    row['count'] == {3: 360, 4: 6384, 5: 32004}[n],
                    'all increasing offset pairs modulo transpose',
                )
                require(
                    row['singular'] == 0,
                    'all tested automatic leading matrices nonsingular',
                )
                require(
                    row['median'] == {3: -31, 4: -89, 5: -147}[n],
                    'complete automatic margin median',
                )
            result.append(row)
    return result
