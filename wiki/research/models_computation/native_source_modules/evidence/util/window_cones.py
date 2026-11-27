"""Exact finite tests of matched-word and ordered native window transport.

The supplied rational separators and heads are witnesses, not cached results.
No optimizer, private scratch file or asymptotic assumption is used in replay.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path

from util.checks import require
from util.exact_offset import native_data
from util.first_odd import first_odd
from util.wide_contact import integer_bill


def dot(a: list[F], b: list[F]) -> F:
    """Compute one exact scalar product."""
    return sum(x * y for x, y in zip(a, b))


def windows(n: int, m: int, degree: int) -> tuple:
    """Rebuild the complete literal source and all high window columns."""
    data = native_data(n, 3, 1, m)
    g = [2**i * f for i, f in enumerate(data['f'])]
    cols = [[g[k - j] for k in range(degree + 1, m)] for j in range(degree + 1)]
    weights = [sum(c) for c in cols]
    require('every complete window has an actual odd input', min(weights) > 0)
    directions = [[x / w for x in c] for c, w in zip(cols, weights)]
    words = [tuple(data['e'][degree + 1 - j:m - j]) for j in range(degree + 1)]
    require('entire ordinary prefix is nonrepeating', len(set(data['x'])) == len(data['x']))
    require('word classes and positive ray classes agree',
            len(set(words)) == len(set(map(tuple, directions))))
    by_word = {}
    for word, direction in zip(words, directions):
        require('the complete literal word fixes its positive direction',
                word not in by_word or direction == by_word[word])
        by_word[word] = direction
    b = m - degree - 1
    state_guard = max(data['x'][1:degree + 2]) < 2**b
    if state_guard:
        require('state-size guard gives distinct words and rays', len(by_word) == degree + 1)
    return data, g, cols, weights, directions, state_guard


def run() -> dict:
    """Check every separating cut and four fully paid cross-word contacts."""
    path = Path(__file__).resolve().parents[1] / 'assets/window_cones.json'
    records = json.loads(path.read_text())
    separated_domain = [(27, 64, 36), (871, 96, 52), (63728127, 96, 52),
                        (63728127, 198, 107)]
    contact_domain = [(27, 64, 50), (63728127, 198, 150),
                      (63728127, 198, 170), (63728127, 198, 186)]
    display_bounds = [
        (F(117, 100), F(118, 100), F(116, 100), F(117, 100), 54, 22),
        (F(44), F(45), F(44), F(45), 176, 196),
        (F(187, 100), F(188, 100), F(187, 100), F(188, 100), 139, 125),
        (F(1009, 1000), F(101, 100), F(1009, 1000), F(101, 100), 100, 42),
    ]
    require('four complete separator systems retained',
            [(r['source'], r['m'], r['degree']) for r in records['separated']] == separated_domain)
    require('four wide ordered contacts retained',
            [(r['source'], r['m'], r['degree']) for r in records['contacts']] == contact_domain)
    count = 0
    for rec in records['separated']:
        n, m, degree = rec['source'], rec['m'], rec['degree']
        _, _, _, _, directions, guard = windows(n, m, degree)
        require('all separated systems meet the exact state-size guard', guard)
        require('every nontrivial early-late partition is covered exactly once',
                [row['cut'] for row in rec['separators']] == list(range(degree)))
        for row in rec['separators']:
            y = list(map(F, row['row']))
            require('separator retains every high row', len(y) == m - degree - 1)
            vals = [dot(y, c) for c in directions]
            h = row['cut']
            require('strict signs separate the two entire positive column cones',
                    min(vals[:h + 1]) > 0 and max(vals[h + 1:]) < 0)
            count += 1
    require('247 exact separating cuts', count == 247)

    contacts = []
    for rec, bounds in zip(records['contacts'], display_bounds):
        n, m, degree, cut = rec['source'], rec['m'], rec['degree'], rec['cut']
        require('ordered cut is an actual nontrivial column partition', 0 <= cut < degree)
        data, g, cols, _, _, state_guard = windows(n, m, degree)
        head = list(map(F, rec['head']))
        require('complete head at the stated degree', len(head) == degree + 1)
        require('positive normalized source image', sum(head) == 1)
        require('ordered signs keep both sides nonempty',
                all(a >= 0 for a in head[:cut + 1])
                and all(a <= 0 for a in head[cut + 1:])
                and any(a > 0 for a in head[:cut + 1])
                and any(a < 0 for a in head[cut + 1:]))
        require('every unscaled high convolution vanishes',
                all(sum(a * c[k] for a, c in zip(head, cols)) == 0 for k in range(m - degree - 1)))
        A = [a / 2**j for j, a in enumerate(head)]
        low = [sum(head[j] * g[i - j] for j in range(i + 1)) for i in range(degree + 1)]
        P = [p / 2**i for i, p in enumerate(low)]
        q = sum(abs(a) for a in head)
        Z = n + sum(low)
        W = n * q + sum(abs(p) for p in low)
        require('positive complete original value', Z > 0)
        paid = integer_bill(n, A, P)
        require('complete clearing and affine content reproduce the real bill',
                F(paid['paid_to_value']) == W / Z)
        require('every primitive odd endpoint remains charged',
                F(paid['paid_to_divisor']) == abs(int(paid['value_odd'])) * W / Z)
        fo = first_odd(data, degree)
        require('actual windows, rather than a guessed degree ceiling, supply the guard', fo is not None)
        t = [2**i * y for i, y in enumerate(data['y'])]
        require('head and whole contact obey native first-odd separation',
                q - 1 >= 2 * fo['alpha'] / (t[m] - n)
                and 2 * n * fo['alpha'] / (t[m] * (t[m] - n)) <= W / Z - 1)
        require('no tested primitive row pays a strict contradiction', F(paid['paid_to_divisor']) > 1)
        qlo, qhi, wlo, whi, conductor, odd_bits = bounds
        require('all displayed price intervals and primitive endpoint sizes are exact',
                qlo < q < qhi and wlo < W / Z < whi and paid['K'] == conductor
                and abs(int(paid['value_odd'])).bit_length() == odd_bits)
        contacts.append({'source': n, 'm': m, 'degree': degree, 'cut': cut,
                         'head_norm': str(q), 'full_value_price': str(W / Z),
                         'odd_part_height': fo['height'], 'state_size_guard': state_guard,
                         'primitive': paid})
    require('the first two wide contacts also retain distinct state-size-guarded words',
            [r['state_size_guard'] for r in contacts] == [True, True, False, False])
    print('247 exact ordered-cone separators and four fully paid wide contacts pass.', flush=True)
    return {'separating_cuts': count, 'contacts': contacts}
