"""Exact three-centre and two-run cancellation checks."""

from fractions import Fraction
from math import gcd
from random import Random

from .core import affine

CENTRES = (Fraction(0), Fraction(1, 5), Fraction(-5, 17))
P_EXP = (4, 5, 6)
Q_EXP = (2, 3, 4)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def centre_checks():
    rng = Random(7)
    checked = 0
    for _ in range(20000):
        length = rng.randrange(2, 60)
        word = [rng.randrange(3) for _ in range(length)]
        if len(set(word)) == 1:
            continue
        cut = next(i for i in range(length) if word[i - 1] != word[i])
        word = word[cut:] + word[:cut]
        k, mass, tau = affine(word)
        difference = 2**mass - 3**k
        require(difference != 0, 'unequal powers')
        runs = []
        i = 0
        while i < length:
            j = i + 1
            while j < length and word[j] == word[i]:
                j += 1
            runs.append((word[i], j - i))
            i = j
        rhs = Fraction(0)
        prefix_mass = prefix_rows = 0
        for j, (label, count) in enumerate(runs):
            prefix_mass += P_EXP[label] * count
            prefix_rows += Q_EXP[label] * count
            following = runs[(j + 1) % len(runs)][0]
            rhs += ((CENTRES[label] - CENTRES[following])
                    * 2**prefix_mass * 3**(k - prefix_rows))
        first = CENTRES[word[0]]
        require(rhs == tau - first * difference, 'centre-jump identity')
        cleared = 85 * rhs
        require(cleared.denominator == 1, 'cleared integer sum')
        denominator = abs(difference) // gcd(tau, difference)
        require((int(cleared) % difference == 0) == (85 % denominator == 0),
                'weak divisibility detects denominator dividing 85')
        require((int(cleared + 85 * first * difference) % (85 * difference) == 0)
                == (tau % difference == 0), 'full ordinary criterion')
        checked += 1
    require(85 * (Fraction(1, 5) - CENTRES[1]) * 5 == 0,
            'label-one false positive for the weakened criterion')
    return {'mixed_words': checked, 'false_positive':
            {'word': '1', 'D': 5, 'tau': 1, 'T': 0, 'denominator': 5}}


def two_run_checks():
    counts = [0, 0]
    for label, pp, qq, factor in ((0, 16, 9, 5), (1, 32, 27, 7)):
        for s in range(1, 121):
            x, y = 81**s, 64**s
            for t in range(1, 241):
                u, v = pp**t, qq**t
                difference = y * u - x * v
                if difference <= 0:
                    continue
                numerator = (5 * v * (x - y) // 17 if label == 0 else
                             (25 * v * (x - y) + 17 * y * (u - v)) // 85)
                if label == 0:
                    require(17 * numerator == 5 * v * (x - y), 'zero-tail numerator')
                else:
                    require(85 * numerator == 17 * difference + 42 * v * (x - y),
                            'one-tail first elimination')
                    require(85 * numerator == 42 * y * (u - v) - 25 * difference,
                            'one-tail second elimination')
                common = gcd(numerator, difference)
                require((factor * gcd(x - y, u - v)) % common == 0,
                        'tight two-run cancellation divisor')
                counts[label] += 1
    return {'positive_cells': counts, 'constants': [5, 7]}


def run_calculus_checks():
    return {'centres': centre_checks(), 'two_runs': two_run_checks()}
