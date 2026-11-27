"""Exact primitive selection in a two-row subspace of the original carry kernel.

No image-height norm is substituted for the coefficient norm.  Rational lifts
are cleared together and their full image content is checked. The result is
the optimum in the stated two-dimensional span and the complete source
congruence at its reported horizon. This is the entire carry-kernel optimum
at normal cuts and a subspace optimum otherwise. It does not optimize all
valuation classes.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from math import gcd, isqrt, lcm
from pathlib import Path

from common import require
from flint import fmpz_poly as Poly

OUT = Path(__file__).resolve().parents[1] / 'output'
UTIL = Path(__file__).resolve().parents[3] / 'automatic_interpolation/evidence/util'
sys.path.insert(0, str(UTIL))
import combine
import forms
import verify_forms


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def add(a, b, m=1):
    return tuple(x + m * y for x, y in zip(a, b))


def scale(a, m):
    return tuple(m * x for x in a)


def l1(a):
    return sum(abs(x) for x in a)


def apply(T, z):
    return tuple(a * z[0] + b * z[1] for a, b in T)


def degree(row):
    return max(p.degree() for p in row)


def position(row):
    return int(row[1].degree() >= row[0].degree())


def coefficients(d, cut):
    out = {}
    s = 0
    for i, h in enumerate(d):
        s += h
        if s >= cut:
            return out
        out[s] = 1 << i
    raise RuntimeError('insufficient word')


def orbit_coefficients(seed, cut, multiplier=3, eta=1):
    result = {}
    odd = even = 0
    x = seed
    for _ in range(20 * cut + 1000):
        if x & 1:
            odd += 1
            x = (multiplier * x + eta) // 2
        else:
            if odd >= cut:
                return result
            result[odd] = result.get(odd, 0) + (1 << even)
            even += 1
            x //= 2
    raise RuntimeError('orbit coefficient cutoff not reached')


def burst_word(count):
    letters = []
    for i in range(count):
        d = 16 + i
        b = (3 * (d + 1) - (isqrt(d - 1) + 1) - 2) // 4
        letters.extend([1] * d + [0] + [1, 0] * b)
    return letters


def word_coefficients(letters, cut):
    result = {}
    odd = even = 0
    for letter in letters:
        if letter:
            odd += 1
        else:
            if odd >= cut:
                return result
            result[odd] = result.get(odd, 0) + (1 << even)
            even += 1
    raise RuntimeError('word coefficient cutoff not reached')


def word_source(letters, precision):
    modulus = 1 << precision
    odd = C = 0
    require(len(letters) >= precision, 'len(letters)>=precision')
    for t, bit in enumerate(letters[:precision]):
        if bit:
            odd += 1
            C = (3 * C + (1 << t)) % modulus
    return -C * pow(pow(3, odd, modulus), -1, modulus) % modulus


def primitive(row):
    content = gcd(*(int(c) for p in row for c in p.coeffs()))
    require(content, 'content')
    return tuple(Poly([int(c) // content for c in p.coeffs()]) for p in row)


def module(f, N):
    """Fraction-free rational approximant basis; the final identities are checked."""
    q = Poly([0, 1])
    basis = [(Poly([1]), Poly([])), (Poly([]), Poly([1]))]
    items = sorted(f.items())
    active = []
    idx = 0
    for k in range(N):
        while idx < len(items) and items[idx][0] <= k:
            active.append(items[idx])
            idx += 1
        e = [
            sum(int(row[0][k - j]) * c for j, c in active if k - j <= row[0].degree())
            - int(row[1][k])
            for row in basis
        ]
        choices = [i for i in (0, 1) if e[i]]
        require(choices, 'choices')
        pivot = min(choices, key=lambda i: (degree(basis[i]), position(basis[i])))
        other = 1 - pivot
        old = basis[:]
        basis[pivot] = tuple(q * p for p in old[pivot])
        if e[other]:
            g = gcd(e[pivot], e[other])
            basis[other] = primitive(
                tuple(
                    (e[pivot] // g) * old[other][j] - (e[other] // g) * old[pivot][j]
                    for j in (0, 1)
                )
            )
    determinant = basis[0][0] * basis[1][1] - basis[1][0] * basis[0][1]
    require(
        determinant.degree() == N and all(determinant[i] == 0 for i in range(N)),
        'determinant.degree()==N and all(determinant[i]==0 for i in range(N))',
    )
    require(
        sum(degree(row) for row in basis) == N, 'sum(degree(row) for row in basis)==N'
    )
    require(
        position(basis[0]) != position(basis[1]),
        'position(basis[0])!=position(basis[1])',
    )
    for P, B in basis:
        for k in range(N):
            require(
                sum(int(P[k - j]) * c for j, c in items if 0 <= k - j <= P.degree())
                == B[k],
                'sum(int(P[k-j])*c for j,c in items if 0<=k-j<=P.degree())==B[k]',
            )
    return basis


def weighted_median_interval(v1, v2):
    breaks = sorted((F(-y, x), abs(x)) for x, y in zip(v1, v2) if x)
    total = sum(w for _, w in breaks)
    cumulative = 0
    for i, (r, w) in enumerate(breaks):
        cumulative += w
        if 2 * cumulative >= total:
            return r, breaks[i + 1][0] if 2 * cumulative == total else r
    raise AssertionError


def shortest(T, rho, K, excluded_root=None):
    """Exact L1 minimum in a rank-two lattice embedded in coefficient space."""
    modulus = 1 << K
    z1, z2 = (1, -rho), (0, modulus)
    v1, v2 = apply(T, z1), apply(T, z2)
    steps = 0
    while True:
        if dot(v2, v2) < dot(v1, v1):
            v1, v2, z1, z2 = v2, v1, z2, z1
        mu = combine.near(dot(v1, v2), dot(v1, v1))
        if not mu:
            break
        v2 = add(v2, v1, -mu)
        z2 = add(z2, z1, -mu)
        steps += 1
    lo, hi = weighted_median_interval(v1, v2)

    def candidates(k2):
        centers = {int((r * k2).__floor__()) for r in (lo, hi)}
        for center in centers:
            for k1 in range(center - 3, center + 4):
                z = add(scale(z1, k1), z2, k2)
                if not z[0] & 1:
                    continue
                if excluded_root is not None and z[0] * excluded_root + z[1] == 0:
                    continue
                v = add(scale(v1, k1), v2, k2)
                yield l1(v), z, k1, k2

    initial = [row for k2 in range(-2, 3) for row in candidates(k2)]
    require(initial, 'initial')
    best = min(initial)
    q1, q2, cross = dot(v1, v1), dot(v2, v2), dot(v1, v2)
    gram = q1 * q2 - cross * cross
    require(gram > 0, 'gram>0')
    kmax = isqrt(best[0] * best[0] * q1 // gram)
    require(kmax <= 1000, 'kmax<=1000' + ': ' + str(kmax))
    for k2 in range(-kmax, kmax + 1):
        for row in candidates(k2):
            if row < best:
                best = row
    cost, z, _, _ = best
    if z[0] < 0:
        z = scale(z, -1)
    require(
        gcd(*z) == 1 and (z[0] * rho + z[1]) % modulus == 0,
        'gcd(*z)==1 and (z[0]*rho+z[1])%modulus==0',
    )
    require(cost == l1(apply(T, z)), 'cost==l1(apply(T,z))')
    return z, cost, dict(gauss_steps=steps, exhaustive_second_coordinate_bound=kmax)


def check_shortest():
    count = 0
    for K in range(3, 8):
        for rho in (1, 3, 7):
            for T in (
                ((1, 0), (0, 1)),
                ((3, -2), (1, 4)),
                ((1, -5), (0, 2)),
                ((1, 0), (0, 1), (2, -3), (4, 1)),
            ):
                for root in (None, rho):
                    z, cost, _ = shortest(T, rho, K, root)
                    if len(T) == 2:
                        zz, cc, _ = combine.shortest(T, rho, K, root)
                        require(cost == cc, 'cost==cc')
                    else:
                        for a in range(-cost, cost + 1):
                            if not a & 1:
                                continue
                            for b in range(-cost, cost + 1):
                                if (a * rho + b) % (1 << K) or (
                                    root is not None and a * root + b == 0
                                ):
                                    continue
                                require(
                                    l1(apply(T, (a, b))) >= cost,
                                    'l1(apply(T,(a,b)))>=cost',
                                )
                    count += 1
    return count


def case(kind, N):
    controls = {
        'seed7': (7, 3, 1),
        'seed63728127': (63728127, 3, 1),
        'minus5': (5, 3, -1),
        'five13': (13, 5, 1),
    }
    multiplier = 3
    eta = 1
    actual_seed = None
    if kind in controls:
        actual_seed, multiplier, eta = controls[kind]
        f = orbit_coefficients(actual_seed, N + 1, multiplier, eta)
    elif kind == 'burst':
        letters = burst_word(300)
        f = word_coefficients(letters, N + 1)
    else:
        d = (
            forms.depths('tm', 2000)
            if kind == 'tm'
            else [4 + i * i for i in range(1000)]
        )
        f = coefficients(d, N + 1)
    basis = module(f, N)
    n = max(degree(row) for row in basis)
    require(n < N, 'n<N')
    normal = all(degree(row) == n for row in basis)
    require(normal == (N == 2 * n), 'normal==(N==2*n)')
    even_power = 1 + sum(c for j, c in f.items() if j <= N)
    require(
        even_power > 0 and even_power & (even_power - 1) == 0,
        'even_power>0 and even_power&(even_power-1)==0',
    )
    E_N = even_power.bit_length() - 1
    H = N + E_N + 1
    weights = [2**i * multiplier ** (n - i) for i in range(n + 1)]
    prec = max(3 * N + 256, H + 128)
    source = (
        actual_seed
        if actual_seed is not None
        else (
            word_source(letters, prec)
            if kind == 'burst'
            else verify_forms.original_seed(d, prec)
        )
    )
    rows = []
    for P, B in basis:
        pp = [int(P[i]) for i in range(n + 1)]
        bb = [int(B[i]) for i in range(n + 1)]
        aa = dot(pp, weights)
        a = (multiplier - 2) * aa
        b = eta * (dot(bb, weights) + aa)
        content = gcd(a, b)
        require(content, 'content')
        z = (a // content, b // content)
        exact_value = z[0] * source + z[1]
        residue = exact_value % (1 << prec)
        if actual_seed is not None and exact_value == 0:
            v = None
        else:
            require(residue, 'residue')
            v = forms.v2(residue)
        cost = F(sum(abs(p) * w for p, w in zip(pp, weights)), content)
        rows.append(dict(P=pp, B=bb, z=z, content=content, v=v, cost=cost))
    # Use a fixed, complete prefix horizon t_N+1, rather than selecting it
    # from the valuations of successful rows. Rational lifting makes the
    # image matrix invertible at any requested source congruence.
    u1, u2 = [row['z'] for row in rows]
    D = combine.det(u1, u2)
    K = forms.v2(D)
    kappa = lcm(*(row['content'] for row in rows))
    Q = [scale(row['P'], kappa // row['content']) for row in rows]
    T = [
        (
            w * (Q[0][i] * u2[1] - Q[1][i] * u1[1]),
            w * (-Q[0][i] * u2[0] + Q[1][i] * u1[0]),
        )
        for i, w in enumerate(weights)
    ]
    unguarded = None
    source_rho = source % (1 << H)
    if actual_seed is not None:
        uz, uc, us = shortest(T, source_rho, H)
        unguarded = dict(
            pair_hex=combine.hx(uz),
            is_actual_root=uz[0] * actual_seed + uz[1] == 0,
            capped_paid_surplus=H - combine.lgq(F(uc, kappa * abs(D))),
        )
    # L3184 permits rational preimages. Optimizing the actual H-bit source
    # class, then clearing the preimage, charges all odd and even image
    # content by the subsequent exact image and evaluation checks.
    z, rawcost, search = shortest(T, source_rho, H, actual_seed)
    cost = F(rawcost, kappa * abs(D))
    coeff = (F(combine.det(z, u2), D), F(combine.det(u1, z), D))
    P = [(coeff[0] * Q[0][i] + coeff[1] * Q[1][i]) / kappa for i in range(n + 1)]
    den = lcm(*(p.denominator for p in P))
    pp = [int(p * den) for p in P]
    bp = [
        sum(pp[i] * f.get(k - i, 0) for i in range(min(k, n) + 1)) for k in range(n + 1)
    ]
    for k in range(n + 1, N):
        require(
            sum(pp[i] * f.get(k - i, 0) for i in range(n + 1)) == 0,
            'sum(pp[i]*f.get(k-i,0) for i in range(n+1))==0',
        )
    aa = dot(pp, weights)
    a = (multiplier - 2) * aa
    b = eta * (dot(bp, weights) + aa)
    require((a, b) == scale(z, den), '(a,b)==scale(z,den)')
    require(gcd(a, b) == den, 'gcd(a,b)==den')
    require(
        cost == F(sum(abs(p) * w for p, w in zip(pp, weights)), den),
        'cost==F(sum(abs(p)*w for p,w in zip(pp,weights)),den)',
    )
    value = (z[0] * source + z[1]) % (1 << prec)
    require(value, 'value')
    val = forms.v2(value)
    require(val >= H, 'val>=H')
    root = (-z[1] // z[0]) if -z[1] % z[0] == 0 else None
    control_width = None
    if actual_seed is not None:
        require(z[0] * actual_seed + z[1] != 0, 'z[0]*actual_seed+z[1]!=0')
        width = max(
            abs(
                F((multiplier - 2) * actual_seed + eta)
                + eta
                * sum(
                    (F(c * 2**j, multiplier**j) for j, c in f.items() if j <= k), F(0)
                )
            )
            for k in range(n + 1)
        )
        require(
            abs(z[0] * actual_seed + z[1]) <= cost * width,
            'abs(z[0]*actual_seed+z[1])<=cost*width',
        )
        require(F(1 << H) / cost <= width, 'F(1<<H)/cost<=width')
        if kind == 'minus5':
            require(F(1 << H) / cost < 4, 'F(1<<H)/cost<4')
        if kind == 'five13':
            require(F(1 << H) / cost < 40, 'F(1<<H)/cost<40')
        control_width = combine.lgq(width)
    return dict(
        kind=kind,
        N=N,
        n=n,
        H=H,
        E_N=E_N,
        normal_cut=normal,
        primitive_image_determinant_two_exponent=K,
        rows=[
            dict(
                P_hex=combine.hx(r['P']),
                B_hex=combine.hx(r['B']),
                pair_hex=combine.hx(r['z']),
                full_content_hex=hex(r['content']),
                valuation=r['v'],
                cost_num_den_hex=combine.hx(
                    (r['cost'].numerator, r['cost'].denominator)
                ),
                paid_surplus=None
                if r['v'] is None
                else r['v'] - combine.lgq(r['cost']),
            )
            for r in rows
        ],
        pair_hex=combine.hx(z),
        valuation=val,
        primitive_height_bits=l1(z).bit_length(),
        positive_integer_root=root is not None and root > 0,
        root_sign=-1 if z[0] * z[1] > 0 else 1,
        P_hex=combine.hx(pp),
        full_image_content_hex=hex(den),
        cost_num_den_hex=combine.hx((cost.numerator, cost.denominator)),
        capped_paid_surplus=H - combine.lgq(cost),
        capped_paid_log2_floor=combine.floorlogq(F(1 << H) / cost),
        actual_paid_surplus=val - combine.lgq(cost),
        actual_paid_log2_floor=combine.floorlogq(F(1 << val) / cost),
        ordinary_surplus=val - forms.lg(l1(z)),
        unguarded=unguarded,
        control_width_log2=control_width,
        **search,
    )
