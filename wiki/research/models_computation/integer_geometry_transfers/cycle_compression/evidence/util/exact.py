"""Exact word arithmetic for the complete-cycle compression checks."""

from fractions import Fraction
from functools import lru_cache


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def bits(text):
    return tuple(int(character) for character in text)


@lru_cache(maxsize=100000)
def affine(word, multiplier=3, unit=1):
    numerator = 0
    for position, bit in enumerate(word):
        if bit:
            numerator = multiplier * numerator + unit * 2**position
    return multiplier**sum(word), numerator, 2**len(word)


def conductor(word, multiplier=3):
    return 2**len(word) - multiplier**sum(word)


@lru_cache(maxsize=100000)
def point(word, multiplier=3, unit=1):
    slope, numerator, scale = affine(word, multiplier, unit)
    return Fraction(numerator, scale - slope)


@lru_cache(maxsize=25000)
def orbit(word, multiplier=3, unit=1):
    value = point(word, multiplier, unit)
    states = []
    for bit in word:
        require(value.denominator % 2 == 1, 'even rational denominator')
        require(value.numerator % 2 == bit, 'incorrect branch parity')
        states.append(value)
        value = (multiplier * value + unit) / 2 if bit else value / 2
    require(value == states[0], 'cycle does not close')
    require(len({value.denominator for value in states}) == 1,
            'cycle denominators differ')
    return tuple(states)


def primitive(word):
    for length in range(1, len(word) + 1):
        if len(word) % length == 0 and word == word[:length] * (len(word) // length):
            return word[:length]
    raise ArithmeticError('no primitive root')


def necklace(word):
    word = primitive(word)
    return min(word[offset:] + word[:offset] for offset in range(len(word)))


def necklaces(length):
    """Generate each binary necklace once, by the lexicographic recursion."""
    work = [0] * (length + 1)

    def generate(position, period):
        if position > length:
            if length % period == 0:
                yield tuple(work[1:])
            return
        work[position] = work[position - period]
        yield from generate(position + 1, period)
        if work[position - period] == 0:
            work[position] = 1
            yield from generate(position + 1, position)

    yield from generate(1, 1)


def rotations(word):
    return tuple(word[offset:] + word[:offset] for offset in range(len(word)))


def parity_representative(word):
    slope, numerator, scale = affine(word)
    residue = (-numerator * pow(slope, -1, scale)) % scale
    return residue or scale


def has_double_zero(word):
    return any(word[index] == word[(index + 1) % len(word)] == 0
               for index in range(len(word)))


CALIBRATIONS = (
    ('3+ 5/7', 3, 1, bits('1100'), Fraction(5, 7)),
    ('3+ 19/5', 3, 1, bits('11100'), Fraction(19, 5)),
    ('3+ 19/37', 3, 1, bits('111000'), Fraction(19, 37)),
    ('3+ terminal', 3, 1, bits('10'), Fraction(1)),
    ('3- 5', 3, -1, bits('110'), Fraction(5)),
    ('3- 17', 3, -1, bits('11110111000'), Fraction(17)),
    ('5+ 13', 5, 1, bits('1110000'), Fraction(13)),
    ('5+ 17', 5, 1, bits('1100100'), Fraction(17)),
)

NEGATIVE_BLOCKS = tuple(
    block for base in ('1', '110', '11110111000') for block in rotations(bits(base))
)
