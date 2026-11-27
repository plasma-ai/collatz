"""Exact elementary lcm and unrestricted-context/Legendre checks."""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product
from math import gcd


def log_interval(q, terms=32):
    q = F(q)
    if q == 1:
        return F(0), F(0)
    if q < 1:
        lo, hi = log_interval(1 / q, terms)
        return -hi, -lo
    z = (q - 1) / (q + 1)
    total = sum((2 * z ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), F(0))
    tail = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return total, total + tail


U = ((1, 1, 0), (1, 0, 0), (1, 0, 0))
D = ((1, 0, 1), (0, 0, 1), (0, 0, 0))
IDENTITY = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
TILES = (('U', 'P'), ('D', 'R'), ('UU', 'AB'), ('DU', 'DB'), ('UDU', 'AEB'))


def matmul(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3))
        for i in range(3)
    )


def matvec(a, v):
    return tuple(sum(a[i][j] * v[j] for j in range(3)) for i in range(3))


def transfer(word):
    matrix = IDENTITY
    for letter in word:
        matrix = matmul(matrix, U if letter == 'U' else D)
    return sum(matrix[0]) + sum(matrix[1])


def full_words(binary):
    edges = {
        0: (('P', 'U', 0), ('R', 'D', 0), ('A', 'U', 1), ('D', 'D', 2)),
        1: (('B', 'U', 0), ('E', 'D', 2)),
        2: (('B', 'U', 0),),
    }
    paths = {(state, '') for state in range(3)}
    for symbol in binary:
        paths = {
            (target, word + label)
            for state, word in paths
            for label, bit, target in edges[state]
            if bit == symbol
        }
    return {word for _, word in paths}


def tile_words(skeleton):
    result = set()
    n = len(skeleton)
    for seam in range(n):
        rotated = skeleton[seam:] + skeleton[:seam]

        def visit(i, word):
            if i == n:
                result.add(word[-seam:] + word[:-seam] if seam else word)
                return
            for binary, full in TILES:
                if rotated.startswith(binary, i):
                    visit(i + len(binary), word + full)

        visit(0, '')
    return result


def cyclic(word, start, length):
    return ''.join(word[(start + i) % len(word)] for i in range(length))


def check_grammar(check):
    v = (2, 1, 1)
    check.check('DU block vector', matvec(matmul(D, U), v) == (5, 2, 0))
    check.check('DUU block vector', matvec(matmul(matmul(D, U), U), v) == (8, 3, 0))
    prefix = IDENTITY
    for s, expected in enumerate((3, 5, 8)):
        pv = matvec(prefix, v)
        check.check('prefix factor', pv[0] + pv[1] == expected)
        for epsilon in (0, 1):
            factor = expected * F(5, 8) ** s * F(16, 25) ** epsilon
            check.check('uniform boundary factor', factor <= F(25, 8))
        prefix = matmul(prefix, U)
    check.check('mechanical weight identity', F(8, 5) ** 22 * F(125, 128) ** 9 == 25000)
    check.check('full constant', F(25, 8) * F(128, 125) == F(16, 5))

    short_counts = {}
    for length in range(1, 9):
        for bits in product('UD', repeat=length):
            binary = ''.join(bits)
            check.check(
                'direct automaton path count',
                transfer(binary) == len(full_words(binary)),
            )
        if length in (3, 4, 5):
            counts = {}
            for bits in product('UD', repeat=length):
                binary = ''.join(bits)
                d = binary.count('D')
                if (
                    'DD' not in binary
                    and 'UUU' not in binary
                    and 9 * length // 22 <= d <= (length + 1) // 2
                ):
                    counts[binary] = transfer(binary)
            short_counts[length] = counts
    check.check('length-three full language', sum(short_counts[3].values()) == 29)
    check.check('length-four full language', sum(short_counts[4].values()) == 56)
    check.check('length-five full language', sum(short_counts[5].values()) == 104)

    mechanical_skeletons = cyclic_decorations = 0
    for n in range(3, 16):
        for c in range(1, n):
            if gcd(n, c) != 1 or not (9 * n < 22 * c < 11 * n):
                continue
            skeleton = ''.join(
                'D' if (i + 1) * c // n - i * c // n else 'U' for i in range(n)
            )
            words = tile_words(skeleton)
            mechanical_skeletons += 1
            cyclic_decorations += len(words)
            for length in range(1, n + 1):
                groups = {}
                for i in range(n):
                    binary = cyclic(skeleton, i, length)
                    groups.setdefault(binary, set()).update(
                        cyclic(word, i, length) for word in words
                    )
                for binary, contexts in groups.items():
                    check.check(
                        'independent tile parser within direct automaton',
                        contexts <= full_words(binary),
                    )
                    check.check(
                        'individual mechanical decoration bound',
                        (5 * len(contexts)) ** 22 < 16**22 * 25000**length,
                    )
                total = len(set().union(*groups.values()))
                check.check(
                    'uniform complete language bound',
                    (5 * total) ** 22 < (16 * (length + 1)) ** 22 * 25000**length,
                )

    check.check('q upper', 25000 * 5**22 < 8**22)
    check.check('q fifth power', 25000**5 < 10**22)
    check.check('C4 below 101', 25000**2 * 16**11 < 101**11)
    check.check('Legendre tail base', F(27, 2) * 3**9 > F(25, 4) * 192**2)
    check.check('Legendre tail growth', F(784, 225) < 9)
    check.check('length-three CF bridge', F(27, 2) * 3**7 > F(25, 4) * 68**2)
    check.check('length-four CF bridge', F(27, 2) * 3**9 > F(25, 4) * 206**2)
    for n in range(1, 50):
        for c in range(1, n):
            check.check(
                'unimodular period map', gcd(3 * n + 2 * c, 2 * n + c) == gcd(n, c)
            )
