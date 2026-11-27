"""Replay certificates, exact failed variants, finite searches and controls."""

from __future__ import annotations

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from random import Random

from gmpy2 import mpz

from .exact import (
    SMALL_WORDS,
    core_numerator,
    cycle,
    long_word,
    mechanical_word,
    relation,
    require,
    support_coefficients,
    valuation,
    value,
)
from .search import gap, height, points, search


def certificate(word, support, expected, expected_value=None):
    nums, q = cycle(word)
    require(
        min(nums) == nums[0] > q and len(set(nums)) == len(word),
        'primitive above-one certificate source anchored at a minimum',
    )
    cs = support_coefficients(support)
    u, v, s = relation(word, cs)
    x = value(nums, q, cs)
    require((u, v, s) == expected, 'retained affine coefficients')
    require(2**s * x == u * F(nums[0], q) + v, 'literal affine certificate')
    require(u > 0 and v >= 0 and x > 0, 'strict cone')
    require(
        core_numerator(x.numerator) < x.denominator, 'strict arithmetic certificate'
    )
    if expected_value is not None:
        require(x == expected_value, 'retained exact comparison value')
    return x


def certificates():
    cases = [
        (SMALL_WORDS['four47'], {0: 1, 1: -1, 4: 1}, (17, 1, 7), F(9, 47)),
        (
            SMALL_WORDS['ten499'],
            {0: -1, 6: 1, 10: -1, 12: -1, 19: 1},
            (1926107, 36640379, 30),
            F(31, 499),
        ),
        (
            SMALL_WORDS['seventeen5'],
            {0: 1, 1: -1, 18: -1, 21: 1, 30: -1},
            (129392904007, 9234454225671, 46),
            F(1, 5),
        ),
        ([1, 1, 3], {0: 1, 2: -1, 4: 1}, (1, 9, 6), F(1, 5)),
        (
            SMALL_WORDS['four47'],
            {0: -1, 1: -1, 3: 1, 5: -1, 8: 1, 9: 1, 10: -1},
            (1697, 4625, 16),
            F(5, 47),
        ),
    ]
    for word, support, expected, x in cases:
        certificate(word, support, expected, x)
    mechanical = mechanical_word()
    x = certificate(
        mechanical,
        {0: -1, 2: 1, 4: -1, 12: 1, 16: 1, 26: -1},
        (8290327, 1818115187, 41),
    )
    require(0 < x < 1, 'mechanical subunit value')
    x = certificate(
        mechanical, {0: -1, 4: -1, 6: 1, 17: 1, 19: -1}, (108629, 4218666409, 30)
    )
    require(
        (valuation(x.numerator, 2), valuation(x.numerator, 3)) == (0, 5),
        'mechanical smooth-core witness valuations',
    )

    word = long_word()
    nums, q = cycle(word)
    require(
        q.bit_length() == 24712 and min(nums) == nums[0] > q,
        'long source scale and minimum',
    )
    k, e = len(word), sum(word)
    power2, power3 = 2**e, 3**k
    determinant = power2 - power3
    numerator, rem = divmod(determinant * nums[0], q)
    require(rem == 0, 'integral unit full-lap forcing')
    early, late = {2: -1, 4: -1, 5: 1}, {1: -1, 10: 1, 11: 1, 16: 1, 22: -1}
    ce, cl = [[part.get(j, 0) for j in range(23)] for part in (early, late)]
    ue, ve, s = relation(word, ce)
    ul, vl, s1 = relation(word, cl)
    u0, v0 = ue + ul, ve + vl
    require(
        (u0, v0, s, ul, vl, s1) == (2535, -98429609, 27, 132123111, -134081193, 27),
        'folded and delayed long-source coefficients',
    )
    x = value(nums, q, [a + b for a, b in zip(ce, cl)])
    u1, v1 = power2 * u0 - determinant * ul, power2 * v0 + numerator * ul
    require(u1 > 0 and v1 > 0, 'selective full-lap cone repair')
    require(2**s * x == u0 * F(nums[0], q) + v0, 'folded long identity')
    require(2 ** (s + e) * x == u1 * F(nums[0], q) + v1, 'mixed long identity')
    require(
        F(5683427841, 10**10) < x < F(5683427842, 10**10) < 1,
        'strict rational enclosure of long comparison',
    )
    require(
        (u1.bit_length(), v1.bit_length()) == (24735, 24754), 'mixed coefficient sizes'
    )


def placement_obstruction():
    word, cs = SMALL_WORDS['four47'], [0, -1, -1, 1]
    nums, q = cycle(word)
    require((nums, q) == ([65, 121, 205, 331], 47), 'four-state input')
    e, k = sum(word), len(word)
    power2, power3 = 2**e, 3**k
    minima = []
    for start in range(k):
        ww, cc = word[start:] + word[:start], cs[start:] + cs[:start]
        sums = [sum(ww[:j]) for j in range(k)]
        weights = [3**j * 2 ** (e - s) for j, s in enumerate(sums)]
        choices = [[d for d in (-1, 0, 1) if -1 <= c - d <= 1] for c in cc]
        slopes = [
            sum(u * (power2 * d + power3 * (c - d)) for u, c, d in zip(weights, cc, ds))
            for ds in product(*choices)
        ]
        require(len(slopes) == 24, 'complete two-lap placement domain')
        minima.append(min(a for a in slopes if a > 0) * nums[start])
    require(
        minima == [89440, 232320, 166050, 85398], 'all rotated positive-slope minima'
    )
    require(all(v > power2**2 * 5 for v in minima), 'no two-lap cone placement')
    nums, q = cycle([1, 1, 3])
    cs = [1, 1, -1]
    slopes = []
    for start in range(3):
        u, _, s = relation([1, 1, 3], cs[start:] + cs[:start], start)
        slopes.append(u * 2 ** (5 - s))
    require(slopes == [8, 2, -2], 'rotation-only obstruction slopes')
    require(all(not 0 < a * n <= 32 for a, n in zip(slopes, nums)), 'no cone rotation')


def localization():
    expected = [(40, 1), (13, 1), (13, 0), (29522, 151)]
    words = [SMALL_WORDS['four47'], [1, 1, 3], [1, 2, 2], SMALL_WORDS['ten499']]
    for word, counts in zip(words, expected):
        nums, _q = cycle(word)
        k, e = len(word), sum(word)
        determinant = 2**e - 3**k
        weights = [3**j * 2 ** (e - sum(word[:j])) for j in range(k)]
        tested = failed = 0
        for cs in product((-1, 0, 1), repeat=k):
            total = sum(c * n for c, n in zip(cs, nums))
            if total <= 0:
                continue
            tested += 1
            slope = initial = sum(c * u for c, u in zip(cs, weights))
            slopes = []
            for exponent, c in zip(word, cs):
                slopes.append(slope)
                slope, rem = divmod(2**exponent * (slope - determinant * c), 3)
                require(rem == 0, 'cyclic slope recurrence divisibility')
            require(
                slope == initial and all(a != 0 for a in slopes), 'cyclic slope closure'
            )
            require(
                any(a > 0 for a in slopes),
                'positive comparison has positive slope somewhere',
            )
            cone = any(0 < a * n <= 2**e * total for a, n in zip(slopes, nums))
            threshold = 2**e * total >= determinant * max(
                c * n for c, n in zip(cs, nums)
            )
            require(
                not (threshold or all(a > 0 for a in slopes)) or cone,
                'localization threshold',
            )
            failed += not cone
        require((tested, failed) == counts, 'complete ternary localization census')


def canonical(word):
    return word == min(word[j:] + word[:j] for j in range(len(word)))


def primitive(word):
    return all(
        any(word[j] != word[j % p] for j in range(len(word)))
        for p in range(1, len(word))
        if len(word) % p == 0
    )


def small_census():
    tested = eligible = successful = 0
    failures = []
    for k in range(1, 9):
        for word in product(range(1, 5) if k <= 4 else (1, 2), repeat=k):
            if 2 ** sum(word) <= 3**k or not canonical(word) or not primitive(word):
                continue
            nums, q = cycle(word)
            ps, _ = points(word, nums, nums.index(min(nums)), 2 * k)
            candidate = gap(ps)
            require(candidate is not None, 'nonempty positive-gap family')
            tested += 1
            eligible += min(nums) > q
            if candidate[0] < q:
                successful += 1
            else:
                failures.append(word)
    require(
        (tested, eligible, successful) == (105, 28, 104),
        'finite two-lap supplier census',
    )
    require(failures == [(2,)], 'only trivial source fails the finite census')
    for word, h, width, smallest in [
        ([1, 1, 3], 20, F(198, 5), F(1, 5)),
        ([1, 2, 2], 20, F(178, 5), F(1, 5)),
        ([1, 1, 2, 2, 2], 86, F(4466, 13), F(1, 13)),
        ([1, 2, 1, 2, 2], 106, F(4298, 13), F(6, 13)),
    ]:
        nums, q = cycle(word)
        ps, _ = points(word, nums, 0, 2 * len(word))
        require(
            height(ps) == h and F(2 * sum(nums), q) == width,
            'whole-chain surplus failure',
        )
        require(
            F(gap(ps)[0], q) == smallest and h - 1 <= width,
            'direct comparable-pair repair',
        )


def algorithms():
    rng, tested = Random(2481), 0
    while tested < 160:
        word = [rng.randrange(1, 5) for _ in range(rng.randrange(2, 6))]
        multiplier, force = rng.choice([3, 5]), rng.choice([-1, 1, 5, 59])
        nums, q = cycle(word, multiplier, force)
        if min(nums) <= 0 or gcd(q, 6) != 1:
            continue
        ps, _ = points(word, nums, 0, 7, 3, multiplier, force)
        brute = any(
            b[1] >= a[1] and 0 < core_numerator(b[2] - a[2]) < q
            for a, b in combinations(ps, 2)
        )
        require(
            (search(ps, q) is not None) == brute, 'residue trie versus exhaustive pairs'
        )
        for modulus in (1, 8, 9, 12):
            brute_gap = min(
                (
                    b[2] - a[2]
                    for a, b in combinations(ps, 2)
                    if b[1] >= a[1] and (b[2] - a[2]) % modulus == 0
                ),
                default=None,
            )
            found = gap(ps, modulus)
            require(
                (found[0] if found else None) == brute_gap,
                'Fenwick query versus exhaustive pairs',
            )
        if tested < 40:
            lengths = []
            for j, point in enumerate(ps):
                lengths.append(
                    1
                    + max(
                        (lengths[i] for i in range(j) if ps[i][1] <= point[1]),
                        default=0,
                    )
                )
            require(
                height(ps) == max(lengths), 'chain height versus quadratic recurrence'
            )
        tested += 1
    for prime in (2, 3):
        for exponent in (0, 1, 2, 3, 31, 32, 63, 127, 1024, 10000):
            require(
                valuation(prime**exponent * (prime + 1), prime) == exponent,
                'large exact valuations',
            )


def controls():
    cases = [
        (3, -1, [5, 7]),
        (3, -1, [17, 25, 37, 55, 41, 61, 91]),
        (5, 1, [13, 33, 83]),
        (5, 1, [17, 43, 27]),
        (3, 59, [217, 355, 281, 451, 353, 559]),
        (3, 1, [1]),
    ]
    for multiplier, force, nums in cases:
        word = [valuation(multiplier * n + force, 2) for n in nums]
        require(
            all(
                multiplier * n + force == 2**e * nums[(j + 1) % len(nums)]
                for j, (n, e) in enumerate(zip(nums, word))
            ),
            'literal control closure',
        )
        ps, _ = points(word, nums, 0, 16, 3, multiplier, force)
        require(
            search(ps, 1) is None,
            'signed or changed-multiplier integer control survives',
        )
    for word in SMALL_WORDS.values():
        nums, q = cycle(word)
        ps, _ = points(word, nums, 0, 20, 3, force=q)
        require(search(ps, 1) is None, 'integer denominator clearing survives')
    nums, word, current = [], [], 27
    for _ in range(18):
        nums.append(current)
        exponent = valuation(3 * current + 1, 2)
        word.append(exponent)
        current = (3 * current + 1) // 2**exponent
    ps, _ = points(word, nums, 0, 18, 3)
    require(search(ps, 1) is None, 'ordinary positive transient survives')


def sparse_absences():
    word = long_word()
    nums, q = cycle(word)
    nums, q = list(map(mpz, nums)), mpz(q)
    for start, length, count in [(1000, 108, 210043), (9476, 111, 228032)]:
        ps, _ = points(word, nums, start, length, 3)
        require(len(ps) == count, 'full sparse subset domain')
        require(search(ps, q) is None, 'all-valuation sparse cone absence')
        print(
            f'  exact absence: start={start}, length={length}, subsets={count}',
            flush=True,
        )


def transient_lifts():
    word = long_word()
    nums, q = cycle(word)
    anchor, k = 15600, len(word)
    cases = [
        (
            [(5, 15600, 1), (7, 8, 1), (16, 23, -1)],
            (871191085078530189, 151419234519541, 54659137446, 112467361),
        ),
        (
            [(6, 17, 1), (4, 11, -1), (10, 15, -1)],
            (1831290295387114701, 16784894691829, -187668002667096, 14713769),
        ),
    ]
    for pairs, expected in cases:
        end = 0
        for i, j, _ in pairs:
            h = 0
            while word[(i + h) % k] == word[(j + h) % k]:
                h += 1
                require(h < k, 'distinct phase contexts')
            end = max(end, (i - anchor) % k + h + 1, (j - anchor) % k + h + 1)
        offsets = [((i - anchor) % k, (j - anchor) % k, sign) for i, j, sign in pairs]
        cs = [0] * (max(max(i, j) for i, j, _ in offsets) + 1)
        for i, j, sign in offsets:
            cs[i] += sign
            cs[j] -= sign
        u, v, _s = relation(word, cs, anchor)
        x = value(nums, q, cs, anchor)
        require(u * v > 0, 'roots of both retained templates are negative')
        past = valuation(x.numerator, 3) - valuation(u, 3) + 1
        context = [word[(anchor - past + j) % k] for j in range(past + end)]
        b = e = 0
        for exponent in context:
            b, e = 3 * b + 2**e, e + exponent
        modulus = 2 ** (e + 1)
        initial = (2**e - b) * pow(3 ** len(context), -1, modulus) % modulus
        vals = [initial]
        for exponent in context:
            require(
                valuation(3 * vals[-1] + 1, 2) == exponent,
                'exact ordinary transient label',
            )
            vals.append((3 * vals[-1] + 1) // 2**exponent)
        integer_x = sum(
            sign * (vals[past + i] - vals[past + j]) for i, j, sign in offsets
        )
        require(
            (initial, vals[past], integer_x, core_numerator(integer_x)) == expected,
            'ordinary integer lift counterexample',
        )
        require(
            all(valuation(integer_x, p) == valuation(x.numerator, p) for p in (2, 3)),
            'both local valuations persist',
        )
