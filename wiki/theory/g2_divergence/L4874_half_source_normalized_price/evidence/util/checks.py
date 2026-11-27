"""Deterministic source constructors; checks remain active under python -O."""

import heapq
from fractions import Fraction


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(x, mult=3, sign=1):
    return (mult * x + sign) // 2 if x % 2 else x // 2


def pair_step(a, b, e):
    f = (b + e) % 2
    an = a + f - e
    k = f + min(a, 0) - min(an, 0)
    require(k in (0, 1), 'carry exponent')
    numerator = 3**k * b + 3**max(-an, 0) * f - 3**max(an, 0) * e
    require(numerator % 2 == 0, 'carry integrality')
    return an, numerator // 2, f


def v2(z):
    require(z != 0, 'valuation of zero')
    z = abs(z)
    return (z & -z).bit_length() - 1


def complete_pair(n, cap=10000):
    x, y, a = step(n), (n - 1) // 2, 1
    states, seen = [], {}
    for _ in range(cap):
        state = x, y, a
        if state in seen:
            return states, seen[state]
        seen[state] = len(states)
        states.append(state)
        a += x % 2 - y % 2
        x, y = step(x), step(y)
    raise ValueError(f'uncertified complete pair for {n}')


def local_controls():
    count = 0
    for a in range(-8, 9):
        for b in range(-50, 51):
            for e in (0, 1):
                an, bn, _ = pair_step(a, b, e)
                old = Fraction(abs(b), 3**abs(a))
                new = Fraction(abs(bn), 3**abs(an))
                require(new <= (3 * old + 1) / 2, 'normalized local bound')
                count += 1
    require(count == 3434, 'local domain')
    for mult, sign, n, t, expected in (
        (3, -1, 5, 6, (7, 1, 0)),
        (5, 1, 23, 16, (8749, 8958, 0)),
    ):
        x, y, a = step(n, mult, sign), (n - 1) // 2, 1
        for _ in range(t):
            a += x % 2 - y % 2
            x, y = step(x, mult, sign), step(y, mult, sign)
        require((x, y, a) == expected, 'native control endpoints')
        require(abs(x - y) > n, 'native price failure')
    require([step(x, 3, -1) for x in (5, 7, 10)] == [7, 10, 5],
            'signed cycle')
    states, _ = complete_pair(111)
    require(states[22:24] == [(577, 593, 0), (866, 890, 0)],
            'actual nonmonotone common odd step')
    states, _ = complete_pair(167)
    require(states[21] == (577, 593, 0), 'zero-lag valuation control')
    require(min([167] + [x for x, _, _ in states[:22]]) == 167,
            'complete original floor at the counterexample')
    require(v2(-16) > v2(168), 'initial valuation bound fails')
    n = Fraction(491503, 80001)
    h = (n - 1) / 2

    def rational_step(x):
        require(x.denominator % 2 == 1, 'odd rational denominator')
        return (3 * x + 1) / 2 if x.numerator % 2 else x / 2

    x, y, a = rational_step(n), h, 1
    minimum = min(n, x)
    for _ in range(22):
        a += x.numerator % 2 - y.numerator % 2
        x, y = rational_step(x), rational_step(y)
        minimum = min(minimum, x)
    require((x, y, a) == (Fraction(115328, 2963), Fraction(162736, 2963), 0),
            'rational original endpoints')
    require(y - x == 16 > n and minimum >= n, 'rational price and floor')
    return {'local_transitions': count, 'native_and_original_controls': 'exact'}


def feedback(length):
    word = '0011'
    a, b = 1, 2
    for e in map(int, word):
        a, b, _ = pair_step(a, b, e)
    require((a, b) == (1, -2), 'feedback entry')
    while len(word) < length:
        e = 0 if a == 1 and b % 2 else 1
        a, b, _ = pair_step(a, b, e)
        require(1 <= a <= 2 and b < 0, 'feedback strip')
        word += str(e)
    return '11' + word


def original(word):
    carry = weight = 0
    for t, e in enumerate(map(int, word)):
        carry = 3**e * carry + e * 2**t
        weight += e
    modulus = 2**len(word)
    h = -carry * pow(3**weight, -1, modulus) % modulus
    if h == 0:
        h = modulus
    return 2 * h + 1


def guarded_originals():
    rows = []
    expected = [(60, 2, 15, 426, 5), (131, 1, 25, 874, 10),
                (259, 1, 46, 1720, 10), (515, 1, 93, 3596, 10),
                (1023, 2, 202, 7214, 10)]
    for length, wanted in zip((64, 128, 256, 512, 1024), expected):
        word = feedback(length)
        n = original(word)
        x, y, a, b = step(n), (n - 1) // 2, 1, 2
        multiplier = Fraction(3, 2)
        largest_valuation = 0
        for t, e in enumerate(map(int, word)):
            p, q = 3**max(a, 0), 3**max(-a, 0)
            require(y % 2 == e and q * x - p * y == b, 'original provenance')
            c = b + q - p
            an, bn, f = pair_step(a, b, e)
            require(f == x % 2, 'actual input bit')
            pn, qn = 3**max(an, 0), 3**max(-an, 0)
            k = f + min(a, 0) - min(an, 0)
            cn = bn + qn - pn
            require(2 * cn == 3**k * c + qn * (1 - f) - pn * (1 - e),
                    'shifted recurrence')
            if cn:
                largest_valuation = max(largest_valuation, v2(cn))
            x, y, a, b = step(x), step(y), an, bn
            multiplier *= Fraction(3**f, 2)
            require(multiplier >= 1 and x >= n, 'entire displayed input floor')
            if length == 128 and t + 1 == 86:
                require(n == 1782428089548412690567606538185276508327,
                        'retained original')
                require((a, b, cn) == (2, -82936, -82944), 'valuation witness')
                require(v2(cn) > v2(n + 1) + 4, 'initial-plus-lag bound fails')
        states, tail = complete_pair(n)
        for xx, yy, aa in states:
            bb = 3**max(-aa, 0) * xx - 3**max(aa, 0) * yy
            require(abs(bb) < n * 3**abs(aa), 'complete original price test')
        row = n.bit_length(), a, abs(b).bit_length(), len(states), largest_valuation
        require(row == wanted, 'guarded source table')
        require(len(states) - tail == 2, 'certified pair period')
        if length == 64:
            require((n, x, y, a, b) == (
                876609653471561895, 4264413164891475205787,
                473823684987941691551, 2, -18172), 'first guarded endpoints')
        rows.append(row)
    return rows


def binary_lift_beam():
    depth, width = 512, 2048
    powers = [3**k for k in range(depth + 3)]

    def price(row):
        n, x, y, _, _, a = row
        b = powers[max(-a, 0)] * x - powers[max(a, 0)] * y
        return abs(b), powers[abs(a)] * n

    def replay(row, t):
        n, x, y, p, q, a = row
        xx, yy, aa, pp, qq = step(n), (n - 1) // 2, 1, 3, 1
        minimum = min(n, xx)
        for _ in range(t):
            f, e = xx % 2, yy % 2
            aa += f - e
            pp *= 3**f
            qq *= 3**e
            xx, yy = step(xx), step(yy)
            minimum = min(minimum, xx)
        require((xx, yy, aa, pp, qq) == (x, y, a, p, q), 'beam original replay')
        require(minimum >= n, 'beam full floor')

    rows, modulus = [(1, 2, 0, 3, 1, 1)], 2
    best = (0, 1, None, None)
    counts = dict(candidates=0, floor_rejected=0, zero_checked=0,
                  one_checked=0, beam_pruned=0)
    for t in range(depth):
        children = []
        for n, x, y, p, q, a in rows:
            for digit in (0, 1):
                nn, xx, yy = n + digit * modulus, x + digit * p, y + digit * q
                f, e = xx % 2, yy % 2
                pp, qq = p * 3**f, q * 3**e
                counts['candidates'] += 1
                if pp < 2 * modulus:
                    counts['floor_rejected'] += 1
                    continue
                new = nn, step(xx), step(yy), pp, qq, a + f - e
                numerator, denominator = price(new)
                counts['one_checked' if digit else 'zero_checked'] += 1
                require(numerator < denominator, f'beam price failure at {t + 1}: {new}')
                if numerator * best[1] > best[0] * denominator:
                    best = numerator, denominator, new, t + 1
                children.append((numerator / denominator, new))
        chosen = heapq.nlargest(width, children)
        counts['beam_pruned'] += len(children) - len(chosen)
        rows = [row for _, row in chosen]
        modulus *= 2
    require(counts == dict(candidates=2041518, floor_rejected=18146,
                           zero_checked=1011678, one_checked=1011694,
                           beam_pruned=1000566), 'beam finite domain')
    require(best[2] == (3, 8, 2, 9, 3, 1) and best[3] == 1, 'beam maximum original')
    require(Fraction(best[0], best[1]) == Fraction(2, 9), 'beam maximum ratio')
    replay(best[2], best[3])
    for row in rows[:16]:
        replay(row, depth)
    return counts
