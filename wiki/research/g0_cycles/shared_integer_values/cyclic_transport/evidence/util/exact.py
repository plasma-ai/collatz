"""Exact rows, affine coefficients and retained cyclic-transport fixtures."""

from __future__ import annotations

import json
from fractions import Fraction
from functools import reduce
from math import gcd
from pathlib import Path

from gmpy2 import remove


def require(condition, message):
    """An obligation that remains active under python -O."""
    if not condition:
        raise ValueError(message)


def valuation(n, prime):
    n = abs(n)
    if not n:
        raise ValueError('valuation of zero is not finite')
    if prime == 2:
        return (n & -n).bit_length() - 1
    return int(remove(n, prime)[1])


def core_numerator(n):
    n = abs(n)
    if not n:
        return 0
    return n // (2 ** valuation(n, 2) * 3 ** valuation(n, 3))


def cycle(word, multiplier=3, force=1):
    """Common reduced denominator, with a positive denominator convention."""
    require(
        bool(word) and all(isinstance(e, int) and e > 0 for e in word),
        'positive integer exponents required',
    )
    offset = total = 0
    for exponent in word:
        offset = multiplier * offset + 2**total
        total += exponent
    denominator = 2**total - multiplier ** len(word)
    require(denominator != 0, 'nonzero closure determinant required')
    current = force * offset
    numerators = []
    for exponent in word:
        numerators.append(current)
        current, remainder = divmod(
            multiplier * current + force * denominator, 2**exponent
        )
        require(remainder == 0, 'cyclic numerator row is exact')
    require(current == numerators[0], 'literal closure')
    divisor = reduce(gcd, numerators + [denominator])
    if denominator < 0:
        divisor = -divisor
    return [n // divisor for n in numerators], denominator // divisor


def affine(word, length, start=0, multiplier=3, force=1):
    """Actual prefix weights in common denominator 2^S_(length-1)."""
    require(length > 0, 'nonempty prefix')
    sums, offsets = [0], [0]
    for j in range(length - 1):
        offsets.append(multiplier * offsets[-1] + 2 ** sums[-1])
        sums.append(sums[-1] + word[(start + j) % len(word)])
    total = sums[-1]
    slopes = [multiplier**j * 2 ** (total - s) for j, s in enumerate(sums)]
    forcings = [force * b * 2 ** (total - s) for b, s in zip(offsets, sums)]
    return slopes, forcings, total


def relation(word, coefficients, start=0, multiplier=3, force=1):
    slopes, forcings, total = affine(word, len(coefficients), start, multiplier, force)
    return (
        sum(c * a for c, a in zip(coefficients, slopes)),
        sum(c * b for c, b in zip(coefficients, forcings)),
        total,
    )


def support_coefficients(support):
    return [support.get(j, 0) for j in range(max(support) + 1)]


def value(numerators, denominator, coefficients, start=0):
    return Fraction(
        sum(
            c * numerators[(start + j) % len(numerators)]
            for j, c in enumerate(coefficients)
        ),
        denominator,
    )


def long_word():
    # This source asset belongs to adaptive_arity; it is deliberately not copied.
    path = (
        Path(__file__).resolve().parents[3] / 'adaptive_arity/evidence/assets/word.json'
    )
    word = json.loads(path.read_text())
    require(len(word) == 15601 and sum(word) == 24727, 'long fixture domain')
    return word


SMALL_WORDS = {
    'four47': [1, 1, 1, 4],
    'ten499': [1] * 4 + [2] * 6,
    'seventeen5': [1, 1, 1, 1, 1, 2, 1, 1, 2, 1, 2, 3, 2, 1, 1, 1, 5],
}


def mechanical_word():
    return [((j + 1) * 485) // 306 - (j * 485) // 306 for j in range(306)]
