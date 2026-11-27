"""Exact shared arithmetic; all checks remain active under Python -O."""

import gzip
import json
import math
from pathlib import Path

import flint

from tools import Checker

Q = flint.fmpq
CHECK = Checker(quiet=True)
HERE = Path(__file__).resolve().parents[1]
PREFIX = HERE.parents[1] / 'prefix_selection' / 'evidence'


def require(name, condition):
    if not CHECK.check(name, bool(condition)):
        raise ArithmeticError(name)


def asset(family, kind):
    with gzip.open(PREFIX / 'assets' / f'{family}_{kind}.json.gz', 'rt') as stream:
        return json.load(stream)


def rq(value):
    return Q(*value) if isinstance(value, list) else Q(value)


def gauge(poly, z):
    return max(
        (f['lam'][0] * z[0] + f['lam'][1] * z[1]) / rq(f['b']) for f in poly['facets']
    )


def vprime(value, prime):
    if not value:
        return None
    value, exponent = abs(int(value)), 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def nullspace(rows, columns):
    if not rows:
        return [[Q(int(i == j)) for i in range(columns)] for j in range(columns)]
    reduced, rank = flint.fmpq_mat(rows).rref()
    pivots = [next(j for j in range(columns) if reduced[i, j]) for i in range(rank)]
    return [
        [
            Q(int(i == j)) if i not in pivots else -reduced[pivots.index(i), j]
            for i in range(columns)
        ]
        for j in range(columns)
        if j not in pivots
    ]


def integral(vector):
    denominator = math.lcm(*(int(v.denominator) for v in vector))
    values = [int(v * denominator) for v in vector]
    content = math.gcd(*values)
    return [v // content for v in values]


def balanced(count):
    """Exact floors for L3185, without logarithmic floating-point choices."""
    anchors = []
    total_d = total_g = time = 0
    power = 1
    for i in range(count):
        depth = 4 + ((i + 1).bit_length() - 1) // 4
        power *= 3**depth
        total_d += depth
        next_g = power.bit_length() - 1 - total_d - ((i + 2).bit_length() - 1) // 2
        gap = next_g - total_g
        anchors.append(dict(i=i, d=depth, g=gap, t=time))
        time += depth + gap
        total_g = next_g
    return anchors


def word(kind, length):
    seeds = {
        'real26': (63728127, 3, 1),
        'real43': (7887663552367, 3, 1),
        'plus7': (7, 3, 1),
        'minus5': (5, 3, -1),
        'five1': (1, 5, 1),
    }
    out = []
    if kind in seeds:
        x, a, eta = seeds[kind]
        for _ in range(length):
            bit = x % 2
            out.append(bit)
            x = (a * x + eta) // 2 if bit else x // 2
        return out, seeds[kind][0], a, eta
    if kind == 'balanced':
        for anchor in balanced(length // 4 + 1):
            out.extend([1] * anchor['d'] + [0] * anchor['g'])
            if len(out) >= length:
                break
    else:
        i, depth = 0, 4
        while len(out) < length:
            if kind == 'tm':
                out.extend([1] * depth + [0])
                depth += 1 + (i.bit_count() & 1)
            elif kind == 'burst':
                depth = 16 + i
                count = (3 * (depth + 1) - math.isqrt(depth - 1) - 3) // 4
                out.extend([1] * depth + [0] + [1, 0] * count)
            else:
                raise ValueError(kind)
            i += 1
    return out[:length], None, 3, 1


def coefficients(letters, eta=1):
    even = old_even = 0
    cs, clocks = [], []
    for time, bit in enumerate(letters):
        if bit:
            cs.append(eta * (2**even - 2**old_even))
            clocks.append(time)
            old_even = even
        else:
            even += 1
    return cs, clocks


def residue(letters, bits, a=3, eta=1):
    require('residue uses no unobserved letter', bits <= len(letters))
    deposits = odds = 0
    modulus = 2**bits
    for time, bit in enumerate(letters[:bits]):
        if bit:
            deposits = a * deposits % modulus
            odds += 1
        else:
            deposits = (deposits + eta * 2**time) % modulus
    return -deposits * pow(a**odds, -1, modulus) % modulus
