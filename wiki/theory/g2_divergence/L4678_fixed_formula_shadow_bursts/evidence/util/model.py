"""Actual affine transport and complete binary guard for one original pair."""

from fractions import Fraction as F

from common import require
from core import A, word

B0 = F(-1325, 4)


def next_state(delta, b, eta):
    h = max(0, -delta)
    B = 64 * 3**h * b
    require(B.denominator == 1, 'integer carry coordinate before transport')
    epsilon = 1 - B.numerator % 2
    next_delta = delta + eta - epsilon
    next_a = A * F(3)**next_delta
    next_b = (3**eta * b + 1 - eta - next_a * (1 - epsilon)) / 2
    return epsilon, next_delta, next_b


def guard_bits(delta, b):
    h = max(0, -delta)
    B = 64 * 3**h * b
    require(B.denominator == 1, 'integer coordinate for the complete binary guard')
    coefficient = 43 * 3**max(0, delta)
    z_residue = -B.numerator * pow(coefficient, -1, 64) % 64
    return word((z_residue - 1) % 64, 6)


def zero_reset(es, hs, delta, b, limit=3000, bound=400):
    for k in range(1, limit + 1):
        epsilon, delta, b = next_state(delta, b, 0)
        es.append(epsilon)
        hs.append(0)
        if -bound <= b <= -F(1, 1024):
            return k, delta, b
        if b >= 0:
            return -k, delta, b
    return None, delta, b
