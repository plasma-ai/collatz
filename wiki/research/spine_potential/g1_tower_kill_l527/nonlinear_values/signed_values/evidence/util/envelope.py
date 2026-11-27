"""Exact lattice diamond with positive-integer-root directions removed.

Exploratory author evidence. No asymptotic H1 conclusion is inferred.
"""

from __future__ import annotations

import math
from fractions import Fraction

from .shared import common as c


def permitted(a: int, b: int) -> bool:
    return bool(a or b) and (not (a and -b % a == 0 and (-b // a >= 1)))


def count(r: int, nu: int, size: int, amax: int | None = None) -> int:
    """Count allowed pairs with a>0, a+abs(b)<=size<2**nu."""
    m = 1 << nu
    if not 0 <= size < m:
        raise AssertionError('exact mathematical obligation failed')
    end = min(size, amax) if amax is not None else size
    if end <= 0:
        return 0
    all_pairs = c.floor_sum(end, m, r - 1, r - 1 + size) - c.floor_sum(
        end, m, r + 1, r - size
    )
    forbidden = 0
    for k in range(min(nu, end.bit_length())):
        unit = 1 << k
        modulus = m >> k
        nk = r % modulus or modulus
        umax = min(end // unit, size // (unit * (nk + 1)))
        forbidden += (umax + 1) // 2
    out = all_pairs - forbidden
    if not out >= 0:
        raise AssertionError('exact mathematical obligation failed')
    return out


def rootfree_min(r: int, nu: int) -> tuple[int, tuple[int, int]]:
    m = 1 << nu
    r %= m
    lo, hi = (1, m)
    while lo < hi:
        mid = (lo + hi) // 2
        if count(r, nu, mid):
            hi = mid
        else:
            lo = mid + 1
    size = lo
    if size == m:
        return (size, (0, m))
    lo, hi = (1, size)
    while lo < hi:
        mid = (lo + hi) // 2
        if count(r, nu, size, mid):
            hi = mid
        else:
            lo = mid + 1
    a = lo
    radius = size - a
    jmin = -(-(r * a - radius) // m)
    jmax = (r * a + radius) // m
    for j in range(jmin, jmax + 1):
        b = -r * a + j * m
        if permitted(a, b):
            if not (a + abs(b) == size and (a * r + b) % m == 0):
                raise AssertionError('exact mathematical obligation failed')
            if not c.odd_part(math.gcd(a, b)) == 1:
                raise AssertionError('exact mathematical obligation failed')
            return (size, (a, b))
    raise AssertionError(('no witness', r, nu, size, a))


def brute(nu_max: int) -> dict:
    tested = 0
    for nu in range(1, nu_max + 1):
        m = 1 << nu
        for r in range(m):
            want, pair = (m, (0, m))
            for a in range(1, m + 1):
                b0 = -r * a % m
                for b in (b0, b0 - m):
                    if permitted(a, b) and a + abs(b) < want:
                        want, pair = (a + abs(b), (a, b))
            got, witness = rootfree_min(r, nu)
            if not got == want:
                raise AssertionError((nu, r, got, want, witness, pair))
            for s in {max(0, got - 1), min(m - 1, got), min(m - 1, got + 1)}:
                expected = sum(
                    (
                        1
                        for a in range(1, s + 1)
                        for b in range(-s + a, s - a + 1)
                        if permitted(a, b) and (a * r + b) % m == 0
                    )
                )
                if not count(r, nu, s) == expected:
                    raise AssertionError((nu, r, s, expected))
            tested += 1
    return {'exhaustive_residues': tested, 'nu_max': nu_max}


def rows(P: int) -> dict:
    out = {}
    levels = sorted({8, 16, 32, 64, 126, 196, 256, P})
    for p, q in [
        (1, 1),
        (2, 1),
        (7, 1),
        (670617280, 1),
        (4, 3),
        (3, 5),
        (0, 1),
        (-7, 1),
    ]:
        rs = []
        for nu in levels:
            m = 1 << nu
            r = p * pow(q, -1, m) % m
            s, v = rootfree_min(r, nu)
            cone_s, _ = c.cone_min(r, m)
            C = Fraction(m, s)
            if q == 1 and p > 0:
                if not C <= p:
                    raise AssertionError('exact mathematical obligation failed')
            elif not C >= Fraction(m, q + abs(p)):
                raise AssertionError('exact mathematical obligation failed')
            if not s <= cone_s:
                raise AssertionError('exact mathematical obligation failed')
            rs.append(
                {
                    'nu': nu,
                    'C_bits': nu - math.log2(s),
                    'B_bits': nu - math.log2(cone_s),
                    'vector': v,
                }
            )
        out[f'{p}/{q}'] = rs
    for family in ['tm', 'shallow']:
        f = c.word(P + 1, family)
        r = c.alpha_mod(f, P)
        rs = []
        prev = Fraction(0)
        for nu in range(1, P + 1):
            s, v = rootfree_min(r, nu)
            C = Fraction(1 << nu, s)
            if not C >= prev:
                raise AssertionError('exact mathematical obligation failed')
            prev = C
            if nu in levels:
                cone_s, _ = c.cone_min(r, 1 << nu)
                rs.append(
                    {
                        'nu': nu,
                        'C_bits': nu - math.log2(s),
                        'B_bits': nu - math.log2(cone_s),
                        'vector': v,
                    }
                )
        out[family] = rs
    return out
