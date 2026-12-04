"""Replay native paths, multiplicative balances and endpoint completions."""

from collections import Counter
from itertools import combinations
from math import isqrt, prod

from sympy import factorint

from checks import require


def orbit(n, multiplier=3, offset=1):
    z = multiplier * n + offset
    require(z > 0, 'positive native image before division')
    exponent = (z & -z).bit_length() - 1
    return z >> exponent, exponent


def verify(starts, ends, kind):
    require(prod(starts) == prod(ends), 'endpoint product balance')
    require(sum(starts) == sum(ends), 'endpoint first moment balance')
    if kind == 'Q2':
        require(
            sum(x * x for x in starts) == sum(x * x for x in ends),
            'endpoint second moment balance',
        )
    elif kind == 'Q01':
        require(
            prod(x + 1 for x in starts) == prod(x + 1 for x in ends),
            'endpoint shifted product balance',
        )
    else:
        raise ValueError(kind)


def polynomial(roots):
    coefficients = [1]
    for root in roots:
        new = [0] * (len(coefficients) + 1)
        for index, value in enumerate(coefficients):
            new[index] -= root * value
            new[index + 1] += value
        coefficients = new
    return coefficients


def replay_paths(witness):
    inputs, outputs, exponents, vertices = [], [], [], []
    for item in witness['paths']:
        path, word = item['path'], item['word']
        require(len(path) == len(word) + 1, 'path length and exponent length')
        vertices.extend(path)
        for n, y, exponent in zip(path, path[1:], word):
            require(orbit(n) == (y, exponent), 'literal native edge')
            inputs.append(n)
            outputs.append(y)
            exponents.append(exponent)
    require(len(vertices) == len(set(vertices)) == 50, 'four disjoint native paths')
    require(
        len(set(inputs)) == len(set(outputs)) == len(inputs) == 46,
        '46 distinct inputs and outputs',
    )
    require(min(inputs + outputs) > 3 and max(vertices) == 2693, 'path height scope')
    require(sum(exponents) == 73, 'total exponent 73')
    require(2**73 > 3**46 and 4 * 73 < 7 * 46, 'positive conductor and thin type')
    verify(inputs, outputs, 'Q2')
    starts, ends = witness['starts'], witness['ends']
    require(set(inputs) - set(outputs) == set(starts), 'exact start boundary')
    require(set(outputs) - set(inputs) == set(ends), 'exact end boundary')
    verify(starts, ends, 'Q2')
    require(
        sum(starts) == 1260 and sum(n * n for n in starts) == 559300, 'boundary moments'
    )
    difference = [a - b for a, b in zip(polynomial(starts), polynomial(ends))]
    require(difference == [0, 3133440, 0, 0, 0], 'boundary polynomial difference')
    require(
        prod(a + 1 for a in starts) - prod(b + 1 for b in ends) == -3133440,
        'Q2 witness does not satisfy Q01',
    )


def replay_weighted(witness):
    edges = witness['edges']
    require(
        all(n > 0 and y > 0 and weight > 0 for n, y, e, weight in edges),
        'positive integer weighted edges',
    )
    for n, y, exponent, weight in edges:
        require(orbit(n) == (y, exponent), 'weighted native edge')
    require(sum(weight for n, y, e, weight in edges) == witness['K'], 'weighted length')
    require(
        sum(e * weight for n, y, e, weight in edges) == witness['A'],
        'weighted exponent',
    )
    # Avoid constructing powers with hundreds of millions of bits: prime
    # valuation equality is exactly equivalent to these integer products.
    for shift in witness['shifts']:
        valuation = Counter()
        for n, y, e, weight in edges:
            for prime, power in factorint(y + shift).items():
                valuation[int(prime)] += weight * int(power)
            for prime, power in factorint(n + shift).items():
                valuation[int(prime)] -= weight * int(power)
        require(
            all(value == 0 for value in valuation.values()), 'weighted shifted product'
        )
    for power, value in witness['moments'].items():
        r = int(power)
        actual = sum(weight * (y**r - n**r) for n, y, e, weight in edges)
        require(actual == int(value), 'weighted power moment')


def brute_completion(a, b, c, d, kind, height, minimum=1, avoid_three=False):
    """Independent bounded enumeration of endpoints, without factorization."""
    p, q, delta = a * b, c * d, a + b - c - d
    out = set()
    numbers = [
        n for n in range(minimum, height + 1) if n % 2 and (not avoid_three or n % 3)
    ]
    for e, f in combinations(numbers, 2):
        if p * e * f % q:
            continue
        total, product = e + f + delta, p * e * f // q
        discriminant = total * total - 4 * product
        if discriminant < 0:
            continue
        root = isqrt(discriminant)
        if root * root != discriminant or (total - root) % 2:
            continue
        g, h = (total - root) // 2, (total + root) // 2
        if not (minimum <= g < h <= height) or g % 2 == 0 or h % 2 == 0:
            continue
        if avoid_three and (g % 3 == 0 or h % 3 == 0):
            continue
        aa, bb = (a, b, e, f), (c, d, g, h)
        if len(set(aa) | set(bb)) != 8:
            continue
        if kind == 'Q2' and sum(x * x for x in aa) != sum(x * x for x in bb):
            continue
        if kind == 'Q01' and prod(x + 1 for x in aa) != prod(x + 1 for x in bb):
            continue
        out.add((aa, bb))
    return out


def first_boundary(n, boundary, limit=1000):
    path = [n]
    for _ in range(limit):
        y, exponent = orbit(path[-1])
        path.append(y)
        if y in boundary or y <= 3 or y in path[:-1]:
            return path
    raise ValueError('native joining check exhausted its stated step limit')
