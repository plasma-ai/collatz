"""Exact source, residue, phase and normalization countercontrols.

Finite checks do not assert an infinite integer realization or an H2 supplier.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import combinations
from math import log2

import mpmath as mp
from util.literal_banks import Orbit
from util.literal_orbits import orbit, pd_times, prefix, v2
from util.weighted_precision import full_pair, need


def zero_defects(x0):
    xs = orbit(x0)
    z = [x + 1 for x in xs]
    O, E = prefix(xs)
    pd = [t for t in pd_times(xs) if v2(z[t]) <= 2]
    records = []
    for i, t in enumerate(pd):
        later = [u for u in pd[i + 1 :] if t + 4 <= u <= t + 24]
        for u, w in combinations(later, 2):
            if w - u < 4:
                continue
            cuts = (t, u, w)
            for gamma in GAMMAS3:
                if sum(c * z[s] for c, s in zip(gamma, cuts)):
                    continue
                A0 = sum(c * 3 ** O[s] * 2 ** (w - s) for c, s in zip(gamma, cuts))
                for j in range(1, len(z) - w):
                    shifted = [s + j for s in cuts]
                    S = sum(c * z[s] for c, s in zip(gamma, shifted))
                    if S:
                        records.append(
                            dict(
                                starts=cuts,
                                gamma=gamma,
                                zero_source=A0 == 0,
                                first_defect_shift=j,
                                first_value=str(S),
                                value_precision=v2(S),
                                sum_surplus=v2(S) - log2(abs(S)),
                                pair=full_pair(z, O, E, shifted, gamma),
                            )
                        )
                        break
                else:
                    records.append(
                        dict(
                            starts=cuts,
                            gamma=gamma,
                            zero_source=A0 == 0,
                            failure='observation ends before first defect',
                        )
                    )
    return dict(x0=str(x0), relations=records)


def matveev_parameters():
    mp.mp.dps = 80
    rho = mp.log(2) / mp.log(3)
    out = []
    for B in (16, 64, 256, 1024):
        d = B // 2
        k2 = int(mp.ceil(rho * d))
        k3 = int(mp.ceil(rho * B))
        r2 = F(3**k2, 2**d)
        r3 = F(3**k3, 2**B)
        eta = 2 / (1 + r3)
        source = 1 - 2 * r2 + r3
        need(source != 0, 'nonzero three-term source')
        need(1 - eta * r2 == source / (1 + r3), 'correct three-log input')
        Heta = max(abs(eta.numerator), eta.denominator)
        need(eta.denominator == 2**B + 3**k3, 'unbounded third height')
        need(Heta >= 2**B, 'third height at least B bits')
        # Exact rational-integrality comparison, stronger than a generic
        # exp(-C B log B) obtained by charging this third algebraic number.
        need(abs(source) * 2**B >= 1, 'elementary dyadic source lower bound')
        out.append(
            dict(
                B=B,
                k2=k2,
                k3=k3,
                third_height_bits=log2(Heta),
                source=str(source),
                third_rational=str(eta),
            )
        )
    return out


def formal_block_tests():
    # Blocks A=110, B=10. Every A^K B with K>=3 expands uniformly.
    out = []
    for K in (3, 4, 16, 64, 256):
        word = '110' * K + '10'
        O = word.count('1')
        need(2 ** len(word) < 3**O, 'positive block drift')
        depth = []
        cyclic = word * 2
        for t in range(len(word)):
            j = t
            while cyclic[j] == '1':
                j += 1
            depth.append(j - t)
        need(max(depth) == 2, 'formal H2 bounded depth')
        # Two depth-2 starts at offsets 0 and 3 share 3(K-1) bits.
        a, b = word, word[3:] + word[:3]
        match = 0
        while match < len(word) and a[match] == b[match]:
            match += 1
        need(match >= 3 * (K - 1), 'long literal repeat')
        # Formal ternary projection: x=1 mod3 at each block start.
        r = 1
        residues = []
        for bit in word:
            residues.append(r)
            r = ((3 * r + 1) * 2 if bit == '1' else 2 * r) % 3
        need(r == 1, 'renewal of ternary residue at the boundary')
        need(residues.count(0) == 0, 'uniform Z3 marginal impossible')
        out.append(
            dict(
                K=K,
                length=len(word),
                odd=O,
                odd_frequency=O / len(word),
                ternary_counts=[residues.count(r) for r in range(3)],
                repeated_bits=match,
            )
        )
    return out


def finite_tail_is_not_global():
    ob = Orbit(8**40 - 5)
    t, n, a = 45, 120, 1
    need(t in ob.pd and v2(ob.z[t]) == 2, 'original shallow global pd anchor')
    need(a <= ob.ell[t], 'residual level available')
    r = ob.z[t] % 3**a
    short = ob.tail(t, t + 2)
    long = ob.tail(t, n)
    need(r + short < 3**a, 'local two-step shadow condition')
    need(r + long >= 3**a, 'longer tail violates the same shadow condition')
    need(long == 4 * (1 - F(8, 9) ** 25), 'exact expanding-block tail')
    return dict(
        x0=str(8**40 - 5),
        t=t,
        n=n,
        a=a,
        residue=r,
        level=ob.ell[t],
        short_tail=str(short),
        long_tail=str(long),
    )


def unit_rounding():
    z0, T, d = 5, 7, 1
    target = F(2**T, z0 * 3**d)
    nearest = round(target)
    floor = target.numerator // target.denominator

    def height(k):
        A = 3**d * k
        return abs(A) + abs(2**T - z0 * A)

    need(nearest == 9 and floor == 8, 'fixed source-lattice fixture')
    need(height(floor) == 32 and height(nearest) == 34, 'asymmetric l1 optimum')
    return dict(
        z0=z0,
        T=T,
        d=d,
        target=str(target),
        nearest=nearest,
        optimum=floor,
        nearest_height=height(nearest),
        optimum_height=height(floor),
    )


def quotient_floor():
    ob = Orbit(129)
    t, h = 30, 1
    a = ob.ell[t] - h
    c = F(ob.E[t], 3 ** ob.O[t])
    R = (ob.z0 + c) / (1 + c)
    u = ob.z[t] // 3**a
    need(
        t in ob.pd and (a, ob.z[t], u) == (2, 446, 49),
        'pinned original quotient fixture',
    )
    need(3**h * R - 1 < u < 3**h * R, 'floor correction is necessary')
    return dict(x0=129, t=t, h=h, a=a, z=ob.z[t], u=u, R=str(R))


def multi_jump_symbol():
    def norm(x):
        while x >= 3:
            x /= 3
        while x < 1:
            x *= 3
        return x

    def psi(x):
        x = norm(x)
        return (F(3, 2) * x).__floor__() / x

    def poly(x):
        return (
            -F(1, 2) / norm(x)
            + F(3, 4) / norm(x / 2)
            + F(9, 8) / norm(x / 4)
            + F(9, 16) / norm(x / 8)
        )

    points = {F(1), F(4, 3), F(2), F(8, 3)}
    for q in range(1, 41):
        points.update(F(p, q) for p in range(q, 3 * q))
    for x in points:
        for base in (F(1), F(4, 3), F(5, 3)):
            need(psi(base * x) == poly(base * x), 'exact shifted R=3/2 symbol')
    return dict(
        points=len(points),
        bases=['1', '4/3', '5/3'],
        coefficients=['-1/2', '3/4', '9/8', '9/16'],
        cuts=['1', '4/3', '2', '8/3'],
    )


GAMMAS3 = [
    (1, 1, -2),
    (1, -2, 1),
    (-2, 1, 1),
    (1, 2, -3),
    (2, 1, -3),
    (1, -3, 2),
    (2, -3, 1),
    (-3, 1, 2),
    (-3, 2, 1),
    (3, -1, -2),
    (3, -2, -1),
]
