"""Exact rational cycle and two-position numerator definitions for L2220."""

from fractions import Fraction


def prefix(word):
    result = [0]
    for exponent in word:
        result.append(result[-1] + exponent)
    return result


def rho(word, q=3):
    sums = prefix(word)
    return sum(q ** (len(word) - 1 - j) * 2 ** sums[j]
               for j in range(len(word)))


def delta(word, q=3):
    return 2 ** sum(word) - q ** len(word)


def rot(word, position):
    position %= len(word)
    return tuple(word[position:]) + tuple(word[:position])


def cycle(word, q=3, c=1):
    return [Fraction(c * rho(rot(word, i), q), delta(word, q))
            for i in range(len(word))]


def transfer(word, recipient, donor):
    if recipient == donor or word[donor] < 2:
        raise ValueError("a unit transfer needs distinct positions and a donor >=2")
    result = list(word)
    result[recipient] += 1
    result[donor] -= 1
    return tuple(result)


def segment_change(word, recipient, donor, q=3):
    sums = prefix(word)
    if recipient < donor:
        segment = word[recipient + 1:donor + 1]
        return (q ** (len(word) - 1 - donor) * 2 ** sums[recipient + 1]
                * rho(segment, q))
    segment = word[donor + 1:recipient + 1]
    return (-q ** (len(word) - 1 - recipient) * 2 ** (sums[donor + 1] - 1)
            * rho(segment, q))
