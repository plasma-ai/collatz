"""A precise non-native countermodel to a valuation/reciprocity relaxation.

The full native coefficients are retained as the comparison, never replaced in
an ordinary-cycle test.  The countermodel's rational weights have other primes
in their support; their purpose is to isolate the omitted hypothesis.
"""

from __future__ import annotations

from fractions import Fraction as F

from util import end_numerator as full
from util.core import require as req


def residue(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def model(r, A, proximity=1000):
    z = full.data(r, A)
    H = z['hi'] - z['lo'] + 1
    L = next(i for i, p in enumerate(z['ps']) if 2**p > H)
    R = next(i for i, q in enumerate(reversed(z['qs'])) if 3**q > H)
    P, Q = z['ps'][L], z['qs'][-R - 1]
    mod2, mod3 = 2**P, 3**Q
    rows = []
    small = []
    for i in range(min(L, R)):
        j, p = z['ids'][i], z['ps'][i]
        q = j - 2
        d = 2**p * 3**q
        if sum(small) + d >= H:
            break
        # a/b gives exactly the prescribed residues in both native primes.
        # b == 1 in both rings.  Also 1 <= a/b < 1+1/proximity.
        m2, m3 = 2 ** (P - p), 3 ** (Q - q)
        a2 = pow(3, 2 * j - 1, m2)
        a3 = -pow(2, -2 * p - 1, m3) % m3
        modulus = m2 * m3
        a0 = (a2 + m2 * ((a3 - a2) * pow(m2, -1, m3) % m3)) % modulus
        a, b = proximity * modulus + a0, proximity * modulus + 1
        ratio = F(a, b)
        req(
            F(1) <= ratio < F(proximity + 1, proximity),
            'arbitrarily close real weights',
        )
        native_u = F(2**p, 3 ** (j + 1))
        native_v = -F(3**q, 2 ** (p + 1))
        u, v = native_u * ratio, native_v / ratio
        req(u * v == -F(1, 54), 'exact reflected reciprocity')
        req(residue(u, mod2) == d, 'left prescribed small residue')
        req(residue(v, mod3) == d, 'right prescribed small residue')
        req(d < mod2 and d < mod3, 'both least residues are the same integer')
        rows.append(
            dict(
                j=j,
                p=p,
                q=q,
                d=d,
                a=str(a),
                b=str(b),
                native_u=str(native_u),
                native_v=str(native_v),
                changed_u=str(u),
                changed_v=str(v),
            )
        )
        small.append(d)
    points = [0]
    for d in small:
        points += [x + d for x in points]
    points.sort()
    req(
        len(points) == len(set(points)),
        'distinct subsets from superincreasing increments',
    )
    req(max(points) < H, 'all prescribed joint lifts lie in one H window')
    # An arbitrary odd anchor makes these positive odd integers, if required
    # by the proposed relaxation.  It is not the native unit numerator.
    req(all((1 + x) % 2 for x in points), 'odd common-anchor model')
    return dict(
        r=r,
        A=A,
        H=H,
        mod2=str(mod2),
        mod3=str(mod3),
        L=L,
        R=R,
        changed_pairs=len(small),
        cluster=len(points),
        span=max(points),
        points=points,
        weights=rows,
        native_full_D=f'2**{A}-3**{r}',
        scope='Non-native rational weights; no ordinary cycle asserted',
    )


def paired_decode(z, target):
    """Exact two-end peeling of one fixed full numerator target."""
    left, right = 0, len(z['ids']) - 1
    bits = [0] * len(z['ids'])
    p0, q0 = z['ps'][left], z['qs'][right]
    g = 2**p0 * 3**q0
    if target % g:
        return None
    y = target // g
    while left < right:
        dp = z['ps'][right] - z['ps'][left]
        dq = z['qs'][left] - z['qs'][right]
        # Opposite end coefficients vanish in the other prime.
        a = y % 2
        b = y * pow(2, -dp, 3) % 3
        if b not in (0, 1):
            return None
        bits[left], bits[right] = a, b
        y -= a * 3**dq + b * 2**dp
        left += 1
        right -= 1
        if left > right:
            return bits if y == 0 else None
        g = 2 ** (z['ps'][left] - p0) * 3 ** (z['qs'][right] - q0)
        if y % g:
            return None
        y //= g
        p0, q0 = z['ps'][left], z['qs'][right]
    if y not in (0, 1):
        return None
    bits[left] = y
    return bits


def decoder_test():
    z = full.data(17, 27)
    co = [2**p * 3**q for p, q in zip(z['ps'], z['qs'])]
    for mask in range(1 << len(co)):
        expected = [(mask >> i) & 1 for i in range(len(co))]
        target = sum(c * b for c, b in zip(co, expected))
        req(
            paired_decode(z, target) == expected,
            'two-end decoder recovers every full binary profile',
        )
    candidates = list(range(z['lo'] + (1 - z['lo'] % 2), z['hi'] + 1, 2))
    req(
        all(paired_decode(z, z['C'] - z['D'] * h) is None for h in candidates),
        'all native integer minima fail complete paired decoding',
    )
    return dict(
        r=17,
        A=27,
        binary_profiles=1 << len(co),
        integer_minima=len(candidates),
        survivors=0,
    )
