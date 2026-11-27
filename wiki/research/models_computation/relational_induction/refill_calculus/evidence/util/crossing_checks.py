"""Separate small-word crossing oracle, inherited donor transports and dyadic corridors."""

from fractions import Fraction
from .common import (
    affine,
    follow,
    integer_anchor_images,
    native_residue,
    require,
    word_from_residue,
)
from .crossing import B, decode
from itertools import product
from .dyadic import unit_interval_images


def run():
    total = 0
    for P in ['E', 'EOE', 'EEOO', 'EOOOEEE']:
        for s in [1, 2, 3]:
            r = 0
            k, c, d = affine(P)
            H = 1 + k
            N = 17 * 3**k - c
            den = 3**s
            got, _ = decode(P, r, s, 8)
            expected = set()
            a = 0
            while 3 * 2**a <= 8 * den:
                L = d + a
                for bits in product('EO', repeat=L):
                    Q = ''.join(bits)
                    q, cq, _ = affine(Q)
                    total += 1
                    if q != H + s:
                        continue
                    numer = 2**a * N + cq
                    if numer % 3**H:
                        continue
                    p = numer // 3**H
                    if not 0 < p <= 8 * den:
                        continue
                    if p % 3 ** min(s, 2) != 2**a * 7 % 3 ** min(s, 2):
                        continue
                    if 3 * 2**a == 8 * den and 3 * p <= 47 * den:
                        continue
                    expected.add((a, p, Q))
                a += 1
            require(
                {(h['a'], h['p'], h['Q']) for h in got} == expected,
                "crossing_checks: {(h['a'], h['p'], h['Q']) for h in got} == expected",
            )
    print('crossing decoder agrees with exhaustive word oracle:', total, 'words')
    for count in [1, 2, 5]:
        P = B * count + 'EOE'
        r = 15
        K = 106
        k, c, d = affine(P)
        H = K + k
        N = 17 * 3**k - c
        w2 = (native_residue(P) + 17) * pow(3**K, -1, 2**d) % 2**d
        for s, a, p in [(7, 177, 25675), (8, 179, 99073)]:
            den = 3**s
            L = a + d
            Q = word_from_residue((2**a * w2 - p) * pow(den, -1, 2**L) % 2**L, L)
            qq, cq, _ = affine(Q)
            require(
                qq == H + s and 2**a * N + cq == 3**H * p,
                'crossing_checks: qq == H + s and 2 ** a * N + cq == 3 ** H * p',
            )
            w3 = p * pow(2**a, -1, den) % den
            require(
                w3 % 9 == 47 * pow(2**168, -1, 9) % 9,
                'crossing_checks: w3 % 9 == 47 * pow(2 ** 168, -1, 9) % 9',
            )
            w = w2 + 2**d * ((w3 - w2) * pow(2**d, -1, den) % den)
            h = (2**a * w - p) // den
            n = (2**168 * w - 47) // 3
            require(
                0 < h < n and follow(h, Q) == follow(3**K * w - 17, P),
                'crossing_checks: 0 < h < n and follow(h, Q) == follow(3 ** K * w - 17, P)',
            )
            require(
                Q[-d:] == P and follow(h, Q[:-d]) == 3**K * w - 17,
                'crossing_checks: Q[-d:] == P and follow(h, Q[:-d]) == 3 ** K * w - 17',
            )
            if s == 7:
                require(
                    n % 1458 == 273 and h == (512 * n - 537) // 729,
                    'crossing_checks: n % 1458 == 273 and h == (512 * n - 537) // 729',
                )
            else:
                M = 2**165 * w
                require(
                    M % 6561 == 1915 and h == (16384 * M - 99073) // 6561,
                    'crossing_checks: M % 6561 == 1915 and h == (16384 * M - 99073) // 6561',
                )
            require(
                47 * pow(2**168, -1, den) % den != w3,
                'crossing_checks: 47 * pow(2 ** 168, -1, den) % den != w3',
            )
    print(
        'both L8236 full original-source substitutions survive as inherited clauses; zero direction excluded'
    )
    for count in [1, 2, 3, 5, 10]:
        P = B * count + 'EOE'
        require(
            not integer_anchor_images(P, [1, 2]),
            'crossing_checks: not integer_anchor_images(P, [1, 2])',
        )
        for band in [0, 1]:
            hs = unit_interval_images(P, band)
            expected = {1: (0, 0), 2: (0, 3), 3: (11, 19), 5: (11, 19), 10: (11, 19)}
            require(len(hs) == expected[count][band], 'declared corridor counts')
            for h in hs:
                require(
                    3 ** (107 + h['j']) > 2 ** (168 + h['b']),
                    "crossing_checks: 3 ** (107 + h['j']) > 2 ** (168 + h['b'])",
                )
                require(
                    0 < Fraction(h['p'], 2 ** h['b']) < 2,
                    "crossing_checks: 0 < Fraction(h['p'], 2 ** h['b']) < 2",
                )
    print(
        'all formal corridor heads have unpaid whole values for every r>=15 and guarded w'
    )
