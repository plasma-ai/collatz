"""Exact finite unit-forcing laboratories; no all-period conclusion."""

from itertools import combinations
from math import comb

from tools import Checker, evidence_parser


CHECKER = Checker(quiet=True)
EXPECTED_CYCLES = {
    (5, 1, (1, 4)),
    (5, 13, (1, 1, 5)),
    (5, 17, (1, 3, 3)),
    (7, 1, (3,)),
    (15, 1, (4,)),
    (31, 1, (5,)),
    (63, 1, (6,)),
    (127, 1, (7,)),
    (181, 27, (3, 12)),
    (181, 35, (6, 9)),
    (255, 1, (8,)),
    (511, 1, (9,)),
    (1023, 1, (10,)),
}


def need(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def period(word):
    size = len(word)
    return next(p for p in range(1, size + 1)
                if size % p == 0 and word == word[p:] + word[:p])


def minimum_bound(q, length, exponent):
    """Least B with (q B+1)^length < 2^exponent B^length."""
    power_two = 2**exponent

    def below(value):
        return (q * value + 1)**length < power_two * value**length

    upper = 1
    while not below(upper):
        upper *= 2
    lower = max(1, upper // 2)
    while lower < upper:
        middle = (lower + upper) // 2
        if below(middle):
            upper = middle
        else:
            lower = middle + 1
    need(below(lower), 'strict minimum bound')
    need(lower == 1 or not below(lower - 1), 'least minimum bound')
    return lower


def odd_step(q, value):
    numerator = q * value + 1
    exponent = (numerator & -numerator).bit_length() - 1
    return numerator >> exponent, exponent


def multiplier_laboratory():
    """Every admissible even-even cell in the stated finite rectangle."""
    cells = largest_bound = starts = 0
    primitive_cycles = set()
    for q in range(5, 1024, 2):
        for length in range(2, 301, 2):
            exponent = (q**length).bit_length()
            upper_product = (q + 1)**length
            while 2**exponent <= upper_product:
                if exponent % 2:
                    exponent += 1
                    continue
                cells += 1
                bound = minimum_bound(q, length, exponent)
                largest_bound = max(largest_bound, bound)
                for start in range(1, bound, 2):
                    starts += 1
                    value, total, word = start, 0, []
                    for index in range(length):
                        value, entry = odd_step(q, value)
                        total += entry
                        word.append(entry)
                        if total > exponent or (index < length - 1 and value < start):
                            break
                    else:
                        if value == start and total == exponent:
                            word = tuple(word)
                            primitive_length = period(word)
                            need(primitive_length < length,
                                 'no primitive even-even source in the finite cell')
                            primitive_cycles.add((q, start, word[:primitive_length]))
                exponent += 1
    need(cells == 44831 and largest_bound == 221336, 'complete multiplier cell domain')
    need(primitive_cycles == EXPECTED_CYCLES, 'exact encountered primitive classes')
    for q, start, word in primitive_cycles:
        value = start
        for entry in word:
            value, actual = odd_step(q, value)
            need(actual == entry, 'primitive control has exact valuations')
        need(value == start and period(word) == len(word), 'primitive control closes')
        need(len(word) % 2 or sum(word) % 2, 'control is not primitive even-even')
    print(f'Multiplier laboratory: {cells} cells, {starts} odd starts, '
          f'maximum B={largest_bound}, {len(primitive_cycles)} primitive classes.')


def multiply(left, right):
    a, b = left
    c, d = right
    return a*c - b*d, a*d + b*c


def divide(numerator, denominator):
    a, b = denominator
    norm = a*a + b*b
    real, imaginary = multiply(numerator, (a, -b))
    if real % norm or imaginary % norm:
        return None
    return real // norm, imaginary // norm


def compositions(total, length):
    for cuts in combinations(range(1, total), length - 1):
        boundaries = (0,) + cuts + (total,)
        yield tuple(boundaries[i + 1] - boundaries[i] for i in range(length))


def gaussian_laboratory():
    """All positive exponent words for K=2,4,6 and even K<=A<=4K."""
    pi_powers = [(1, 0)]
    for _ in range(24):
        pi_powers.append(multiply(pi_powers[-1], (1, 1)))
    words = integral_words = cells = 0
    for length in (2, 4, 6):
        for exponent in range(length, 4*length + 1, 2):
            cells += 1
            denominator = (pi_powers[exponent][0] - 3**length,
                           pi_powers[exponent][1])
            need(denominator != (0, 0), 'Gaussian conductor is nonzero')
            for word in compositions(exponent, length):
                words += 1
                prefix = real = imaginary = 0
                for index, entry in enumerate(word):
                    a, b = pi_powers[prefix]
                    weight = 3**(length - 1 - index)
                    real += weight*a
                    imaginary += weight*b
                    prefix += entry
                start = divide((real, imaginary), denominator)
                if start is None:
                    continue
                integral_words += 1
                value = start
                for entry in word:
                    need(value[0] % 2 != value[1] % 2, 'Gaussian state is a pi unit')
                    value = divide((3*value[0] + 1, 3*value[1]), pi_powers[entry])
                    need(value is not None, 'Gaussian intermediate state is ordinary')
                need(value == start, 'Gaussian word closes')
                need(period(word) < length, 'no primitive even-even Gaussian source')
    expected = sum(comb(exponent - 1, length - 1)
                   for length in (2, 4, 6)
                   for exponent in range(length, 4*length + 1, 2))
    need(cells == 21 and words == expected == 77766, 'complete Gaussian word domain')
    need(integral_words == 0, 'no integral Gaussian presentation in the finite domain')
    print(f'Gaussian laboratory: {cells} cells, {words} ordered words, '
          f'{integral_words} integral presentations.')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    multiplier_laboratory()
    gaussian_laboratory()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
