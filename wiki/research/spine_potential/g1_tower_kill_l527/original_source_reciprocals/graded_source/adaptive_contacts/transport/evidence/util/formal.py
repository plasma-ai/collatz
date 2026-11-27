"""Exact first tests of formal-source alternatives; no integer H1 realization.

These are controls, not input premises for the original-source price claims.
The infinite square-support argument is mathematical prose, not extrapolation
from this finite replay. Gaussian reduction decides the stated finite rational
height boxes; no assertion about cofinally many boxes follows.
"""

from fractions import Fraction as Q

from flint import fmpz_mat

from .exact import Contact, odd_saturation, powers, require, valuation


def square_support():
    word, stages = [], []
    previous_odd = previous_even = 0
    coefficients = {}
    for stage in range(4, 34):
        odds, evens = stage**2, stage**2 // 4
        depth, reset = odds - previous_odd, evens - previous_even
        coefficient = 2**evens - 2**previous_even
        require(depth > 0 and reset > 0, 'positive literal blocks')
        require(
            coefficient**4 <= 2**odds and coefficient**4 * 2**8 >= 2**odds,
            'normalized spike fourth-power bounds',
        )
        coefficients[odds] = coefficient
        stages.append((len(word), depth, reset, 3 * depth - 2 * len(word)))
        word += [1] * depth + [0] * reset
        previous_odd, previous_even = odds, evens
    depth = [0] * (len(word) + 1)
    for t in range(len(word) - 1, -1, -1):
        depth[t] = depth[t + 1] + 1 if word[t] else 0
    odds = 0
    for t, bit in enumerate(word):
        require(2 ** (t + depth[t]) <= 2**16 * 3**odds, 'all-time real depth bank')
        odds += bit
    for left, right in zip(stages, stages[1:]):
        require(left[3] > right[3], 'strictly decreasing anchor score')
        require(
            right[3] > -2 * (left[0] + left[1]),
            'every intervening shallow time is dominated',
        )
    require(
        sum(Q(c * 2**j, 3**j) for j, c in coefficients.items()) < 5,
        'finite positive real source bound',
    )
    require(len(word) == 1361, 'declared thirty-block finite coverage')


def critical_word(length):
    word, cuts = [], []
    odds = evens = 0
    stage = 20
    while len(word) < length:
        cuts.append(len(word))
        word += [1, 0, 0] * stage
        odds += 4 * stage
        total_even = (3**odds).bit_length() - 1 - odds - 5 * (stage - 19)
        reset = total_even - evens - 2 * stage
        require(reset > 0, 'positive critical H1 reset')
        word += [1] * (3 * stage) + [0] * reset
        evens = total_even
        stage += 1
    return word, cuts


def word_source(word, order):
    coefficients = [0] * order
    odds = evens = 0
    for bit in word:
        if bit:
            odds += 1
        else:
            if odds < order:
                coefficients[odds] += 2**evens
            evens += 1
        if odds >= order:
            break
    require(odds >= order, 'word covers requested source rows')
    return coefficients


def bounded_depth_source(order):
    evens = [0]
    for k in range(1, order + 1):
        raw = (3**k).bit_length() - 1 - k - 4 * ((k + 64).bit_length() - 7)
        evens.append(max(evens[-1], raw))
    require(
        all(evens[k + 1] - evens[k] in (0, 1) for k in range(order)),
        'bounded even increments',
    )
    return [2 ** evens[k + 1] - 2 ** evens[k] for k in range(order)], evens


def finite_geometry():
    word, _ = critical_word(10000)
    h1 = word_source(word, 350)
    bounded, _ = bounded_depth_source(350)
    for coefficients in (h1, bounded):
        require(
            sum(Q(c * 2**j, 3**j) for j, c in enumerate(coefficients)) < 2**89,
            'common finite real-prefix bank',
        )
    expected = {
        (10, True): (32, 4, None),
        (10, False): (28, 5, 23),
        (20, True): (58, 5, 78),
        (20, False): (58, 5, 49),
        (40, True): (118, 5, 158),
        (40, False): (118, 5, 104),
    }
    for low in (10, 20, 40):
        for is_h1, coefficients in ((True, h1), (False, bounded)):
            # A checked basis reduction limits intermediate integer size.
            # It is not a minimum certificate.
            contact = Contact(coefficients, [low - 1] + [low - 2] * 4, 2 * low - 2)
            rank, image_rank, last_exponent = expected[low, is_h1]
            require(
                len(contact.kernel) == rank and len(contact.basis) == image_rank,
                'declared complete finite ranks',
            )
            if last_exponent is not None:
                saturated = odd_saturation(contact.basis)
                smith = fmpz_mat(saturated).snf()
                require(
                    [valuation(smith[i, i]) for i in range(5)]
                    == [0, 0, 0, 0, last_exponent],
                    'complete binary Smith exponents',
                )
    _, evens = bounded_depth_source(2000)
    tail = []
    for k in range(2000):
        tail += [0] * (evens[k + 1] - evens[k]) + [1]
    for order in (20, 40, 80):
        cut = next(t for t in range(1, len(word)) if sum(word[:t]) >= order + 1)
        first = word_source(word[:cut] + word, 2 * order + 2)
        second = word_source(word[:cut] + tail, 2 * order + 2)
        require(first[:order] == second[:order], 'matched literal prefix coefficients')
        require(
            powers(first, order) == powers(second, order), 'all matched contact rows'
        )


def gauss(modulus, residue):
    first, second = [modulus, 0], [residue, 1]

    def dot(left, right):
        return sum(x * y for x, y in zip(left, right))

    for _ in range(10000):
        if dot(first, first) > dot(second, second):
            first, second = second, first
        denominator = dot(first, first)
        numerator = dot(first, second)
        nearest = (2 * numerator + denominator) // (2 * denominator)
        if not nearest:
            break
        second = [y - nearest * x for x, y in zip(first, second)]
    else:
        raise ArithmeticError('Gaussian reduction limit exhausted')
    require(
        abs(first[0] * second[1] - first[1] * second[0]) == modulus,
        'source-lattice determinant',
    )
    require(
        dot(first, first) <= dot(second, second)
        and 2 * abs(dot(first, second)) <= dot(first, first),
        'exact Gauss-reduced basis',
    )
    if first[1] < 0:
        first = [-x for x in first]
    return first


def shadow(word):
    odds = evens = 0
    coefficients = {}
    for bit in word:
        if bit:
            odds += 1
        else:
            coefficients[odds] = coefficients.get(odds, 0) + 2**evens
            evens += 1
    modulus = 2 ** len(word)
    residue = (
        -sum(c * 2**j * pow(3, -j, modulus) for j, c in coefficients.items()) % modulus
    )
    height = 2 ** (29 * odds // 100)
    require(2 * height**2 < modulus, 'determinant excludes two short directions')
    vector = gauss(modulus, residue)
    require(
        (vector[0] - residue * vector[1]) % modulus == 0, 'original source congruence'
    )
    exists = abs(vector[0]) <= height and 0 < vector[1] <= height and vector[1] % 2 == 1
    return odds, height, vector, exists


def rational_shadows():
    word, cuts = critical_word(5000)
    expected = [(121, 80, 23), (249, 164, 47), (384, 252, 73), (525, 344, 99)]
    for cut, (length, expected_odds, bits) in zip(cuts[1:5], expected):
        require(cut == length, 'declared critical prefix length')
        odds, height, _, exists = shadow(word[:cut])
        require(
            odds == expected_odds and height == 2**bits and not exists,
            'no rational source in the complete declared height box',
        )
    for length in (64, 128):
        state, actual = 7, []
        for _ in range(length):
            bit = state % 2
            actual.append(bit)
            state = (3 * state + 1) // 2 if bit else state // 2
        _, _, vector, exists = shadow(actual)
        require(exists and vector == [8, 1], 'one unchanged seed-seven rational source')
