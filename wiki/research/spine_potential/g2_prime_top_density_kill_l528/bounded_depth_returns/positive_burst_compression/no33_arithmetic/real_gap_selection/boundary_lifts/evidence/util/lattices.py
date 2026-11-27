"""Exact saturated integer kernels and reproducible binary prefixes."""

import math, random, sys
from fractions import Fraction as F
from common import *


def rand_bits(n, seed=12345):
    rng = random.Random(seed)
    return [rng.randint(0, 1) for _ in range(9 * n + 2)]


def alt_bits(n):
    return [j % 2 for j in range(9 * n + 2)]


def zero_bits(n):
    return [0] * (9 * n + 2)


WORDS = {
    'center': center_bits,
    'TM': tm_bits,
    'random': rand_bits,
    'alt10': alt_bits,
    'zero': zero_bits,
}


def deep(n, ph, a):
    rows = list(range(2 - a, n + 1))
    ncols = 2 * n - a + 2
    if ncols - len(rows) <= 0:
        return []
    A = integer_T(n, ph, rows, ncols)
    ker = int_kernel(A, ncols)
    return [v + [0] * (2 * n + 1 - ncols) for v in ker]


def shift(v, l):
    return [0] * l + v[: len(v) - l]
