"""Self-contained exact arithmetic for the paired-return author checks."""

from __future__ import annotations

from fractions import Fraction as Fr

from .extension_support import require

D_S = (0, 1, 5)


def src_counts(labels):
    n = len(labels)
    s = sum(labels)
    return (s + 2 * n, s + 4 * n)


def src_cycle_w(labels):
    D = 0
    E = 0
    K = 0
    for s in labels:
        D = 3 ** (s + 2) * D + D_S[s] * 2**E
        E += s + 4
        K += s + 2
    w = Fr(D, 2**E - 3**K)
    out = []
    start = w
    for s in labels:
        out.append(w)
        w = (3 ** (s + 2) * w + D_S[s]) / 2 ** (s + 4)
    require(w == start, 'w == start')
    return out


def v2q(q):

    def val(n):
        n = abs(n)
        require(n != 0, 'n != 0')
        return (n & -n).bit_length() - 1

    return val(q.numerator) - val(q.denominator)


def rho(word):
    r = 0
    E = 0
    for e in word:
        r = 3 * r + 2**E
        E += e
    return r


def T_word(y, K):
    y = Fr(y)
    word = []
    for _ in range(K):
        require(
            y.numerator % 2 and y.denominator % 2,
            'y.numerator % 2 and y.denominator % 2',
        )
        z = 3 * y + 1
        if z == 0:
            return (None, word)
        e = v2q(z)
        require(e >= 1, 'e >= 1')
        word.append(e)
        y = z / 2**e
    return (y, word)


def primitive(word):
    n = len(word)
    for d in range(1, n + 1):
        if n % d == 0 and word[:d] * (n // d) == word:
            return word[:d]
    raise AssertionError('unreachable')
