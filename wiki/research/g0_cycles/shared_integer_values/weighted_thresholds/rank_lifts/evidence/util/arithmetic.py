"""Exact cyclic rows, residue floors and ordered carry refinements."""

from __future__ import annotations

from collections.abc import Iterable
from itertools import pairwise
from math import gcd


def need(test: bool, message: str) -> None:
    """Keep an exact obligation active even with optimized Python."""
    if not test:
        raise ValueError(message)


def cycle(word: list[int], m: int = 3, c: int = 1) -> tuple[list[int], int]:
    """Return a positive denominator and unreduced integer numerators."""
    need(bool(word) and all(type(e) is int and e > 0 for e in word), 'word domain')
    n, E = 0, 0
    for e in word:
        n = m * n + (1 << E)
        E += e
    D = (1 << E) - m ** len(word)
    values = []
    for e in word:
        values.append(c * n)
        n, rem = divmod(m * n + D, 1 << e)
        need(rem == 0, 'numerator row division')
    need(c * n == values[0], 'cyclic numerator closure')
    if D < 0:
        values, D = [-x for x in values], -D
    return values, D


def ordinary(x: int, K: int, m: int = 3, c: int = 1) -> tuple[list[int], list[int]]:
    """Reconstruct an ordinary odd prefix with its final endpoint."""
    word, values = [], [x]
    for _ in range(K):
        numerator = m * values[-1] + c
        need(numerator > 0 and numerator % 2 == 0, 'ordinary row domain')
        e = (numerator & -numerator).bit_length() - 1
        word.append(e)
        values.append(numerator >> e)
    return word, values


def reduced(n: list[int], D: int) -> tuple[list[int], int]:
    """Cancel the common numerator and denominator gcd."""
    g = gcd(D, *n)
    return [x // g for x in n], D // g


def apply_A(word: list[int], v: list[int], m: int = 3) -> list[int]:
    """Use each selected coordinate in both of its actual incident rows."""
    return [(1 << e) * v[(i + 1) % len(word)] - m * v[i] for i, e in enumerate(word)]


def residues(n: list[int], D: int, M: int) -> list[int]:
    """Return least nonnegative classes at an admissible modulus."""
    inverse = pow(D, -1, M)
    return [x * inverse % M for x in n]


def certificate(
    n: list[int], D: int, M: int, lower: int = 3
) -> tuple[str, int, int] | tuple[str, int, int, int] | None:
    """Return a violated minimum or adjacent floor, or None if all pass."""
    order = sorted(range(len(n)), key=n.__getitem__)
    r = residues(n, D, M)
    i = order[0]
    base = r[i] + M * ((lower - r[i] + M - 1) // M)
    if n[i] < D * base:
        return ('minimum', i, base)
    for i, j in pairwise(order):
        gap = (r[j] - r[i]) % M or M
        if n[j] - n[i] < D * gap:
            return ('gap', i, j, gap)
    return None


def brute_failure(n: list[int], D: int, M: int, lower: int = 3) -> bool:
    """Enumerate every single and ordered-pair floor independently."""
    r = residues(n, D, M)
    for i in range(len(n)):
        single = r[i] + M * ((lower - r[i] + M - 1) // M)
        if n[i] < D * single:
            return True
        for j in range(len(n)):
            if n[i] > n[j] and n[i] - n[j] < D * ((r[i] - r[j]) % M or M):
                return True
    return False


def direct_lift(
    n: list[int], D: int, order: list[int], M: int, lower: int = 3
) -> list[int]:
    """Construct the unique minimal profile from the actual rational classes."""
    r = residues(n, D, M)
    h = [0] * len(n)
    i = order[0]
    h[i] = r[i] + M * ((lower - r[i] + M - 1) // M)
    for i, j in pairwise(order):
        h[j] = h[i] + ((r[j] - r[i]) % M or M)
    return h


def refine(
    word: list[int], order: list[int], k: list[int], p: int, m: int = 3
) -> tuple[list[int], list[int]]:
    """Select the next threshold increments from the exact row residuals."""
    digits = [0] * len(word)
    if p == 2:
        digits = [x % 2 for x in k]
    elif p == m:
        for i, e in enumerate(word):
            digits[(i + 1) % len(word)] = (-pow(2, -e, p) * k[i]) % p
    else:
        raise ValueError('unsupported refinement factor')
    t = [0] * len(word)
    t[order[0]] = digits[order[0]]
    for i, j in pairwise(order):
        t[j] = t[i] + ((digits[j] - digits[i]) % p)
    At = apply_A(word, t, m)
    need(all((a + b) % p == 0 for a, b in zip(k, At)), 'carry division')
    return [(a + b) // p for a, b in zip(k, At)], t


def truncated_residue(word: list[int], i: int, S: int, T: int) -> int:
    """Compute the actual two-sided class from truncated ordinary unit rows."""
    M2, M3 = 1 << S, 3**T
    r2, power, j = 0, 0, 0
    inverse = pow(3, -1, M2)
    factor = inverse
    while power < S:
        r2 = (r2 - (1 << power) * factor) % M2
        power += word[(i + j) % len(word)]
        factor = factor * inverse % M2
        j += 1
    r3, power = 0, 0
    for j in range(1, T + 1):
        power += word[(i - j) % len(word)]
        r3 = (r3 + 3 ** (j - 1) * pow(2, -power, M3)) % M3
    return r2 + M2 * ((r3 - r2) * pow(M2, -1, M3) % M3)


def first_depth(
    n: list[int],
    D: int,
    moduli: Iterable[int],
    lower: int = 3,
    record_only: bool = False,
) -> int | None:
    """Find the first failed floor in a specified increasing modulus list."""
    i = min(range(len(n)), key=n.__getitem__)
    for S, M in enumerate(moduli, start=1):
        if record_only:
            r = n[i] * pow(D, -1, M) % M
            bound = r + M * ((lower - r + M - 1) // M)
            failure = n[i] < D * bound
        else:
            failure = certificate(n, D, M, lower) is not None
        if failure:
            return S
    return None


def ceil_log2_ratio(a: int, b: int) -> int:
    """Compute the ceiling without approximating the positive ratio."""
    need(a > 0 and b > 0, 'positive ratio')
    e = a.bit_length() - b.bit_length()
    while (a <= b << e) if e >= 0 else (a << -e <= b):
        e -= 1
    e += 1
    while (a > b << e) if e >= 0 else (a << -e > b):
        e += 1
    return e
