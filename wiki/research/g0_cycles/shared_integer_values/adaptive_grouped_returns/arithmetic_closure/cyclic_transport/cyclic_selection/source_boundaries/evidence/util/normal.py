"""Offset-43 normal form and its complete bounded offset calibration."""

from fractions import Fraction as F
from itertools import product
from math import gcd

from .core import need, valuation
from .returns import weights


def verify_normal(word, row):
    k, e, c, d = (row[key] for key in ('K', 'E', 'C', 'D'))
    ws = weights(word, k)
    cz = 256 * sum(ws)
    need(c + d == 258 * sum(ws), 'canonical numerator weight identity')
    zs = [128 * (x + 1) / 3 for x in row['anchors']]
    need(zs[0] == F(43 * cz, d), 'normal-form closure numerator')
    qz = d // gcd(d, cz)
    need(qz == 43 * row['q'], 'missing-43 denominator distinction')
    need(valuation(d, 43) == 1 and valuation(cz, 43) == 0, 'local missing-43 valuation')
    mod = 43**4
    product_ratio = F(1)
    for i, a in enumerate(word):
        z, nxt = zs[i], zs[(i + 1) % len(word)]
        need(nxt == F(3 ** (a + 4), 2 ** (a + 8)) * z + 43, 'offset-43 edge')
        need(gcd(z.denominator, 6) == 1, 'valuation domain')
        need(valuation(z.numerator, 2) == a + 8, 'exact binary letter')
        gap = nxt - 43
        need(
            gap.denominator % 3 != 0 and valuation(gap.numerator, 3) == a + 4,
            'exact ternary letter',
        )
        product_ratio *= gap / z
        if z >= 5632:
            need((nxt > z) == (a >= 3), 'monotone dictionary above source floor')
        need(gcd(z.denominator, 43) == 1 and z.numerator % 43 != 0, '43-adic unit')
        residue = z.numerator * pow(z.denominator, -1, mod) % mod
        next_residue = nxt.numerator * pow(nxt.denominator, -1, mod) % mod
        need(
            (pow(3, a + 4, mod) * pow(2 ** (a + 8), -1, mod) * residue + 43) % mod
            == next_residue,
            '43-adic edge at precision four',
        )
    need(product_ratio == F(3**k, 2**e), 'cyclic product identity')
    return qz.bit_length()


def offset_census():
    # Enumerating all words also covers all necklaces; repetitions do not
    # change the set of primitive denominators being claimed.
    small = set()
    powers = [(3 ** (a + 4), a + 8) for a in range(11)]
    for length in range(1, 6):
        for word in product(range(11), repeat=length):
            cz = k = e = 0
            for a in word:
                p3, inc = powers[a]
                e += inc
                cz = p3 * cz + 2**e
                k += a + 4
            d = 2**e - 3**k
            if d > 0:
                least = d // gcd(d, cz)
                if least < 2000:
                    small.add(least)
    return sorted(small)
