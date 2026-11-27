"""Guarded pair mergers and their unbounded refill composition."""

from fractions import Fraction

from .common import (
    A,
    B,
    C,
    D,
    DELTA,
    V,
    affine,
    contains,
    crt,
    follow,
    image,
    native_guard,
    no_descent_at_base,
    refill_affine,
    require,
    source,
    valuation,
)


def run(data):
    require(len(data['first_blocks']) == 7, 'all seven paired phases are present')
    require(len(data['second_blocks']) == 12, 'all twelve companion states are present')
    require(
        len(data['formal_pumps']) == 2
        and {seed['r0'] for seed in data['formal_pumps']} == {22, 29},
        'both declared phase-offset seeds are present exactly once',
    )
    merger = data['pair_merger']
    p, q = merger['P'], merger['Q']
    guard = int(merger['R']), merger['D']
    require(
        (len(p), p.count('O'), len(q), q.count('O')) == (86, 52, 88, 53),
        'pair word sizes',
    )
    require(image(3, -17, p) == image(4, -17, q), 'pair full affine equality')
    require(
        image(3, -17, p)
        == (Fraction(3**53, 2**86), Fraction(88375245652447098084767681, 2**86)),
        'pair common image',
    )
    require(native_guard(3, -17, p) == guard, 'pair source guard')
    require(native_guard(4, -17, q) == guard, 'pair head guard')
    require(p.startswith(B + 'EOE'), 'pair exits after one B at EOE')
    require(valuation(DELTA * (3 * guard[0] - 17) + C, 2) == 59, 'pair exact B defect')

    exponents = (0, 1, 1, 2, 1, 16, 9)
    anchors = (17, 10, 5, 68, 7, 1, 173108)
    words = data['first_blocks']
    base_guard = native_guard(3, -17, B)
    fa, fb = refill_affine(1)
    require(image(3, -17, B) == (3 * fa, 3 * fb - 17), 'refill f identity')
    require(affine(B) == (36, C, 57), 'refill full carry')
    require(
        native_guard(DELTA * 3, C - 17 * DELTA, 'E' * 57) == base_guard,
        'M divisibility is exactly the B guard',
    )
    for i, word in enumerate(words):
        j = (i + 1) % 7
        c1, c2 = 4 * 3 ** exponents[i], 4 * 3 ** exponents[j]
        require(len(word) == 57, 'paired block length')
        require(
            image(c1, -anchors[i], word) == (c2 * fa, c2 * fb - anchors[j]),
            'paired block full affine transition',
        )
        require(
            contains(base_guard, native_guard(c1, -anchors[i], word)),
            'source guard supplies paired block',
        )
    require(sum(w.count('O') for w in words) == 252, 'paired seven-block gain')
    no_descent_at_base(37, p)
    require(Fraction(2**14, 24) > 136, 'initial-shadow uniform anchor margin')
    for r in (37, 76, 77):
        nc, nb = Fraction(2 ** (11 * r + 3), 3), -Fraction(47, 3)
        hc, hb = 8 * nc / 9, (8 * nb + 27) / 9
        require(
            native_guard(nc, nb, 'OOE' + V * r) == (0, 0),
            'source shadow has no extra binary guard',
        )
        require(
            native_guard(hc, hb, 'OOEO' + V * r) == (0, 0),
            'paired original prefix is native',
        )
        require(
            image(hc, hb, 'OOEO' + V * r) == (4 * 3 ** (7 * r), -17),
            'paired original prefix image',
        )
        for t in (0, 1, 2, 7, 15):
            suffix = B * (7 * t) + p
            w, n = source(r, suffix, 3)
            require(n % 9 == 0, 'paired original ternary price guard')
            h = (8 * n + 27) // 9
            require(0 < h < n, 'paired original price')
            x = follow(n, 'OOE' + V * r + suffix)
            y = follow(h, 'OOEO' + V * r + ''.join(words) * t + q)
            require(x == y, 'unbounded-pump literal calibration')
            lower = (
                Fraction(3**54, 2**89)
                * Fraction(2187, 2048) ** r
                * Fraction(A, D) ** (7 * t)
            )
            require(Fraction(x, n) > lower, 'pump altitude lower bound')

    second = (
        (Fraction(16, 27), 17),
        (Fraction(16, 9), 41),
        (Fraction(16, 9), 34),
        (2834352, 1),
        (16, 34),
        (16, 10),
        (76527504, 1),
        (314928, 692432),
        (16, 68),
        (Fraction(16, 3), 5),
        (16, 7),
        (48, 91),
    )
    for i, word in enumerate(data['second_blocks']):
        c, p0 = second[i]
        d, p1 = second[i + 1 if i < 11 else 5]
        require(
            image(c, -p0, word) == (d * fa, d * fb - p1), 'second companion transition'
        )
        require(
            contains(base_guard, native_guard(c, -p0, word)),
            'second companion binary guard',
        )
        require(
            Fraction(c).denominator in (1, 3, 9, 27),
            'second companion ternary integrality budget',
        )

    for seed in data['formal_pumps']:
        r0, c0 = seed['r0'], int(seed['coefficient0'])
        expected = 2**4 * 3**151 if r0 == 22 else 2**5 * 3**199
        require(
            c0 == expected, 'phase-offset original coefficient matches its statement'
        )
        p, q = seed['source_tail'], seed['head_tail']
        guard = int(seed['R']), seed['D']
        require(
            image(3 * 2 ** (11 * r0), -17, p) == image(c0, -17, q),
            'phase-offset full merger',
        )
        require(
            contains(guard, native_guard(3 * 2 ** (11 * r0), -17, p)),
            'phase-offset source guard',
        )
        require(contains(guard, native_guard(c0, -17, q)), 'phase-offset head guard')
        require(
            Fraction(3 * c0, 2 ** (11 * r0 + 3)) < 1, 'phase-offset coefficient price'
        )
        for r in (r0, r0 + 1, 76, 100):
            d = r - r0
            mod = 2 ** guard[1]
            w2 = guard[0] * pow(3 ** (7 * d), -1, mod) % mod
            w3 = 47 * pow(2 ** (11 * r + 3), -1, 9) % 9
            w = crt(w2, mod, w3, 9)
            n = (2 ** (11 * r + 3) * w - 47) // 3
            h = 2 ** (11 * d) * c0 * w - 17
            require(w % 2 and 0 < h < n, 'phase-offset whole price')
            require(
                follow(n, 'OOE' + V * d + p) == follow(h, V * d + q),
                'phase-offset literal calibration',
            )


def early(data):
    seed = data['early_merger']
    p, q = seed['P'], seed['Q']
    hc, hb = Fraction(2**30, 3**19), Fraction(36529461, 3**19)
    guard = seed['n_mod2'], seed['power2']
    require(image(1, 0, p) == image(hc, hb, q), 'early clause full affine equality')
    require(native_guard(1, 0, p) == guard, 'early source binary guard')
    require(native_guard(hc, hb, q) == guard, 'early head binary guard')
    require(
        (2**30 * seed['n_mod3'] + 36529461) % 3**19 == 0, 'early ternary integrality'
    )
    require(0 < 36529461 < 3**19 - 2**30, 'early uniform whole-price inequality')
    require(valuation(seed['n_mod3'], 3) == 7, 'early zero-direction ternary valuation')
    n = crt(guard[0], 2 ** guard[1], seed['n_mod3'], 3**19)
    require(n == 11293482789531, 'early least positive source')
    h = (2**30 * n + 36529461) // 3**19
    require(0 < h < n and follow(n, p) == follow(h, q), 'early literal merger')
