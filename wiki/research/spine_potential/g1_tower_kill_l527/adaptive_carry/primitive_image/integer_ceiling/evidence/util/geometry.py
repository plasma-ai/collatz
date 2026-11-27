"""Saturation, corrected area sign, paid release and local information checks."""

import math

from common import Q, asset, gauge, require, rq, vprime


def saturation():
    poly = asset('real', 'polygon')[0]
    selected = asset('real', 'selection')[0]
    Y, H = 63728128, selected['bits']
    vertices = [tuple(rq(x) for x in p) for p in poly['vertices']]
    p = max(vertices, key=lambda z: Y * z[0] + z[1])
    b = Y * p[0] + p[1]
    hr, area = gauge(poly, (1, -Y)), rq(poly['area'])
    require('width and root area bounds', 2 * b <= area * hr <= 4 * b)
    target = 2 ** (H - 1)
    x = target * p[0] / b
    lo = 2 * (int((x - 1).numerator) // (2 * int(x.denominator))) + 1
    odd = min((lo, lo + 2), key=lambda j: abs(j - x))
    z = (odd, target - Y * odd)
    require('primitive exact-bit rounding', math.gcd(*z) == 1 and abs(odd - x) <= 1)
    gain = Q(target) / gauge(poly, z)
    lower = b / (1 + b * hr / target)
    require(
        'saturation against complete optimum',
        lower <= gain <= rq(selected['best']['gain']) <= b
        and Y * z[0] + z[1] == target,
    )


def transport():
    polys = asset('burst', 'polygon')
    bits = {s['n']: s['bits'] for s in asset('burst', 'selection')}
    for old, new in zip(polys, polys[1:]):
        chi = max(gauge(new, tuple(rq(c) for c in v)) for v in old['vertices'])
        ratio = rq(new['area']) / rq(old['area'])
        require('scale-invariant distortion lower bound', chi * chi * ratio >= 1)
        require(
            'horizon increases on burst transitions', bits[new['n']] > bits[old['n']]
        )
    for family in ('tm', 'balanced'):
        polys, roots, selections = (
            asset(family, kind) for kind in ('polygon', 'root', 'selection')
        )
        for p0, p1, r0, r1, s1 in zip(
            polys, polys[1:], roots, roots[1:], selections[1:]
        ):
            z = r0['primitive_minimum']['z']
            H0, H1 = r0['bits'], r1['bits']
            V = vprime((z[0] * r1['rho'] + z[1]) % 2**H1, 2)
            if V is not None:
                chi = max(gauge(p1, tuple(rq(c) for c in v)) for v in p0['vertices'])
                gain = Q(2**V) / gauge(p1, z)
                require(
                    'released vector pays its actual transport cost',
                    V >= H0
                    and gain <= rq(s1['best']['gain'])
                    and gain >= Q(2**H0) / (chi * gauge(p0, z)),
                )


def opposite_sign():
    def h0(a, b):
        return abs(a) + 2 * abs(b)

    def h1(a, b):
        return abs(Q(a) - Q(b, 8)) + abs(Q(b, 32))

    vertices0 = [(1, 0), (-1, 0), (0, Q(1, 2)), (0, -Q(1, 2))]
    vertices1 = [(1, 0), (4, 32), (-1, 0), (-4, -32)]
    area1 = (
        abs(
            sum(
                x * v - y * u
                for (x, y), (u, v) in zip(vertices1, vertices1[1:] + vertices1[:1])
            )
        )
        / 2
    )
    require(
        'opposite area sign explicit constants',
        area1 == 64
        and max(h1(*z) for z in vertices0) == 1
        and h0(1, 0) == 1
        and h1(1, 8) == Q(1, 4),
    )
    for a in range(-24, 25):
        for b in range(-128, 129):
            if a == b == 0:
                continue
            if b % 2 == 0:
                require('first capture minimum finite check', h0(a, b) >= 1)
            if b % 4 == 0:
                require('second capture minimum finite check', h1(a, b) >= Q(1, 4))
            V = vprime(b, 2)
            if V is not None and V < 3:
                require(
                    'second exact-bit gain upper bound finite check',
                    Q(2**V) / h1(a, b) <= Q(32, 5),
                )
    require(
        'claimed minima and gains attained',
        Q(1) / h0(0, 1) == Q(1, 2) and Q(1) / h1(0, 1) == Q(32, 5),
    )


def base6():
    for seed, a, eta in (
        (63728127, 3, 1),
        (7887663552367, 3, 1),
        (7, 3, 1),
        (5, 3, -1),
        (1, 5, 1),
    ):
        Y, lead = (a - 2) * seed + eta, 0
        while 6**lead <= Y:
            lead += 1
        for L in (lead, lead + 1, lead + 4, lead + 10):
            u, v = Y, Y + 6**L
            for t in range(L):
                require(
                    'leading perturbation exact local cone',
                    u % 2 == v % 2 and vprime(v - u, 2) == L - t,
                )
                if u % 2 == 0:
                    u, v = a * u // 2, a * v // 2
                else:
                    u, v = (u + eta) // 2, (v + eta) // 2
            require('first disagreement is at the claimed boundary', u % 2 != v % 2)
    require(
        'seed-seven root retained',
        all(Q(9 * (s - 7), 4096) == Q(9, 512) * (Q(s + 1, 8) - 1) for s in (1, 7, 15)),
    )


def run():
    saturation()
    transport()
    opposite_sign()
    base6()
    print('Saturation, corrected capture, paid releases and multiplier controls passed')
