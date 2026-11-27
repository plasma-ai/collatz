"""Exact word arithmetic; no orbit decisions use floating point."""

from fractions import Fraction as F
from itertools import combinations

from tools import Checker

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)


def carry(word, multiplier=3):
    numerator, power = 0, 1
    for exponent in word:
        numerator = multiplier * numerator + power
        power <<= exponent
    return numerator


def period(word):
    return next(p for p in range(1, len(word) + 1)
                if len(word) % p == 0 and word == word[:p] * (len(word) // p))


def cycle(word, multiplier=3, offset=1):
    determinant = 2 ** sum(word) - multiplier ** len(word)
    numerator = carry(word, multiplier)
    x = F(offset * numerator, determinant)
    start, values = x, []
    for exponent in word:
        values.append(x)
        z = multiplier * x + offset
        require(z.numerator != 0 and z.denominator % 2 == 1,
                'nonzero odd-denominator edge')
        require(z.numerator % (2 ** exponent) == 0
                and (z.numerator // (2 ** exponent)) % 2 == 1,
                'literal valuation at each edge')
        x = z / (2 ** exponent)
    require(x == start, 'last-to-first closure')
    return determinant, numerator, tuple(values)


def orbit_max_numerator(word, determinant):
    """Integer carry recurrence, including every edge and the closing edge.

    Guards are explicit exceptions, hence active under python -O. The census
    records its coverage and verdict with CHECKER after this hot loop.
    """
    x = carry(word)
    start = largest = x
    for exponent in word:
        z = 3 * x + determinant
        x, remainder = divmod(z, 2 ** exponent)
        if remainder or x % 2 != 1:
            raise ArithmeticError('nonliteral integer carry recurrence')
        largest = max(largest, x)
    if x != start:
        raise ArithmeticError('integer carry return did not close')
    return largest


def compositions(length, total):
    for cuts in combinations(range(1, total), length - 1):
        points = (0,) + cuts + (total,)
        yield tuple(points[i + 1] - points[i] for i in range(length))


def canonical(word):
    return min(word[i:] + word[:i] for i in range(len(word)))


def necklaces(length, total):
    """Least rotations of positive compositions, with their run period."""
    values = [0] * (length + 1)

    def generate(position, run_period, used):
        if position > length:
            if used == total and length % run_period == 0:
                yield tuple(values[1:]), run_period
            return
        lower = values[position - run_period] if position > 1 else 1
        upper = total - used - (length - position)
        for value in range(max(1, lower), upper + 1):
            values[position] = value
            new_period = run_period if value == lower else position
            yield from generate(position + 1, new_period, used + value)

    yield from generate(1, 1, 0)


def source_block(run):
    return (1, 1) + (2, 1) * (run - 1) + (3,)


def target_block(run):
    if run < 2:
        raise ValueError('Q is defined for r >= 2')
    return ((2, 1, 2, 2, 1) if run == 2 else
            (3, 1) + (2, 1) * (run - 3) + (1, 1, 2, 2, 1))


def source_word(runs):
    return sum((source_block(r) for r in runs), ())


def binary_word(runs):
    return sum(((1, 2) * r + (2,) for r in runs), ())


def affine(word, multiplier=3, offset=1):
    slope, constant = F(1), F(0)
    for exponent in word:
        slope = multiplier * slope / (2 ** exponent)
        constant = (multiplier * constant + offset) / (2 ** exponent)
    return slope, constant


def compose(outer, inner):
    return outer[0] * inner[0], outer[0] * inner[1] + outer[1]


def phases(word, initial=(F(1), F(0))):
    output = []
    for exponent in word:
        output.append(initial)
        initial = compose((F(3, 2 ** exponent), F(1, 2 ** exponent)), initial)
    return output


def literal_word(start, length, total, multiplier=3, offset=1):
    x, word = start, []
    for _ in range(length):
        if x.denominator % 2 == 0 or x.numerator % 2 == 0:
            return None
        z = multiplier * x + offset
        numerator = abs(z.numerator)
        if numerator == 0:
            return None
        valuation = (numerator & -numerator).bit_length() - 1
        word.append(valuation)
        x = z / (2 ** valuation)
    return tuple(word) if x == start and sum(word) == total else None


CONTROLS = (
    ('minus5', (1, 2), 3, -1),
    ('minus17', (1, 1, 1, 2, 1, 1, 4), 3, -1),
    ('five13', (1, 1, 5), 5, 1),
    ('five17', (1, 3, 3), 5, 1),
    ('five1', (1, 4), 5, 1),
    ('negative1', (1,), 3, 1),
    ('negative5', (1, 2), 3, 1),
    ('negative17', (1, 1, 1, 2, 1, 1, 4), 3, 1),
    ('offset59', (1, 2, 1, 2, 1, 3), 3, 59),
)
