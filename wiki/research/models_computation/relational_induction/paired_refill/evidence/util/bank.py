"""Complete seven-head supply and the exact EOE exit transfer."""

from fractions import Fraction

from .common import (
    B,
    ES,
    PS,
    V,
    bank_supplier,
    contains,
    follow,
    image,
    native_guard,
    refill_affine,
    require,
    source,
)


def run(data):
    rows = data['bank']
    require(
        len(rows) == 7 and len(data['suppliers']) == 7,
        'bank and supplier cardinalities',
    )
    expected_suppliers = (
        ('cycle17', {'a': 7, 'b': 4, 'r0': 1}, 1),
        ('cycle17', {'a': 8, 'b': 5, 'r0': 1}, 4),
        ('cycle17', {'a': 142, 'b': 89, 'r0': 13}, 0),
        ('cycle1or5', {'p': 5, 'e': 1}, 5),
        ('cycle1or5', {'p': 7, 'e': 1}, 2),
        ('cycle1or5', {'p': 10, 'e': 2}, 3),
        ('cycle1or5', {'p': 1, 'e': 17}, 6),
    )
    require(
        tuple((s['kind'], s['candidate'], s['bank_index']) for s in data['suppliers'])
        == expected_suppliers,
        'all original supplier formulas match their stated order and destinations',
    )
    guard = native_guard(3, -17, B)
    fa, fb = refill_affine(1)
    for i, row in enumerate(rows):
        j = (i + 1) % 7
        require(row['i'] == i, 'bank label matches its position')
        require(
            (row['e'], row['p'], row['next']) == (ES[i], PS[i], j), 'bank state indices'
        )
        word = row['block']
        require(len(word) == 57 and word.count('O') == row['odd'], 'bank block size')
        require(
            image(3 ** ES[i], -PS[i], word)
            == (3 ** ES[j] * fa, 3 ** ES[j] * fb - PS[j]),
            'bank affine transition',
        )
        require(
            native_guard(3 ** ES[i], -PS[i], word) == guard,
            'bank full native guard equality',
        )

    f5a, f5b = refill_affine(5)
    source_guard = native_guard(3, -17, B * 5)
    require(
        {s['bank_index'] for s in data['suppliers']} == set(range(7)),
        'all seven destinations supplied',
    )
    for seed in data['suppliers']:
        initial = None
        for r in (13, 14):
            h, prefix = bank_supplier(seed, r, 1)
            c = seed['candidate']
            anchor = 17 if seed['kind'] == 'cycle17' else c['p']
            hc = h + anchor
            nc = Fraction(2 ** (11 * r + 3), 3)
            require(0 < h < nc - Fraction(47, 3) and hc < nc, 'bank full base price')
            require(
                native_guard(hc, -anchor, prefix) == (0, 0),
                'bank original prefix guard',
            )
            cc, bb = image(hc, -anchor, prefix)
            cc /= 3 ** (7 * r)
            if initial is None:
                initial = cc, bb
            require(initial == (cc, bb), 'bank original prefix independent of r parity')
            require(
                Fraction(cc).denominator <= 3**5
                and 3 ** (7 * r) % Fraction(cc).denominator == 0,
                'bank prefix is an integer on original Y',
            )
        i = seed['bank_index']
        require(
            image(*initial, seed['word'])
            == (3 ** ES[i] * f5a, 3 ** ES[i] * f5b - PS[i]),
            'supplier five-block and alignment identity',
        )
        require(
            contains(source_guard, native_guard(*initial, seed['word'])),
            'five source blocks supply entire head word',
        )

    for r in (13, 14, 22, 37):
        for q in (5, 6, 7, 12, 30):
            w, n = source(r, B * q + 'EOE')
            x = follow(n, 'OOE' + V * r + B * q)
            y = (x + 17) // 3
            require(
                y % 8 == 1 and y % 3**34 == 0, 'actual exit binary and ternary guard'
            )
            destinations = set()
            for seed in data['suppliers']:
                h, prefix = bank_supplier(seed, r, w)
                require(0 < h < n, 'literal bank original price')
                word = prefix + seed['word']
                i = seed['bank_index']
                for _ in range(q - 5):
                    word += rows[i]['block']
                    i = (i + 1) % 7
                require(
                    follow(h, word) == 3 ** ES[i] * y - PS[i], 'literal bank arrival'
                )
                destinations.add(i)
            require(destinations == set(range(7)), 'literal complete phase supply')
            t = (y - 1) // 8
            require(follow(x, 'EOE') == 9 * t - 5, 'EOE source transfer to J')
            require(
                follow(9 * y - 37, 'EEO') == 27 * t - 10, 'EEO companion transfer to J'
            )
