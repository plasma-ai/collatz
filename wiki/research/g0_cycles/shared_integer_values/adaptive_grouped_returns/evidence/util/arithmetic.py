"""Exact affine composition, literal numerators and deterministic decoding."""

from fractions import Fraction as Q


def then(first, second):
    """Apply the first affine map, then the second."""
    return second[0] * first[0], second[0] * first[1] + second[1]


def word(letters, multiplier=3, forcing=1):
    result = (Q(1), Q(0))
    for exponent in letters:
        if exponent < 1:
            raise ValueError('literal exponents must be positive')
        result = then(result, (Q(multiplier, 2**exponent), Q(forcing, 2**exponent)))
    return result


def source(pads):
    """Return l, B, C for Phi=(3**l X+C)/2**B."""
    length, total, constant = 0, 0, 0
    for padding in pads:
        if padding < 0:
            raise ValueError('padding must be nonnegative')
        ell, power = padding + 4, padding + 8
        constant = 3**ell * constant + 2**total * (3**ell + 2**(padding + 1))
        length += ell
        total += power
    return length, total, constant


def padsmap(pads):
    length, total, constant = source(pads)
    return Q(3**length, 2**total), Q(constant, 2**total)


def at(affine, value):
    return affine[0] * value + affine[1]


def core6(number):
    number = abs(number)
    if not number:
        return 0
    for prime in (2, 3):
        while number % prime == 0:
            number //= prime
    return number


def decode(numerator, length, total):
    """Unique positive-exponent word, or None; all arithmetic is integral."""
    if length < 1 or total < length or numerator < 1:
        return None
    result = []
    used = 0
    for remaining in range(length - 1, 0, -1):
        numerator -= 3**remaining
        if numerator <= 0:
            return None
        exponent = (numerator & -numerator).bit_length() - 1
        if exponent < 1 or used + exponent > total - remaining:
            return None
        result.append(exponent)
        used += exponent
        numerator >>= exponent
    if numerator != 1 or total - used < 1:
        return None
    return result + [total - used]


def self_word(chart, pads):
    length, total, constant = source(pads)
    numerator = chart[0] * constant + chart[1] * (2**total - 3**length)
    if numerator.denominator != 1:
        return None
    return decode(numerator.numerator, length, total)


def orbit(value, letters, multiplier=3, forcing=1):
    values = []
    for exponent in letters:
        values.append(value)
        value = (multiplier * value + forcing) / 2**exponent
    return values, value


def normalized_orbit(value, limit=10000):
    """Exact rational orbit until its first repeated value; fail on nonclosure."""
    seen, values, letters = {}, [], []
    while value not in seen:
        if len(values) >= limit or not value.numerator % 2 or not value.denominator % 2:
            raise ValueError('rational orbit left its stated domain or finite bound')
        seen[value] = len(values)
        values.append(value)
        following = 3 * value + 1
        if not following:
            raise ValueError('zero reached in nonzero rational orbit')
        absolute = abs(following.numerator)
        exponent = (absolute & -absolute).bit_length() - 1
        if exponent < 1:
            raise ValueError('nonpositive normalized exponent')
        letters.append(exponent)
        value = following / 2**exponent
    return values, letters, seen[value]


def physical_word(pads):
    halves = [[], []]
    paths = ([3, 1, 2, 1], [1, 2, 1, 5])
    for index, padding in enumerate(pads):
        for sheet in (0, 1):
            halves[sheet] += [1] * padding + paths[(index + sheet) % 2]
    return halves[0] + halves[1]
