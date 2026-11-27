"""Exact word arithmetic; no search result or success log is an input."""

from fractions import Fraction
from itertools import combinations


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def carry(word):
    value, total = 0, 0
    for exponent in word:
        value, total = 3 * value + 2**total, total + exponent
    return value


def literal(word):
    require(bool(word) and all(e >= 1 for e in word), "positive literal letters")
    return Fraction(3**len(word), 2**sum(word)), Fraction(carry(word), 2**sum(word))


def after(f, g):
    """The affine map f composed after g."""
    return f[0] * g[0], f[0] * g[1] + f[1]


def value(f, x):
    return f[0] * x + f[1]


def word_map(labels, maps):
    result = (Fraction(1), Fraction(0))
    for label in labels:
        result = after(maps[label], result)
    return result


def primitive_period(word):
    for size in range(1, len(word) + 1):
        if len(word) % size == 0 and word == word[:size] * (len(word) // size):
            return size
    raise ArithmeticError("empty word")


def cycle(word, forcing=1):
    determinant = 2**sum(word) - 3**len(word)
    require(determinant > 0, "positive determinant")
    start = Fraction(forcing * carry(word), determinant)
    x, phases = start, []
    for exponent in word:
        require(x > 0 and x.numerator % 2 and x.denominator % 2,
                "positive odd rational phase")
        phases.append(x)
        x = (3 * x + forcing) / 2**exponent
    require(x == start, "complete literal seam")
    for i, x in enumerate(phases):
        require(3 * x + forcing == 2**word[i] * phases[(i + 1) % len(word)],
                "every literal edge")
    return phases


def compositions(length, total):
    """Every ordered positive composition, once, in a deterministic order."""
    for cuts in combinations(range(1, total), length - 1):
        ends = (0, *cuts, total)
        yield [b - a for a, b in zip(ends, ends[1:])]


def valuation_two(x):
    x = Fraction(x)
    require(x != 0, "nonzero valuation argument")
    n, d = abs(x.numerator), x.denominator
    return (n & -n).bit_length() - (d & -d).bit_length()


def odd_part(n):
    n = abs(n)
    require(n != 0, "nonzero odd-part argument")
    return n // (n & -n)


def smooth_denominator(x):
    d = Fraction(x).denominator
    for prime in (2, 3):
        while d % prime == 0:
            d //= prime
    return d == 1


def decode(c, length, total):
    """Invert a carry uniquely, with every positive-letter guard checked."""
    c = Fraction(c)
    if c.denominator != 1:
        return None
    c, word = c.numerator, []
    for j in range(length - 1):
        tail = c - 3 ** (length - j - 1)
        if tail <= 0:
            return None
        exponent = valuation_two(tail)
        if exponent < 1:
            return None
        word.append(exponent)
        c = tail // 2**exponent
    word.append(total - sum(word))
    if c != 1 or word[-1] < 1:
        return None
    return word


def orbit(multiplier, forcing, start):
    x, seen, phases, word = start, set(), [], []
    while x not in seen:
        require(len(phases) < 10000, "finite control bound")
        seen.add(x)
        phases.append(x)
        numerator = multiplier * x + forcing
        exponent = valuation_two(numerator)
        require(exponent >= 1, "exact positive odd-map exponent")
        word.append(exponent)
        x = numerator // 2**exponent
    require(x == start, "control starts on its cycle")
    return phases, word
