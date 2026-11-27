"""Exact moment polygons, integer lattices and finite functional graphs."""

from fractions import Fraction as F
from itertools import combinations
from math import gcd


def require(condition, message):
    if not condition:
        raise ValueError(message)


def cycle(word, m=3, c=1):
    """Return common reduced numerators and denominator for the literal word."""
    word = tuple(word)
    require(bool(word) and all(e >= 1 for e in word), 'positive exponent word')
    n, power = 0, 1
    for e in word:
        n = m * n + c * power
        power <<= e
    denominator = power - m ** len(word)
    require(denominator != 0, 'nonzero conductor')
    z = F(n, denominator)
    values = []
    for e in word:
        values.append(z)
        z = (m * z + c) / (1 << e)
    require(z == values[0], 'literal periodic rows')
    q = 1
    for z in values:
        q = q * z.denominator // gcd(q, z.denominator)
    return [int(z * q) for z in values], q


def step(z, m, c):
    t = m * z + c
    require(t > 0 and t % 2 == 0, 'positive even affine numerator')
    e = (t & -t).bit_length() - 1
    return t >> e, e


def cross(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def hull(points):
    points = sorted(set(points))
    if len(points) <= 2:
        return points
    halves = []
    for ordered in (points, list(reversed(points))):
        half = []
        for p in ordered:
            while len(half) >= 2 and cross(half[-2], half[-1], p) <= 0:
                half.pop()
            half.append(p)
        halves.append(half[:-1])
    return halves[0] + halves[1]


def inside(polygon, p):
    if len(polygon) == 1:
        return p == polygon[0]
    if len(polygon) == 2:
        a, b = polygon
        return cross(a, b, p) == 0 and all(
            min(a[j], b[j]) <= p[j] <= max(a[j], b[j]) for j in (0, 1)
        )
    return all(cross(a, b, p) >= 0 for a, b in zip(polygon, polygon[1:] + polygon[:1]))


def face(points, p):
    polygon = hull(points)
    require(inside(polygon, p), 'point belongs to moment hull')
    if p in polygon:
        return [p]
    if len(polygon) == 2:
        return points
    for a, b in zip(polygon, polygon[1:] + polygon[:1]):
        if cross(a, b, p) == 0:
            return [q for q in points if cross(a, b, q) == 0]
    return points


def lattice_index(points):
    a = points[0]
    return gcd(*(abs(cross(a, b, c)) for b, c in combinations(points, 2)))


def strip(n, m):
    require(n > 0 and m in (3, 5), 'prime multiplier localization')
    while n % m == 0:
        n //= m
    return n


def member(points, p, m):
    """Affine membership over Z[1/m], including line and point cases."""
    a = points[0]
    if all(q == a for q in points):
        return p == a
    d = lattice_index(points)
    if d:
        new = gcd(d, *(abs(cross(a, q, p)) for q in points))
    else:
        if any(cross(a, q, p) for q in points):
            return False
        d = gcd(*(abs(q[j] - a[j]) for q in points for j in (0, 1)))
        new = gcd(d, abs(p[0] - a[0]), abs(p[1] - a[1]))
    return strip(d, m) == strip(new, m)


def closed_core(edges):
    current = set(edges)
    sizes = [len(current)]
    while True:
        incoming = {edges[z] for z in current if edges[z] in current}
        following = {z for z in current if edges[z] in current and z in incoming}
        if following == current:
            break
        current = following
        sizes.append(len(current))
    found, seen = [], set()
    for z in sorted(current):
        if z in seen:
            continue
        values, p = [], z
        while p not in seen:
            seen.add(p)
            values.append(p)
            p = edges[p]
        require(p == z, 'finite functional core consists of cycles')
        found.append(values)
    return found, sizes


def graph(values, word, m, c, mode, lower=None):
    """Complete odd-integer domain; no orbit-length or mass cutoff."""
    points = list(zip(values, [1 << e for e in word]))
    polygon = hull(points)
    lo = min(values) if lower is None else lower
    edges, excluded = {}, []
    for z in range(lo, max(values) + 1, 2):
        following, e = step(z, m, c)
        point = (z, 1 << e)
        if mode == 'signed':
            keep = member(points, point, m)
        else:
            keep = inside(polygon, point)
            if keep and mode == 'localized':
                keep = member(face(points, point), point, m)
                if not keep:
                    excluded.append((z, e))
        if keep:
            edges[z] = following
    cycles, sizes = closed_core(edges)
    require(any(set(v) == set(values) for v in cycles), 'integer source survives')
    return {
        'vertices': len(edges),
        'cycles': cycles,
        'sizes': sizes,
        'excluded': excluded,
    }


def compositions(total, length):
    for cuts in combinations(range(1, total), length - 1):
        stops = (0,) + cuts + (total,)
        yield tuple(stops[i + 1] - stops[i] for i in range(length))


def canonical(word):
    return min(word[j:] + word[:j] for j in range(len(word)))


def record(word, m=3, c=1):
    p, q = cycle(word, m, c)
    values = [F(n, q) for n in p]
    points = list(zip(values, [1 << e for e in word]))
    return {
        'word': tuple(word),
        'p': p,
        'q': q,
        'values': values,
        'points': points,
        'hull': hull(points),
        'max': max(values),
        'min': min(values),
    }


def contains(source, target):
    return all(inside(source['hull'], p) for p in target['points'])


def normalize(intervals):
    out = []
    for a, b in sorted(intervals):
        if a > b:
            continue
        if out and a <= out[-1][1]:
            out[-1] = (out[-1][0], max(b, out[-1][1]))
        else:
            out.append((a, b))
    return out


def rank_mod(rows, p):
    basis = {}
    for row in rows:
        v = [x % p for x in row]
        for j, u in sorted(basis.items()):
            a = v[j]
            v = [(x - a * y) % p for x, y in zip(v, u)]
        pivot = next((j for j, x in enumerate(v) if x), None)
        if pivot is not None:
            inv = pow(v[pivot], -1, p)
            basis[pivot] = [(x * inv) % p for x in v]
    return len(basis)


def prefix(delta, d, word):
    """An ordinary rational prefix with exact denominator d at every phase."""
    M = (1 << delta) - 1
    require(delta >= 2 and d > 0 and gcd(d, 6 * M) == 1, 'prefix domain')
    C, power = 0, 1
    for e in word:
        require(e >= 1 and e % delta == 1, 'permitted exponent')
        t = ((1 << (e - 1)) - 1) // M
        C = 3 * C + power * t
        power <<= e
    residue = (-d * C * pow(3 ** len(word), -1, power)) % power
    j = ((1 - residue) * pow(power, -1, d)) % d
    u = residue + power * j + power * d
    numerators = [2 * M * u - d]
    for e in word:
        t = ((1 << (e - 1)) - 1) // M
        u, remainder = divmod(3 * u + d * t, 1 << e)
        require(remainder == 0 and u > 0, 'integral positive prefix mean')
        numerators.append(2 * M * u - d)
    return numerators
