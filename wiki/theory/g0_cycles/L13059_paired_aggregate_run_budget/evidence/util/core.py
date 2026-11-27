"""Exact paired block identities, with literal ordinary domain checks."""

from fractions import Fraction

BLOCKS = ((2, 4, 0, 0), (3, 5, 1, 13), (4, 6, 5, 11))


def affine(word):
    k = a = tau = 0
    for i in word:
        kk, aa, tt, _ = BLOCKS[i]
        tau = 3**kk * tau + 2**a * tt
        k += kk
        a += aa
    return k, a, tau


def replay(start, word):
    values = [start]
    z = start
    for i in word:
        k, a, t, c = BLOCKS[i]
        if z % 2**a != c:
            raise ValueError('native block domain failed')
        z = (3**k * z + t) // 2**a
        values.append(z)
    return values


def rational_cycle(word):
    k, a, tau = affine(word)
    denominator = 2**a - 3**k
    if denominator <= 0:
        raise ValueError('word has no positive rational fixed point')
    z = Fraction(tau, denominator)
    values = [z]
    for i in word:
        k, a, t, _ = BLOCKS[i]
        z = (3**k * z + t) / 2**a
        if z.denominator % 2 == 0:
            raise ValueError('rational block has left the dyadic integers')
        values.append(z)
    if values[-1] != values[0]:
        raise ValueError('rational closure failed')
    return values
