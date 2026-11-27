"""Full binary-profile counterexample and replay of signed-height witnesses."""

from __future__ import annotations

import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

from .closed_arithmetic import T_word, primitive, rho
from .extension_support import require

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def replay(word, heights, target):
    """Check the full numerator identity, native cycle and primitive rank."""
    k, a = len(word), sum(word)
    delta = 2**a - 3**k
    require(delta > 0 and a < 2 * k, 'positive nontrivial paired count domain')
    require(primitive(word) == word, 'original source word is primitive')
    expected = [word[i] + heights[(i + 1) % k] - heights[i] for i in range(k)]
    require(target == expected and min(target) >= 1, 'literal cyclic height rows')
    require(sum(target) == a, 'height rows preserve both counts')
    weight = 3 ** (k - 1)
    charge = 0
    for e, h in zip(word, heights):
        charge += weight * (2**h - 2 ** heights[0])
        weight = weight * 2**e // 3
    require(
        2 ** heights[0] * (rho(target) - rho(word)) == charge,
        'whole signed charge identity',
    )
    g = gcd(delta, rho(word))
    require(charge % g == 0, 'full conductor admission with every prime power')
    x, y = F(rho(word), delta), F(rho(target), delta)
    xx, xe = T_word(x, k)
    yy, ye = T_word(y, k)
    require(xx == x and xe == word, 'complete native source cycle')
    require(yy == y and ye == target, 'complete native target cycle')
    require(
        x.denominator % y.denominator == 0, 'single source denominator contains target'
    )
    p = primitive(target)
    rank = [sum(p) - len(p), sum(e > 1 for e in p)]
    return g, rank, y


def run():
    """Exhaust all binary profiles and replay the complete retained repairs."""
    labels = [0, 1, 1, 2, 1, 1]
    word = [e for s in labels for e in [1] * s + [2, 2]]
    k, a = len(word), sum(word)
    delta = 2**a - 3**k
    g = gcd(delta, rho(word))
    require(
        (k, a, delta, g) == (18, 30, 686321335, 91595),
        'counterfixture complete source data',
    )
    weights = []
    b = 0
    for i, e in enumerate(word):
        weights.append(3 ** (k - 1 - i) * 2**b)
        b += e
    admitted = []
    legal = 0
    for bits in range(1 << k):
        h = [(bits >> i) & 1 for i in range(k)]
        target = [word[i] + h[(i + 1) % k] - h[i] for i in range(k)]
        if min(target) < 1:
            continue
        legal += 1
        if sum(w * v for w, v in zip(weights, h)) % g:
            continue
        admitted.append(''.join(map(str, h)))
        actual_g, rank, _ = replay(word, h, target)
        require(
            actual_g == g and rank == [12, 12],
            'every admitted binary profile has equal primitive rank',
        )
    require(legal == 41472, 'complete legal binary-profile count')
    require(
        admitted
        == [
            '000000000000000000',
            '000100100110010010',
            '110110110011011011',
            '111111111111111111',
        ],
        'complete admitted binary profiles, including both constants',
    )

    repair = json.loads((ASSETS / 'three_height_word.json').read_text())
    require(
        repair['source'] == word, 'three-height repair uses the exact counterfixture'
    )
    require(
        repair['profile'] == [0, 1, 1, 2, 1, 1, 2, 2, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1],
        'specified three-height witness',
    )
    gg, rank, y = replay(word, repair['profile'], repair['target'])
    require(
        (gg, rank, y) == (91595, [12, 9], F(91297, 7493)), 'three-height strict repair'
    )

    witnesses = json.loads((ASSETS / 'signed_profile_words.json').read_text())
    require(len(witnesses) == 16, 'complete positive signed-profile fixture set')
    for name, record in witnesses.items():
        gg, rank, y = replay(record['source'], record['profile'], record['target'])
        require(
            gg == record['full_g']
            and rank == record['target_rank']
            and str(y) == record['target_start'],
            f'exact signed-profile witness {name}',
        )
        source_rank = [
            sum(record['source']) - len(record['source']),
            sum(e > 1 for e in record['source']),
        ]
        require(rank < source_rank, f'strict primitive rank {name}')
        if record.get('negative_required'):
            require(
                y
                < F(
                    rho(record['source']),
                    2 ** sum(record['source']) - 3 ** len(record['source']),
                ),
                f'optional negative signed charge {name}',
            )
