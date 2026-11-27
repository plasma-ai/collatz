"""Fixed-source costs and the first ordinary-integer cylinder separation test."""

from guards import OUTPUT, require
from fractions import Fraction as F
from itertools import product
import json
from math import log2
from bursts import bursts_from_z, core


def data(word):
    ee = ll = nn = 0
    for k in word:
        ee = 3**k * ee + (1 if k == 2 else -1) * (1 << ll)
        ll += k + 1
        nn += k
    return (ee, ll, nn)


def seed(word):
    ee, ll, nn = data(word)
    modulus = 1 << ll + 1
    u0 = ((1 << ll) - ee) * pow(3**nn, -1, modulus) % modulus
    require(u0 > 0 and u0 % 2, 'source_windows: u0 > 0 and u0 % 2')
    bb = bursts_from_z(3 * u0 - 1, 3, 1, len(word))
    require(
        [(b[1], b[3]) for b in bb[:-1]] == [(k, 1) for k in word],
        'source_windows: [(b[1], b[3]) for b in bb[:-1]] == [(k, 1) for k in word]',
    )
    uu = [(b[0] + 1) // 3 for b in bb]
    require(
        all(((b[0] + 1) % 3 == 0 for b in bb)),
        'source_windows: all(((b[0] + 1) % 3 == 0 for b in bb))',
    )
    require(
        all((u % 2 == 1 and u % 3 == 2 and (core(u, 3) == u) for u in uu[1:])),
        'source_windows: all((u % 2 == 1 and u % 3 == 2 and (core(u, 3) == u) for u in uu[1:]))',
    )
    return (u0, uu)


def moving_deletion():
    rows = []
    for length in (16, 32, 64, 128):
        ee = ll = nn = 0
        word = []
        for _ in range(length):
            k = 2 if 3 * ee <= -(1 << ll) else 3
            ee = 3**k * ee + (1 if k == 2 else -1) * (1 << ll)
            ll += k + 1
            nn += k
            word.append(k)
            require(
                -(1 << ll) <= ee and 11 * ee <= 1 << ll,
                'source_windows: -(1 << ll) <= ee and 11 * ee <= 1 << ll',
            )
        whole = (*word, 2)
        u0, uu = seed(whole)
        ratio = F((1 << ll) * core(uu[-2], 3), core(u0, 3) * abs(ee))
        old = F(core(u0, 3) * abs(ee), 1 << ll + 3)
        tail = F(core(uu[-2], 3), 8)
        require(ratio == tail / old, 'source_windows: ratio == tail / old')
        require(
            ratio >= F(9, 8) ** length - 1,
            'source_windows: ratio >= F(9, 8) ** length - 1',
        )
        row = {
            'deleted_bursts': length,
            'source_u': str(u0),
            'word': whole,
            'ratio': str(ratio),
            'log2_ratio': log2(ratio.numerator) - log2(ratio.denominator),
            'new_source_equals_primitive_core': True,
        }
        rows.append(row)
        print(
            'moving prefix deletion',
            length,
            'log2 cost',
            round(row['log2_ratio'], 3),
            flush=True,
        )
    return rows


def periodic_test(max_length=12):
    counts = {'words': 0, 'cyclic_no33': 0, 'mirror_positive_unit_examples': 0}
    minimum = maximum = None
    for r in range(1, max_length + 1):
        for word in product((2, 3), repeat=r):
            ee, ll, nn = data(word)
            fixed = F(-ee, 3**nn - (1 << ll))
            require(
                F(-1) <= fixed <= F(1, 11), 'source_windows: F(-1) <= fixed <= F(1, 11)'
            )
            require(
                not (fixed.denominator == 1 and fixed > 0),
                'source_windows: not (fixed.denominator == 1 and fixed > 0)',
            )
            minimum = fixed if minimum is None else min(minimum, fixed)
            maximum = fixed if maximum is None else max(maximum, fixed)
            if all((not word[i] == word[(i + 1) % r] == 3 for i in range(r))):
                require(fixed < 0, 'source_windows: fixed < 0')
                counts['cyclic_no33'] += 1
            if all((k == 2 for k in word)):
                require(-fixed == 1, 'source_windows: -fixed == 1')
                counts['mirror_positive_unit_examples'] += 1
            counts['words'] += 1
    counts['range'] = [str(minimum), str(maximum)]
    print(
        'periodic rational-address controls',
        counts['words'],
        'range',
        counts['range'],
        flush=True,
    )
    return counts


def no33_cylinders(max_length=24):
    best = {}
    counts = {}

    def walk(ee, ll, nn, word):
        r = len(word)
        if r:
            modulus = 1 << ll + 1
            u0 = ((1 << ll) - ee) * pow(3**nn, -1, modulus) % modulus
            require(u0 > 0 and u0 % 2, 'source_windows: u0 > 0 and u0 % 2')
            counts[r] = counts.get(r, 0) + 1
            if r not in best or u0 < best[r][0]:
                best[r] = (u0, word, ee, ll, nn)
        if r == max_length:
            return
        walk(9 * ee + (1 << ll), ll + 3, nn + 2, word + (2,))
        if not word or word[-1] != 3:
            walk(27 * ee - (1 << ll), ll + 4, nn + 3, word + (3,))

    walk(0, 0, 0, ())
    rows = []
    previous = 0
    for r in range(1, max_length + 1):
        u0, word, ee, ll, nn = best[r]
        require(u0 >= previous, 'source_windows: u0 >= previous')
        previous = u0
        certified, uu = seed(word)
        require(certified == u0, 'source_windows: certified == u0')
        rows.append(
            {
                'length': r,
                'words_checked': counts[r],
                'minimum_positive_u': str(u0),
                'minimum_original_n': str(3 * u0 - 2),
                'witness_word': word,
                'E': str(ee),
                'L': ll,
                'N': nn,
                'unpaid_rho': str(F(abs(ee), 1 << ll)),
                'paid_one_group_product': str(F(core(u0, 3) * abs(ee), 1 << ll)),
                'endpoint_u': str(uu[-1]),
            }
        )
        print('no-33 minimum source', r, 'words', counts[r], 'u', u0, flush=True)
    return {
        'total_words': sum(counts.values()),
        'rows': rows,
        'scope': 'finite exact minima; unboundedness of these minima is not proved',
    }


def main():
    result = {
        'moving_deletion': moving_deletion(),
        'periodic': periodic_test(),
        'no33_cylinders': no33_cylinders(),
    }
    path = OUTPUT / 'source_windows.json'
    path.write_text(json.dumps(result, indent=2) + '\n')
    print('saved', path.name, flush=True)


if __name__ == '__main__':
    main()
