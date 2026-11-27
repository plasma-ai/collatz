"""Deterministic inputs and direct affine composition, without saved outputs."""

from fractions import Fraction
from math import isqrt

from .checks import need as require


def valuation(n, prime=2):
    if n == 0:
        raise ValueError('valuation of zero')
    n, count = abs(n), 0
    while n % prime == 0:
        n //= prime
        count += 1
    return count


def affine(word, a=3, b=1):
    A, B, q = 1, 0, 1
    for bit in word:
        B = a**bit * B + b * bit * q
        A *= a**bit
        q *= 2
    return A, B, q


def prefix(word, a=3, b=1):
    A, B, r, C, q = 1, 0, 0, 0, 1
    rows = [(A, B, r, C)]
    for bit in word:
        epsilon = (C + bit) % 2
        r += epsilon * q
        B = a**bit * B + b * bit * q
        A *= a**bit
        q *= 2
        C, remainder = divmod(A * r + B, q)
        require(remainder == 0, 'prefix carry is integral')
        rows.append((A, B, r, C))
    return rows


def orbit_tape(seed, length, a=3, b=1):
    x, tape, states = seed, [], [seed]
    for _ in range(length):
        bit = x % 2
        tape.append(bit)
        x = (a * x + b) // 2 if bit else x // 2
        states.append(x)
    return tape, states


def stage(j, family):
    """The two L4901 words and the canonical L4902 word."""
    if family.startswith('L4901'):
        D = j + 8
        count = 1 if family.endswith('k1') else 2
        head = ([1] * D + [0]) * count
        padding, stride = 1, 1
    else:
        D = 8 + isqrt(j)
        head = [v for d in (D, D + 1, D + 2, D + 3)
                for v in [1] * d + [0]]
        padding, stride = 2, 6
    base = head + [1, 1, 0] * (D + 1)
    odd = sum(base)
    while 3**(odd + 1) >= 4 * 2**(len(base) + padding + stride):
        padding += stride
    word = base + [0] * padding
    require(Fraction(3**odd, 2**len(word)) >= Fraction(4, 3),
            'fixture stage growth')
    return word


def square_word(D, high):
    """Both middle orders use the retained ternary padding on every map."""
    base_length = 7 * D + 13
    padding = len(stage((D - 8)**2, 'L4902')) - base_length
    mids = (D + 1, D + 2) if high else (D + 2, D + 1)
    head = [v for d in (D, *mids, D + 3) for v in [1] * d + [0]]
    return head + [1, 1, 0] * (D + 1) + [0] * padding


def choice(j, kind):
    if kind == 'constant':
        return 1
    if kind == 'thue_morse':
        return j.bit_count() % 2
    if kind == 'period30':
        return int(j % 30 in {0, 1, 2, 3, 4, 7, 8, 9, 10, 11})
    if kind == 'mixed':
        u = (j + 0x9E3779B97F4A7C15) & ((1 << 64) - 1)
        u = ((u ^ (u >> 30)) * 0xBF58476D1CE4E5B9) & ((1 << 64) - 1)
        u = ((u ^ (u >> 27)) * 0x94D049BB133111EB) & ((1 << 64) - 1)
        return (u ^ (u >> 31)) & 1
    raise ValueError(kind)


def depth_choices(count, kind):
    u, result = 0x89ABCDEF, []
    for j in range(count):
        if kind == 'random':
            u = (1664525 * u + 1013904223) % 2**32
            bit = (u >> 16) & 1
        else:
            bit = j.bit_count() % 2
        result.append(bit)
    return result


def evaluate(coefficients, point):
    value = Fraction(0)
    for coefficient in reversed(coefficients):
        value = value * point + coefficient
    return value
