"""Exact finite decoders for dyadic heads and literal integer certificates.

The search recurs only on the dyadic denominator exponent. Cache bounds limit
memory, not mathematical coverage. No elapsed-time or node cutoff is used.
"""

from fractions import Fraction
from functools import lru_cache


def require(condition, message):
    if not condition:
        raise ValueError(message)


def counts(word):
    return word.count('U') + word.count('V'), 2 * (
        word.count('U') + word.count('P')
    ) + word.count('V')


def shadow(word):
    numerator = binary = ternary = 0
    for letter in word:
        if letter == 'o':
            numerator *= 3
            binary += 1
            ternary += 1
        else:
            require(letter in 'up', 'unknown forward letter')
            numerator = (3 * numerator if letter == 'u' else numerator) + (1 << binary)
            binary += 2
            ternary += letter == 'u'
    return numerator, binary, ternary


def forward(x, letter, *, literal=False):
    if letter == 'o':
        require(not literal or x % 2 == 1, 'odd forward guard')
        return (3 * x + 1) // 2 if literal else (3 * x + 1) / 2
    if letter == 'u':
        require(not literal or x % 4 == 0, 'u forward guard')
        return 3 * x // 4 if literal else 3 * x / 4
    require(letter == 'p', 'unknown forward letter')
    require(not literal or x % 4 == 2, 'p forward guard')
    return (x - 2) // 4 if literal else (x - 2) / 4


def inverse(x, letter):
    x = Fraction(x)
    residue = x.numerator * pow(x.denominator, -1, 3) % 3
    if letter == 'V':
        require(residue == 2, 'V inverse guard')
        return (2 * x - 1) / 3
    if letter == 'U':
        require(residue == 0, 'U inverse guard')
        return 4 * x / 3
    require(letter == 'P', 'unknown inverse letter')
    return 4 * x + 2


def word_mod(value, precision):
    used = 0
    word = ''
    while used < precision:
        letter = 'o' if value % 2 else 'u' if value % 4 == 0 else 'p'
        bits = 1 if letter == 'o' else 2
        if used + bits > precision:
            break
        value = forward(value, letter, literal=True)
        used += bits
        word += letter
    return word


@lru_cache(maxsize=100000)
def full_heads(y, exponent):
    """x-coordinate search: largest ternary count for each binary count."""
    if exponent == 0:
        return ((0, 0, ''),) if y == -3 else ((1, 1, 'V'),) if y == -4 else ()
    if y < -(1 << exponent) and abs(y + (1 << exponent)) > 3 ** (exponent + 1):
        return ()
    choices = []
    if (y - (1 << (exponent - 1))) % 3 == 0:
        choices.append((1, 1, 'V', (y - (1 << (exponent - 1))) // 3, exponent - 1))
    if exponent >= 2:
        choices.append((0, 2, 'P', y + (1 << (exponent - 1)), exponent - 2))
        if y % 3 == 0:
            choices.append((1, 2, 'U', y // 3, exponent - 2))
    else:
        choices.append((0, 2, 'P', 2 * y + 2, 0))
        if y % 3 == 0:
            choices.append((1, 2, 'U', 2 * y // 3, 0))
    answers = {}
    for da, db, letter, next_y, next_exponent in choices:
        for b, a, suffix in full_heads(next_y, next_exponent):
            b, a = b + db, a + da
            if b not in answers or a > answers[b][0]:
                answers[b] = (a, letter + suffix)
    return tuple((b, a, word) for b, (a, word) in sorted(answers.items()))


def best_full(h, tail):
    numerator, binary, ternary = shadow(tail)
    height = h + 2
    exponent = height + 1 + binary
    y = ((numerator - (1 << binary)) << (height + 1)) - 3 ** (height + ternary)
    best = None
    for b, a, word in full_heads(y, exponent):
        difference = height + 1 + ternary - a
        reserve_shift = (1 + difference) // 2
        ratio = Fraction(2) ** (b - exponent - 2 + 3 * reserve_shift) * Fraction(3) ** (
            difference - 2 * reserve_shift
        )
        if best is None or ratio < best[0]:
            best = (ratio, word)
    return best


@lru_cache(maxsize=100000)
def cost_head(y, exponent, budget):
    """v-coordinate search: all heads with cost U+2P at most budget."""
    if budget < 0:
        return None
    if exponent == 0:
        return '' if y == 2 else 'V' if y == 3 else None
    if y > 3 ** (exponent + 1):
        return None
    if y % 3 == 0:
        suffix = cost_head(y // 3, exponent - 1, budget)
        if suffix is not None:
            return 'V' + suffix
    if exponent >= 2:
        shifted = y + (1 << (exponent - 2))
        next_exponent = exponent - 2
    else:
        shifted = 2 * y + 1
        next_exponent = 0
    if shifted % 3 == 0 and budget >= 1:
        suffix = cost_head(shifted // 3, next_exponent, budget - 1)
        if suffix is not None:
            return 'U' + suffix
    if budget >= 2:
        suffix = cost_head(shifted, next_exponent, budget - 2)
        if suffix is not None:
            return 'P' + suffix
    return None


@lru_cache(maxsize=100000)
def zero_heads(numerator, binary):
    """All attainable ternary counts, with a representative zero head each."""
    if numerator == 0:
        return ((0, ''),) if binary == 0 else ()
    if numerator < 0 or binary < 2 or numerator > 3 ** (binary - 2):
        return ()
    choices = []
    if numerator % 3 == 0:
        choices.append((1, 'V', numerator // 3, binary - 1))
    shifted = numerator - (1 << (binary - 2))
    if shifted >= 0:
        choices.append((0, 'P', shifted, binary - 2))
        if shifted % 3 == 0:
            choices.append((1, 'U', shifted // 3, binary - 2))
    answers = {}
    for da, letter, next_y, next_b in choices:
        for a, suffix in zero_heads(next_y, next_b):
            answers[a + da] = letter + suffix
    return tuple(sorted(answers.items()))


def residual_bound(excess):
    power = 0
    while 3 ** (power + 1) <= 3 ** (excess - 1) * 2 ** (power + 1):
        power += 1
    return excess - 1 + power


def residual(excess, reserve):
    exponent = excess + reserve + 1
    y = 3**reserve
    if reserve:
        suffix = cost_head(y + (1 << (exponent - 2)), exponent - 2, excess - 1)
        return None if suffix is None else 'P' + suffix
    return cost_head(y, exponent, excess + 1)


def threshold(tail):
    numerator, binary, ternary = shadow(tail)
    cost = binary - ternary
    upper = 6 ** (cost + 1) * ((1 << binary) + numerator)
    power = 0
    while 3 ** (power + 1) * (1 << binary) <= 2 ** (power + 1) * upper:
        power += 1
    return 2 * cost + 2 + power


def compiled(h, tail):
    numerator, binary, ternary = shadow(tail)
    height = h + 2
    for a, first in zero_heads(numerator, binary):
        excess = a - ternary
        if excess < 1:
            continue
        for reserve in range(min(height - excess, residual_bound(excess)) + 1):
            last = residual(excess, reserve)
            if last is not None:
                return first + 'V' * (height - excess - reserve) + last
    return None


def replay_full(h, tail, head):
    x = Fraction(-3)
    for letter in 'op' + 'o' * (h + 2) + tail:
        x = forward(x, letter)
    for letter in head:
        x = inverse(x, letter)
    return x == -3


def clear_caches():
    full_heads.cache_clear()
    cost_head.cache_clear()
    zero_heads.cache_clear()
