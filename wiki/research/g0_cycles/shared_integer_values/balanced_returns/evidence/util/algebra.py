"""Exact balanced closure arithmetic; no mathematical checks use assertions."""

from fractions import Fraction

from flint import fmpz_poly


def require(condition, message):
    if not condition:
        raise ValueError(message)


def prefixes(word):
    result = [0]
    for exponent in word:
        result.append(result[-1] + exponent)
    return result


def balanced(k, total):
    heights = [(total * i + k - 1) // k for i in range(k + 1)]
    return [b - a for a, b in zip(heights, heights[1:])]


def normalize(word):
    k, total = len(word), sum(word)
    sums = prefixes(word)
    cut = min(range(k), key=lambda i: k * sums[i] - total * i)
    word = word[cut:] + word[:cut]
    eps = balanced(k, total)
    q = [a - b for a, b in zip(prefixes(word), prefixes(eps))][:-1]
    require(min(q) == 0, 'minimum-discrepancy normalization')
    return word, eps, [2**a for a in q]


def forced_source(forcing, eps, multiplier=3):
    sums, k = prefixes(eps), len(eps)
    denominator = 2**sums[-1] - multiplier**k
    numerator = sum(forcing[i] * multiplier**(k - 1 - i) * 2**sums[i]
                    for i in range(k))
    values = [Fraction(numerator, denominator)]
    for f, exponent in zip(forcing, eps):
        values.append((multiplier * values[-1] + f) / 2**exponent)
    require(values[-1] == values[0], 'exact endpoint')
    return denominator, numerator, values[:-1]


def source(word, multiplier=3, forcing=1):
    return forced_source([forcing] * len(word), word, multiplier)


def core(number):
    number = abs(int(number))
    for prime in (2, 3):
        while number and number % prime == 0:
            number //= prime
    return number


def valuation(number, prime):
    require(number != 0, 'valuation of nonzero number')
    result = 0
    while number % prime == 0:
        result += 1
        number //= prime
    return result


def norm(forcing, eps, added=False):
    k, sums = len(eps), prefixes(eps)
    degree = k + int(added)
    first = fmpz_poly([-2**sums[-1] * (3 if added else 1)]
                      + [0] * (degree - 1) + [1])
    second = fmpz_poly([forcing[i] * 2**sums[i]
                       for i in reversed(range(k))])
    return int(first.resultant(second))


def stabilize(forcing, eps):
    current, odometer = list(forcing), [0] * len(eps)
    require(min(current) >= 0, 'nonnegative forcing')
    require(2**sum(eps) > 3**len(eps), 'positive dissipation')
    for _ in range(100000):
        changed = False
        for j in range(len(eps)):
            prev = (j - 1) % len(eps)
            count = current[prev] // 2**eps[prev]
            if count:
                current[prev] -= count * 2**eps[prev]
                current[j] += 3 * count
                odometer[j] += count
                changed = True
        if not changed:
            return current, odometer
    raise ArithmeticError('stabilization cap exhausted; no result certified')


def primitive(word):
    return all(word != word[i:] + word[:i] for i in range(1, len(word)))
