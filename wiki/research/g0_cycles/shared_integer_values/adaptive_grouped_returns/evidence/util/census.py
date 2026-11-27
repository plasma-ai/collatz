"""Exhaust the necessary hub charts for the stated two-label architecture."""

from fractions import Fraction as Q
from math import comb

from util.arithmetic import core6, decode, source


def numerators(length, total):
    """Enumerate every increasing set of literal partial sums once."""
    powers3 = [3**index for index in range(length)]
    powers2 = [2**index for index in range(total)]

    def visit(index, position, value):
        if index == length:
            yield value
            return
        for cut in range(position, total - (length - 1 - index)):
            yield from visit(index + 1, cut + 1,
                             value + powers3[length - 1 - index] * powers2[cut])

    yield from visit(1, 1, powers3[length - 1])


def check_two_label(require):
    l1, b1, c1 = source([0])
    l2, b2, c2 = source([1, 0, 0])
    d1, d2 = 2**b1 - 3**l1, 2**b2 - 3**l2
    delta = c2 * d1 - c1 * d2
    modulus = core6(delta)
    require(delta != 0 and modulus > 0, 'two-label determinant is nonzero')
    table = {}
    first_count = 0
    for n1 in numerators(l1, b1):
        first_count += 1
        table.setdefault(n1 * d2 % modulus, []).append(n1)
    require(first_count == comb(b1 - 1, l1 - 1) == 35, 'all 35 first-loop words')
    loops = ([2, 0, 0], [5, 0, 0], [1, 1, 0, 0], [1, 2, 0, 0],
             [2, 1, 0, 0], [1, 5, 0, 0])
    maps = [source(pads) for pads in loops]
    counts = [0] * 7
    raw = 0
    for n2 in numerators(l2, b2):
        raw += 1
        for n1 in table.get(n2 * d1 % modulus, []):
            slope = Q(n2 * d1 - n1 * d2, delta)
            offset = Q(n1 * c2 - n2 * c1, delta)
            if (slope <= 0 or core6(slope.denominator) != 1
                    or core6(offset.denominator) != 1 or 5 * slope + offset <= 1):
                continue
            counts[0] += 1
            for index, (length, total, constant) in enumerate(maps):
                target = slope * constant + offset * (2**total - 3**length)
                if target.denominator != 1 or decode(target.numerator, length, total) is None:
                    break
                counts[index + 1] += 1
    require(raw == comb(b2 - 1, l2 - 1) == 2704156, 'all second-loop words')
    require(counts == [1477720, 51081, 1666, 366, 98, 13, 0],
            'necessary two-label hub counts, ending with no chart')
    print('Two-label hub exhaustion:', counts)
