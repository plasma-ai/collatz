"""Prefix identities, failed schedules, finite block controls and word macros."""

from fractions import Fraction

from .common import (
    affine, conditioned_displacement, follow, head_orbit, native,
    paid_prefix, repeat, require, source, step, stopping, v2,
)


def prefix_checks():
    for n in range(3, 1 << 14, 2):
        b = n.bit_length() - 1
        h = n - (1 << b)
        negative, y, x = h - (1 << b), h, n
        k, source_hard, head_descended = 0, True, False
        for i in range(b):
            require((negative & 1) == (y & 1) == (x & 1), 'three actual guards')
            k += x & 1
            negative, y, x = step(negative), step(y), step(x)
            require(x - y == y - negative == 3**k * (1 << (b - i - 1)),
                    'shared-prefix arithmetic progression')
            require(negative < 0 < y, 'sign of the two auxiliary paths')
            source_hard &= x >= n
            head_descended |= y < h
        require(0 < y < 3**k and (x - y) & 1, 'split boundary')
        require(not (source_hard and h > 1 and head_descended), 'head descent transfer')
        # Independent literal comparison of the accelerated stopping calculation.
        x, clock, runs, last = n, 0, 0, 0
        while x >= n and clock < 2_000_000:
            bit = x & 1
            runs += bool(bit and not last)
            last, x, clock = bit, step(x), clock + 1
        require(x < n, 'finite literal calibration')
        require(stopping(n) == (clock, x, runs), 'literal versus accelerated descent')
    require(native(3, 'OOEE') == 2, 'n=3 base clause')
    for b in range(2, 257):
        n = (1 << b) + 1
        require(native(n, 'OE') < n, 'head-one base clause')
    for j in range(1, 9):
        length = 2 * 3**(j - 1)
        n, h = (1 << length) - 1, (1 << (length - 1)) - 1
        x = native(n, 'O' * length + 'EE')
        y = native(h, 'O' * (length - 1) + 'EO')
        require(x == y == (3**length - 1) // 4, 'Mersenne original-head merger')
        require(n % 3**j == 0 and n % 3**(j + 1) != 0, 'Mersenne ternary valuation')
    require(stopping(135)[0] == 7, 'least CRT representative can leave H')
    x = 1043199
    for _ in range(19):
        x = step(x)
    require(x == 1057433 == step(704955) and 704955 < 1043199,
            'later merger has a one-odd-letter smaller ancestor')


def failure_checks():
    ys = head_orbit(11)
    require(ys == [11, 17, 26, 13, 20, 10, 5, 8, 4, 2], 'original head clock nine')
    require(stopping(27) == (59, 23, 15), 'fifteen runs first pay n=27')
    for budget, expected in ((6, (23, 445)), (9, (33, 319)), (10, (41, 911))):
        paid, clock, x = paid_prefix(27, 11, budget)
        require(paid is None and (clock, x) == expected, 'unpaid shortened head budget')
    require(paid_prefix(27, 5, 6) == (None, 23, 445), 'arbitrary smaller head fails')
    require(stopping(11)[0] == 5, 'head first-descent clock is five')
    require(sum(bool(y & 1) and (i == 0 or not ys[i - 1] & 1)
                for i, y in enumerate(ys[:-1])) == 3, 'head has three complete runs')
    require(len(head_orbit(57)) - 1 == 21 and 57 > 27, 'retaken head violates original price')
    require(native(27, 'OOEO') == 47 and 47 % 32 == 15,
            'best smaller remainder changes from eleven to fifteen')
    require(stopping(11)[0] - 4 == 1 and stopping(15)[0] - 5 == 2,
            're-pairing stopping margins increase')
    require(paid_prefix(27, 11, 18)[0] == 15, 'full B2 calibration succeeds')
    # Every intervening source point remains unpaid in these target-rank tests.
    expected = [(27, 4, 7), (121, 3, 7), (103, 1, 2), (445, 4, 7)]
    x = 27
    for j, row in enumerate(expected):
        vals = [v2(abs(x - y)) for y in ys[j:]]
        require((x, max(vals), sum(vals)) == row, 'remaining-head scalar rank')
        if j < 3:
            for _ in range(2):
                a = v2(x + 1)
                for _ in range(a):
                    x = step(x)
                    require(x >= 27 and x not in ys, 'unpaid source O in target-rank test')
                e = v2(x)
                for _ in range(e):
                    x = step(x)
                    require(x >= 27 and x not in ys, 'unpaid source E in target-rank test')
    roots = [-7 + 2 * Fraction(8, 9)**j for j in range(9)]
    require(len(set(roots)) == 9, 'distinct fixed-center pullbacks')
    for j in range(1, 9):
        require((9 * roots[j] + 7) / 8 == roots[j - 1], 'fixed-center pullback identity')
    # Match source parity to the current head, then step both once.
    x, y, clock = 7, 3, 0
    targets = set(head_orbit(3)) | {1, 2}
    endpoints = []
    while y not in (1, 2):
        if (x & 1) != (y & 1):
            bit = x & 1
            while (x & 1) == bit:
                x, clock = step(x), clock + 1
                require(x >= 7 and x not in targets, 'unpaid parity-matching source run')
        x, y, clock = step(x), step(y), clock + 1
        endpoints.append(x)
        require(x >= 7 and x not in targets, 'unpaid parity-matching joint step')
    require(endpoints == [11, 17, 13, 10] and clock == 6, 'parity schedule terminal failure')


def word_checks():
    for length in range(1, 8):
        for mask in range(1 << length):
            word = ''.join('O' if mask >> j & 1 else 'E' for j in range(length))
            for x in range(1, 257):
                repeat(x, word)
    V, P = 'OOOOEOOOEEE', 'OOEOOEEEOOEOEEEO'
    B = 'EO' + V * 5
    for r, s, next_s, bits, tau, sigma, runs in (
        (37, 10, 100, 943, 5307, 1376, 264),
        (80, 20, 200, 1527, 9963, 2078, 386),
        (150, 100, 500, 2676, 17189, 4419, 824),
    ):
        word = 'OOE' + V * r + B * 7 + P + 'O' * s + 'EOEEEE' + 'O' * (next_s - 2) + 'E'
        n = source(word)
        native(n, word)
        require(n.bit_length() == bits, 'full native source size')
        require(repeat(native(n, 'OOE'), V)[0] == r, 'full native V repetition')
        require(repeat(native(n, 'OOE' + V * r), B)[0] == 7, 'full native B repetition')
        require(conditioned_displacement(n, 'OOE', V) == (tau, 11 * r),
                'full original head for the V guard')
        require(conditioned_displacement(n, 'OOE' + V * r, B) == (tau, 399),
                'full original head for the B guard')
        clock, x, count = stopping(n, 2 * tau)
        require(x < n and (clock, count) == (sigma, runs), 'full native recharge B2 calibration')


def block_checks():
    families = [
        ('E3', ('OOE', 'OEO'), (9, (5, 7), 8), 96),
        ('E11', ('OOOOEOOOEEE', 'OOOOEOOEOEE'), (2187, (2363, 2491), 2048), 352),
        ('GE_bin', ('OOEOOOE', 'OOOEOOE'), (243, (287, 251), 128), 224),
    ]
    for name, blocks, data, max_bits in families:
        A, carries, D = data
        require([affine(w) for w in blocks] == [(A, c, D) for c in carries],
                (name, 'block affine data'))
        count, biggest = 0, 0
        for length in (1, 2, 4, 8, 16, 32):
            choices = {'0' * length, '1' * length,
                       ''.join(str(i % 2) for i in range(length)),
                       ''.join(str(1 - i % 2) for i in range(length))}
            for choice in sorted(choices):
                word = ''.join(blocks[int(bit)] for bit in choice)
                A, C, D = affine(word)
                n = -C * pow(A, -1, D) % D
                if n <= 1:
                    n += D
                require(native(n, word) == (A * n + C) // D, (name, 'finite native input'))
                b = n.bit_length() - 1
                h = n - (1 << b)
                sigma, x, _ = stopping(n)
                require(x < n, (name, 'finite physical descent'))
                if sigma > b and n != 3:
                    tau = len(head_orbit(h)) - 1
                    require(tau > 0 and paid_prefix(n, h, 2 * tau)[0] is not None,
                            (name, 'finite B2 sample'))
                count += 1
                biggest = max(biggest, n.bit_length())
        require((count, biggest) == (22, max_bits), (name, 'declared finite domain'))


def control_checks():
    def cycle(x, a, c):
        path = []
        while x not in path and len(path) < 10000:
            path.append(x)
            x = step(x, a, c)
        require(x in path, 'finite control cycle')
        return set(path[path.index(x):])

    for a, c, n in ((3, -1, 5), (3, -1, 17), (5, 1, 5), (5, 1, 13), (5, 1, 17)):
        h = n - (1 << (n.bit_length() - 1))
        cc, hc, base = cycle(n, a, c), cycle(h, a, c), cycle(1, a, c)
        require(cc.isdisjoint(base), 'control source does not reach its base cycle')
        require(cc == hc if (a, c, n) == (5, 1, 13) else cc.isdisjoint(hc),
                'actual control head standing')
    for a, c, n, word, data in (
        (3, 1, 1, 'OE', (3, 1, 4)),
        (3, -1, 5, 'OOE', (9, -5, 8)),
        (5, 1, 13, 'OOOEEEE', (125, 39, 128)),
    ):
        A, C, D = affine(word, a, c)
        require((A, C, D) == data and follow(n, word, a, c) == n,
                'native zero-displacement control word')
        require((A - D) * n + C == 0, 'cycle is not granted a finite nonzero-displacement macro')
    for a, c in ((3, -1), (5, 1)):
        require(follow(5, 'OE', a, c) is None, 'head-one base guard fails for the control')
