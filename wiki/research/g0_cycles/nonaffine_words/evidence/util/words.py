"""Exact odd-word arithmetic and source-only finite constructions."""

from fractions import Fraction as Q


def carry(word, multiplier=3):
    result, prefix = 0, 0
    for exponent in word:
        result = multiplier * result + 2**prefix
        prefix += exponent
    return result


def conductor(word, multiplier=3):
    return 2 ** sum(word) - multiplier ** len(word)


def valuation(value):
    value = abs(value)
    if not value:
        raise ValueError('valuation of zero')
    return (value & -value).bit_length() - 1


def step(value, multiplier=3, forcing=1):
    numerator = multiplier * Q(value) + forcing
    if numerator.denominator % 2 == 0:
        raise ValueError('even rational denominator')
    exponent = valuation(numerator.numerator)
    return numerator / 2**exponent, exponent


def cycle(word, multiplier=3, forcing=1):
    if not word or any(e < 1 for e in word):
        raise ValueError('positive word required')
    start = Q(forcing * carry(word, multiplier), conductor(word, multiplier))
    value = start
    result = []
    for exponent in word:
        if value.numerator % 2 != 1 or value.denominator % 2 != 1:
            raise ValueError('phase is not an odd rational')
        result.append(value)
        value, actual = step(value, multiplier, forcing)
        if actual != exponent:
            raise ValueError('nonliteral word edge')
    if value != start:
        raise ValueError('unclosed word')
    return tuple(result)


def primitive(word):
    for size in range(1, len(word) + 1):
        if len(word) % size == 0 and word[:size] * (len(word) // size) == word:
            return word[:size]
    raise ValueError('empty word')


def canonical(word):
    return min(word[j:] + word[:j] for j in range(len(word)))


def compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for first in range(1, total - length + 2):
        for tail in compositions(total - first, length - 1):
            yield (first,) + tail


def decode(value, length, total):
    """The unique positive exponent word with these counts and carry, if any."""
    value = Q(value)
    if value.denominator != 1 or value <= 0 or total < length:
        return None
    value = int(value)
    if value % 2 == 0:
        return None
    word = []
    for remaining in range(length, 1, -1):
        tail = value - 3 ** (remaining - 1)
        if tail <= 0:
            return None
        exponent = valuation(tail)
        if exponent < 1 or total - exponent < remaining - 1:
            return None
        word.append(exponent)
        total -= exponent
        value = tail // 2**exponent
    return tuple(word) + (total,) if value == 1 and total >= 1 else None


def uword(r, terminal=3):
    return (1, 2) * r + (1, 1, terminal)


def vfour(r):
    return (1, 2, 3) if r == 0 else (1, 1) + (2, 1) * (r - 1) + (2, 2, 3)


def vthree(r, version=1):
    if r == 1:
        return (1, 1, 1, 1, 4)
    if version == 1:
        return (1, 1, 1, 3) + (2, 1) * (r - 2) + (1, 2, 2)
    return (1, 1, 1, 1, 2) + (2, 1) * (r - 2) + (2, 3)


def affine_phases(word, initial=(Q(1), Q(0))):
    slope, offset = initial
    result = [(slope, offset)]
    for exponent in word:
        slope = 3 * slope / 2**exponent
        offset = (3 * offset + 1) / 2**exponent
        result.append((slope, offset))
    return result


def all_phase_maximum_guard(source, target, initial):
    """Every target phase is below a source phase for every boundary x>=1."""
    source_rows = affine_phases(source)
    for a, b in affine_phases(target, initial)[:-1]:
        if not any(A >= a and A + B > a + b for A, B in source_rows):
            return False
    return True


def rational_trajectory(start, limit=500):
    value = Q(start)
    seen, values, word = {}, [], []
    while value not in seen:
        if len(values) >= limit:
            raise RuntimeError('trajectory certificate exhausted its bound')
        seen[value] = len(values)
        values.append(value)
        value, exponent = step(value)
        if exponent < 1:
            raise ValueError('trajectory left odd-rational domain')
        word.append(exponent)
    return tuple(values), tuple(word), seen[value]
