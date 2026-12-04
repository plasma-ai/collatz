"""Exhaustive finite-window tests; no all-window classification is asserted."""

from fractions import Fraction as Q
from functools import lru_cache

from .bridge import require


def step(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


@lru_cache(maxsize=None)
def parity(n):
    seen, bits = {}, []
    while n not in seen:
        require(len(bits) < 100000, 'finite-input orbit guard exhausted')
        seen[n] = len(bits)
        bits.append(n % 2)
        n = step(n)
    first = seen[n]
    return bits[:first], bits[first:]


def affine(bits):
    coefficient, numerator, denominator = 1, 0, 1
    for bit in bits:
        if bit:
            coefficient *= 3
            numerator = 3 * numerator + denominator
        denominator *= 2
    return coefficient, numerator, denominator


def inverse(prefix, period):
    require(period, 'empty period')
    aa, bb, qq = affine(period)
    value = Q(bb, qq - aa)
    aa, bb, qq = affine(prefix)
    return (qq * value - bb) / aa


@lru_cache(maxsize=None)
def windows(n, width):
    prefix, period = parity(n)
    sequence = list(prefix)
    while len(sequence) < len(prefix) + len(period) + width:
        sequence.extend(period)
    indices = []
    for i in range(len(prefix) + len(period)):
        value = 0
        for bit in sequence[i:i + width]:
            value = 2 * value + bit
        indices.append(value)
    return indices[:len(prefix)], indices[len(prefix):]


def image(n, width, rules):
    prefix, period = windows(n, width)
    transformed = [[(rule >> index) & 1 for index in part for rule in rules]
                   for part in (prefix, period)]
    return inverse(*transformed)


def passes(inputs, width, rules):
    return all(image(n, width, rules).denominator == 1 for n in inputs)


def audit():
    inputs = sorted(range(-60, 61), key=abs)
    for n in inputs:
        require(inverse(*parity(n)) == n, 'inverse parity hand check')
    # One-bit complement has a finite native failure.
    require([image(n, 1, (1,)) for n in (1, 2, 3)] == [2, 1, Q(-4, 9)])
    require(step(1)**2 == 4 and step(step(1**2)) == 1, 'quadratic first test')
    survivors = [rule for rule in range(2**16) if passes(inputs, 4, (rule,))]
    projections = [sum(((index >> bit) & 1) << index for index in range(16))
                   for bit in range(4)]
    require(set(survivors) == {0, 65535, *projections}, 'window-four survivors')
    small = [n for n in inputs if abs(n) <= 3]
    pairs = [(first, second) for first in range(256) for second in range(256)
             if passes(small, 3, (first, second))]
    require(len(pairs) == 211, 'speed-two prefilter count')
    survivors2 = [rules for rules in pairs if passes(inputs, 3, rules)]
    require(set(survivors2) == {(0, 0), (0, 255), (255, 0), (255, 255)},
            'window-three speed-two survivors')
    return dict(input_interval=[-60, 60], window_four_rules=65536,
                window_four_survivors=survivors, window_three_pairs=65536,
                small_interval_survivors=211, speed_two_survivors=survivors2)
