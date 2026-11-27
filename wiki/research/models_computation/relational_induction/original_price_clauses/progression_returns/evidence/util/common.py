"""Exact native arithmetic and fail-closed checks; no convergence premise."""

from tools import Checker

CHECK = Checker(quiet=True)


def require(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ValueError(label)


def step(n, a=3, c=1):
    return (a * n + c) // 2 if n % 2 else n // 2


def end(n, word, a=3, c=1):
    if n <= 0:
        raise ValueError('native start must be a positive integer')
    for letter in word:
        if letter not in 'EO' or (n % 2 == 1) != (letter == 'O'):
            raise ValueError(('invalid native letter', n, letter))
        n = step(n, a, c)
    return n


def affine(word):
    a, c, d = 1, 0, 1
    for letter in word:
        if letter == 'O':
            a, c = 3 * a, 3 * c + d
        elif letter != 'E':
            raise ValueError('unknown letter')
        d *= 2
    return a, c, d


def orbit(n, a=3, c=1):
    values, seen = [], set()
    while n not in seen:
        if n <= 0 or len(values) >= 10000:
            raise ValueError('trajectory ceiling or nonpositive state; no conclusion')
        seen.add(n)
        values.append(n)
        n = step(n, a, c)
    return values


def pword(values, length):
    if not 0 <= length <= len(values):
        raise ValueError('word exceeds computed trajectory')
    return ''.join('O' if n % 2 else 'E' for n in values[:length])


def valuation2(n):
    if n <= 0:
        raise ValueError('positive valuation argument required')
    return (n & -n).bit_length() - 1


def normalize(m):
    r = valuation2(m + 1)
    w = (m + 1) >> r
    center = 3 ** r * w - 1
    require(center > 0 and center % 2 == 0, 'positive even normalized center')
    branch = 'EE' if center % 4 == 0 else 'EO'
    u = center // 4 if branch == 'EE' else (3 * center + 2) // 4
    word = 'O' * r + branch
    require(end(m, word) == u and end(9 * m + 8, word) == 9 * u + 2,
            'native mixed normalization with unchanged originals')
    return {'r': r, 'w': w, 'M': center, 'u': u, 'W': word}
