"""Exact reset tapes and the explicitly nonword rational control."""

import math
import random
from flint import nmod_mat

CHECKER = None


def check(condition, label):
    if CHECKER is not None:
        CHECKER.check(label, bool(condition))
    if not condition:
        raise ArithmeticError(label)


def series(kind, n):
    cs = [0] * (n + 1)
    if kind == 'ctl':
        u = -243
        for j in range(n + 1):
            c = u % 2
            cs[j] = c
            u = 3 * (u - c) // 2
        return cs
    rnd = random.Random(7)
    e = 0
    j = 0
    while e <= n:
        cs[e] += 2**j
        j += 1
        b = 0 if kind == 'zero' else j % 2 if kind == 'alt' else rnd.randrange(2)
        e += 4 * j + 5 + b
    return cs


def sparse_control(n):
    cs = [0] * (n + 1)
    u, e, j = (-243, 0, 0)
    while e <= n:
        gap = 4 * (j + 1) + 5
        modulus = 2 ** (gap + 1)
        digit = u % modulus
        if (u - digit) // modulus % 2 == 0:
            digit += modulus
        check(
            0 < digit < 2 * modulus and digit % 2 == 1,
            '0 < digit < 2 * modulus and digit % 2 == 1',
        )
        cs[e] = 2**j * digit
        u = 3**gap * ((u - digit) // modulus)
        check(u < 0 and u % 2 == 1, 'u < 0 and u % 2 == 1')
        e += gap
        j += 1
    return cs


def binary_series(n):
    """The retained determinant-defined bit tape, with both F_3 tests."""
    length = math.isqrt(n // 2) + 3
    beta = [1]
    for size in range(1, (length + 1) // 2 + 1):
        for start, signed in ((1, False), (2, True)):
            candidates = []
            for bit in (0, 1):
                vals = beta + [bit]
                a = [
                    [
                        (2 * vals[start + i + j] - 1) % 3
                        if signed
                        else vals[start + i + j]
                        for j in range(size)
                    ]
                    for i in range(size)
                ]
                if nmod_mat(a, 3).det():
                    candidates.append(bit)
            check(candidates, 'candidates')
            beta.append(candidates[0])
    bits = [0] + [1 - b for b in beta[1:]]
    cs = [0] * (n + 1)
    e = 0
    for j, b in enumerate(bits):
        if j:
            e += 4 * j + 5 + b
        if e > n:
            break
        cs[e] = 2**j
    check(e > n, 'e > n')
    return cs
