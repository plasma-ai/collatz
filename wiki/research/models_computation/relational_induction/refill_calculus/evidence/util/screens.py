"""Declared finite screens; none is a completeness premise for the conjecture."""

from collections import Counter
from fractions import Fraction
import json
import random

from .common import (
    CYCLE5,
    OUT,
    V,
    affine,
    anchor,
    crt_w,
    follow,
    integer_anchor_images,
    native_residue,
    replay,
    require,
    singular_scan,
    word_from_residue,
)
from .crossing import decode


def run():
    pairs = []
    for s1 in range(1, 20):
        for s2 in range(1, 20):
            P = 'EO' + V * s1 + 'EO' + V * s2
            hits = singular_scan(P)
            expected = s1 == 19 or (s1 == 12 and s2 >= 5)
            require(bool(hits) == expected, 'complete [1,19]^2 singular-clause screen')
            if hits:
                require(
                    [h['j'] for h in hits] == [18, 19, 20, 21],
                    'pair image shifts are exactly 18 through 21',
                )
                replay(P, 15, hits[0])
            pairs.append({'s1': s1, 's2': s2, 'hits': hits})
    require(
        sum(bool(row['hits']) for row in pairs) == 34, 'exactly 34 of 361 pairs close'
    )
    (OUT / 'pairs.json').write_text(json.dumps(pairs, indent=2) + '\n')
    print('complete pair screen: 34 of 361')

    closed = {12, 19}
    for s in [1, 5, 6, 8, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]:
        for count in range(1, 11):
            P = ('EO' + V * s) * count
            hits = integer_anchor_images(P, [1])
            require(
                bool(hits) == (s in closed and count >= 2),
                'constant-chain singular images in the declared finite domain',
            )
            if s not in closed and s != 1 and 2 <= count <= 5:
                require(
                    not integer_anchor_images(P, CYCLE5),
                    'constant-chain five-cycle exclusion in the declared domain',
                )
    print('declared constant-chain image decisions hold')

    rng = random.Random(8237)
    words = set()
    while len(words) < 2048:
        words.add('E' + ''.join(rng.choice('EO') for _ in range(39)))
    counts = Counter()
    r = 80
    for P in sorted(words):
        k = 0
        for length, ch in enumerate(P, 1):
            k += ch == 'O'
            if 9 * 3 ** (7 * r + k) < 2 ** (11 * r + 3 + length):
                break
        else:
            key = 'positive' if anchor(P) > 0 else 'negative'
            counts[key] += 1
            counts[key + '_singular'] += bool(singular_scan(P, r))
    require(
        dict(counts)
        == {
            'positive': 100,
            'positive_singular': 0,
            'negative': 516,
            'negative_singular': 193,
        },
        'specified deterministic length-40 diagnostic',
    )

    B = 'EO' + V * 5
    crossing_rows = []
    work_total = 0
    for count in [1, 2, 5]:
        P = B * count + 'EOE'
        all_heads = []
        for s in range(1, 7):
            hits, work = decode(P, 15, s, 32)
            work_total += work
            all_heads.extend((h['a'], h['p'], h['s']) for h in hits)
            require(
                all(h['reaches_z'] and not h['zero_guard'] for h in hits),
                'bounded crossing clauses are inherited and exclude the zero direction',
            )
            crossing_rows.append({'q': count, 's': s, 'work': work, 'hits': hits})
        require(
            all_heads == [(174, 3107, 5), (175, 6457, 6)],
            'only two heads occur in the complete declared band',
        )
        print('full positive-anchor band screen complete for q =', count, flush=True)
    require(work_total == 1427280, 'full crossing screen candidate domain')
    (OUT / 'crossing_band.json').write_text(json.dumps(crossing_rows, indent=2) + '\n')

    for r in [1, 5, 15]:
        for count in [1, 2, 5]:
            for suffix in ['', 'EOE', 'EE', 'O']:
                W = 'OOE' + V * r + B * count + suffix
                k, c, d = affine(W)
                R = native_residue(W)
                for shift in range(1, 257):
                    Q = word_from_residue((R - shift) % 2**d, d)
                    q, cq, _ = affine(Q)
                    require(
                        q != k or cq - c != 3**k * shift,
                        'declared equal-clock fixed-shift screen has no identity',
                    )
    print('declared fixed-shift screen holds; unequal clocks remain unrestricted')
