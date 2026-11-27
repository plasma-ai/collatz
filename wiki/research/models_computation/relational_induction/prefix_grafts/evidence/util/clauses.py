"""Native clauses, exact original prices, and bounded failure witnesses."""

import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

from .common import (
    A, B, D, V, affine, follow, parameters, reachable, require, step, valuation,
)


def graft():
    for r, u, n, h in ((2, 25219, 100875, 62975),
                       (4, 21067, 337071, 210431),
                       (10, 9043, 9260031, 5780991)):
        require(n == 2**r * u - 1 and (8 * n + 3) % 3**8 == 0,
                'bounded prefix source guard')
        require(u % 4 == 3 and 0 < h < n and 6561 * h == 4096 * n - 5025,
                'bounded prefix head and price')
        require(follow(h, 'O' * 9 + 'E' * 4) == step(n), 'bounded prefix merger')
        require(follow(h, 'O' * 9 + 'E' * 4 + 'O' * (r - 1)) == 3**r * u - 1,
                'unbounded common odd-tail identity calibration')
    require(pow(2, 4374, 3**8) == 1, 'fixed exponent progression')
    a, c, d = affine('O' * 9 + 'E' * 4)
    require((a, c, d) == (3**9, 19171, 2**13), 'graft affine certificate')
    z = 5631
    require((3**8 * z + 929) % 2**13 == 0, 'sole possible uniform own-ray residue')
    word = ''
    for _ in range(13):
        word += 'O' if z % 2 else 'E'
        z = step(z)
    require(word == 'O' * 9 + 'E' * 4, 'uniform own-ray decoder counterexample')
    require(9121 - 2**14 < 0, 'larger own-ray skips require a negative carry')


def half_family():
    for r in range(1, 15):
        require(2**(11 * r + 3) - 3**(7 * r + 1) > 29, 'earlier donor pays')
    require(2**168 < 3**106 and 2**11 < 3**7, 'earlier donor fails from r15')
    require(parameters(22)[2] > F(1, 2) > parameters(23)[2], 'half-price boundary')
    for r in range(15, 23):
        _, _, kappa, beta = parameters(r)
        require((kappa - F(1, 2)) * (5 + 4**84) + beta + F(7, 2) > 0,
                'uniform half-family original price')
        a, c, d = affine('OOE' + V * r + B * 5)
        # Equality of both coefficients and constants, not just a replay.
        require(F(a, d) * kappa == 3 and F(a * beta + c, d) == -17,
                'full source affine identity')
        for s in (84, 85, 120):
            u, y, n = reachable(r, s, 1, 2)
            h = (y - 7) // 2
            require(0 < h < n, 'literal original head price')
            require(follow(9**s * u - 1, 'EE') == follow(h, 'O' * (2 * s - 1) + 'EO'),
                    'literal half-family merger')


def ladder():
    data = json.loads((Path(__file__).parents[1] / 'assets' / 'ladder.json').read_text())
    used = set()
    counts = {1: 0, 3: 0, 5: 0}
    for row in data['hits']:
        d, i, r = row['bits'], row['skip'], row['x_residue']
        sw, hw = row['source_word'], row['head_word']
        a, c, den = affine(sw)
        aa, cc, dd = affine(hw)
        require(len(sw) == len(hw) == d and den == dd,
                'ladder clocks and denominators')
        require(aa == 3**i * a and cc - aa == c - a, 'ladder affine identity')
        xx = 3**i * ((r * pow(3**i, -1, 2**d)) % 2**d + 2**d)
        require(follow(xx - 1, sw) == follow(xx // 3**i - 1, hw),
                'ladder native binary cylinder')
        require(i < 168, 'ladder head has a positive odd-run length')
        for residue in range(r, 2**20, 2**d):
            require(residue % 2 and residue not in used, 'disjoint ladder cylinders')
            used.add(residue)
        counts[i] += 1
    require(counts == {1: 2746, 3: 417, 5: 26}, 'retained ladder counts')
    require(len(used) == 293514 and 3 not in used, 'finite coverage and uncovered guard')


def rational_anchor():
    c = -F(70 * 3**35 - 17 * D, A - D)
    require(c == -F(1052249959640429666, 5979447221143249), 'reduced compound center')
    modulus = c.denominator
    require(gcd(modulus, 6) == 1, 'persistent odd denominator')
    powers = {}
    v = 1
    for length in range(1, 5001):
        v = 2 * v % modulus
        powers.setdefault(v, []).append(length)
    v, hits = 1, []
    for k in range(1, 5001):
        v = 3 * v % modulus
        for length in powers.get(v, []):
            if k <= length and 2**length < 3**k:
                hits.append((length, k))
    require(hits == [(57 * j, 36 * j) for j in range(1, 88)],
            'complete same-denominator count window')


def deep_guard():
    depth, ys, kappa, _ = parameters(15)
    target = -2 * pow(3 * ys - 17, -1, 3**(depth + 1)) % 3**(depth + 1)
    exponent, period, modulus = 0, 1, 3
    for _ in range(depth):
        modulus *= 3
        digits = [j for j in range(3)
                  if pow(4, exponent + j * period, modulus) == target % modulus]
        require(len(digits) == 1, 'unique next ternary power digit')
        exponent += digits[0] * period
        period *= 3
    e = 2 * exponent
    require(e > 0 and pow(2, e, 3**288) == target, 'compatible r15 inverse guard')
    require(2 * e + 9 > 288, 'deeper guard extends the existing precision')
    require(F(3, 2) * F(2, 3)**9 < F(1, 2) < kappa,
            'uniform upper bound for deeper-head slope')


def actual_selector():
    _, _, n = reachable(15, 87, 11, 4)
    require(n.bit_length() == 631, 'fixed selector source size')
    k = n.bit_length() - 1
    p2, p3 = 2**k, 3**k
    z, clock, tested, largest, hits = n, 0, 0, 0, []
    while z >= n:
        require(clock <= 1161, 'fixed trajectory has a bounded witness')
        doubled, e = z, 0
        while p2 * (doubled + 1) <= p3 * n:
            tested += 1
            largest = max(largest, e)
            a = min(valuation(doubled + 1), k)
            if a:
                h = 2**a * ((doubled + 1) // 3**a) - 1
                if 0 < h < n:
                    require(follow(h, 'O' * a + 'E' * e) == z, 'literal selector merger')
                    hits.append((clock, a, e))
                    break
            e += 1
            doubled *= 2
        z = step(z)
        clock += 1
    require((clock, tested, largest, hits) == (1161, 383403, 368, [(1160, 2, 0)]),
            'complete pre-descent one-block selector test')


def controls():
    def cycle(n, q, sign):
        seen, values = {}, []
        while n not in seen:
            require(len(values) < 1000, 'finite control witness')
            seen[n] = len(values)
            values.append(n)
            n = (q * n + sign) // 2 if n % 2 else n // 2
        return set(values[seen[n]:])

    for q, sign, left, right in ((3, -1, 3, 7), (5, 1, 3, 13)):
        require(cycle(left, q, sign).isdisjoint(cycle(right, q, sign)),
                'unresolved native control cycles')
    require(follow(3, 'OO') == 8 and step(7) == 11, 'projection does not merge')
    require(abs(step(11) - step(8)) == 13 > 3, 'difference does not decrease')
    require(cycle(5, 3, -1).isdisjoint(cycle(1, 3, -1)),
            'smaller rounded head does not license co-orbiting')
