"""Exact rational hulls and independent inverse-parity residues.

Local elimination and certified two-dimensional minima reuse the retained
L3965 evidence helpers; all inputs are read by repository-relative path.
"""

import importlib.util
from fractions import Fraction
from pathlib import Path

from flint import fmpq as Q

ROOT = Path(__file__).resolve().parents[6]
path = (
    ROOT
    / 'wiki/theory/g1_tower/L3965_nonconvex_full_content_image/evidence/util/joint_metric.py'
)
spec = importlib.util.spec_from_file_location('source_quotient_metric', path)
jm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(jm)
require = jm.require


def det(v, w):
    return v[0] * w[1] - v[1] * w[0]


def moments(ds, gs, count, multiplier=3):
    S = G = 0
    out = []
    for j in range(count):
        if j:
            S += ds[j]
            G += gs[j - 1]
        out.append(Fraction((2 ** gs[j] - 1) * 2 ** (S + G), multiplier**S))
    return out


def source_residue(ds, gs, bits, multiplier=3, eta=1):
    t = o = C = 0
    modulus = 1 << bits
    for d, g in zip(ds, gs):
        for bit, count in ((1, d), (0, g)):
            for _ in range(count):
                if bit:
                    C = (multiplier * C + eta * (1 << t)) % modulus
                    o += 1
                t += 1
                if t == bits:
                    return (
                        -C * pow(pow(multiplier, o, modulus), -1, modulus)
                    ) % modulus
    raise ValueError('source word does not cover the requested guard')


def convex_hull(records):
    unique = {tuple(map(str, x['point'])): x for x in records}
    points = sorted(unique.values(), key=lambda x: tuple(x['point']))

    def cross(a, b, c):
        return det(
            [x - y for x, y in zip(b['point'], a['point'])],
            [x - y for x, y in zip(c['point'], a['point'])],
        )

    def half(items):
        out = []
        for point in items:
            while len(out) >= 2 and cross(out[-2], out[-1], point) <= 0:
                out.pop()
            out.append(point)
        return out

    return half(points)[:-1] + half(list(reversed(points)))[:-1]


def tm(count):
    depths = [4]
    for i in range(count - 1):
        depths.append(depths[-1] + 1 + i.bit_count() % 2)
    return depths, [1] * count


def irregular(count, seed=7):
    import random

    rng = random.Random(seed)
    depths = [4]
    for _ in range(count - 1):
        depths.append(depths[-1] + rng.choice([1, 1, 2, 3]))
    return depths, [1] * count


def v2(value):
    return jm.v2q(Q(value.numerator, value.denominator))


def strip6(value):
    value = abs(value)
    for prime in (2, 3):
        while value and value % prime == 0:
            value //= prime
    return value
