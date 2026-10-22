"""Exact finite controls for the dual-height and rounding argument."""
from __future__ import annotations

from fractions import Fraction
from math import factorial, gcd

from tools import Checker


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def original_data(word: list[int]) -> tuple[int, list[int], int]:
    """Independent direct positional sums at every rotation; short words only."""
    d = 2**sum(word) - 3**len(word)
    values = []
    for cut in range(len(word)):
        rotated = word[cut:] + word[:cut]
        prefix = 0
        value = 0
        for i, exponent in enumerate(rotated):
            value += 2**prefix * 3**(len(word) - 1 - i)
            prefix += exponent
        values.append(value)
    return d, values, gcd(d, values[0])


def dual_solution(word: list[int], coefficients: list[int]) -> list[Fraction]:
    """Solve the cyclic transpose recurrence without a floating inverse."""
    size = len(word)
    slope, offset = Fraction(1), Fraction(0)
    for i in range(1, size + 1):
        slope *= Fraction(2 ** word[i - 1], 3)
        offset = (2 ** word[i - 1] * offset - coefficients[i % size]) / 3
    initial = -offset / (slope - 1)
    values = [initial]
    for i in range(1, size):
        values.append((2 ** word[i - 1] * values[-1] - coefficients[i]) / 3)
    require(2 ** word[-1] * values[-1] - 3 * initial == coefficients[0],
            'dual recurrence did not close')
    return values


def run_dual_heights(checker: Checker) -> None:
    word = [1, 1, 1, 3, 1, 3]
    delta, numerators, common = original_data(word)
    collision = [1, 1, -1, 1, -1, -1]
    dual = dual_solution(word, collision)
    floors = [v.numerator // v.denominator for v in dual]
    fractions = [v - b for v, b in zip(dual, floors, strict=True)]
    rounded = [2 ** word[i - 1] * fractions[i - 1] - 3 * fractions[i]
               for i in range(len(word))]
    checker.check('dual carry and positive fractional representative of the retained collision',
                  dual == [Fraction(v, 5) for v in [1, -1, 1, -1, -1, 1]]
                  and sum(dual) == 0
                  and fractions == [Fraction(v, 5) for v in [1, 4, 1, 4, 4, 1]])
    value = sum(c * r for c, r in zip(rounded, numerators, strict=True))
    checker.check('rounding produces the full conductor times height, not the original gcd',
                  rounded == [1, -2, 1, -2, 4, 1] and sum(fractions) == 3
                  and value == 885 == delta * sum(fractions) and common == 5
                  and value / 3 == delta)
    rounding_values = []
    for rounding in ([0] * 6, [1, -2, 3, -4, 5, -6], floors):
        transformed = [collision[i] - 2 ** word[i - 1] * rounding[i - 1]
                       + 3 * rounding[i] for i in range(6)]
        pairing = sum(c * r for c, r in zip(transformed, numerators, strict=True))
        require(pairing == -delta * sum(rounding),
                'arbitrary integer rounding lost conductor factor')
        rounding_values.append(pairing)
    checker.check('arbitrary signed rounding keeps the same exact conductor factor',
                  rounding_values == [0, 885, 885])

    tested_classes = 0
    for test_word in ([1, 1, 1, 3, 1, 3], [1, 3, 1, 2], [2] * 5):
        d, rs, g = original_data(test_word)
        q = d // g
        prefix = 0
        residues = []
        for i, exponent in enumerate(test_word):
            residues.append(pow(2, prefix, d) * pow(pow(3, i, d), -1, d) % d)
            prefix += exponent
        require(residues[0] == 1 and all(gcd(v, d) == 1 for v in residues),
                'dual generator lost a unit coordinate')
        require(all((2 ** test_word[i - 1] * residues[i - 1] - 3 * residues[i]) % d == 0
                    for i in range(len(test_word))), 'dual generator misses transpose lattice')
        require((sum(residues) - pow(pow(3, len(test_word) - 1, d), -1, d) * rs[0]) % d == 0,
                'sum functional differs from original numerator')
        integral = 0
        heights = []
        for t in range(1, d):
            hs = [Fraction(t * v % d, d) for v in residues]
            height = sum(hs)
            require(all(0 < h < 1 for h in hs), 'fractional class has a zero coordinate')
            require((height.denominator == 1) == (t % q == 0),
                    'integer height does not match exact reduced denominator')
            require(height + sum(Fraction((-t * v) % d, d) for v in residues) == len(test_word),
                    'opposite heights do not add to dimension')
            integral += height.denominator == 1
            heights.append((height, t))
            tested_classes += 1
        require(integral == g - 1, 'wrong cardinality of sum-functional kernel')
        if d == 295:
            checker.check('positive simplex can be empty at a nonintegral primitive word',
                          residues == [1, 99, 66, 44, 19, 111]
                          and min(heights) == (Fraction(66, 59), 27)
                          and q == 59 and min(rs) > d and len(set(rs)) == len(rs))
    checker.check('complete dual quotients distinguish q=1, q=47 and q=59',
                  tested_classes == 1120)
    point = dual_solution([2] * 5, [1, 0, 0, 0, 0])
    checker.check('repeated trivial cycle admits positive height one',
                  all(v > 0 for v in point) and sum(point) == 1)
    checker.check('positive-simplex volume threshold is already too small at nine',
                  factorial(9) > 4**9 and Fraction(10, 4) > 1)
