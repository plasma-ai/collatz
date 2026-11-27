"""Exact local arithmetic for the non-one return probes."""

from __future__ import annotations

from fractions import Fraction as F

from tools import Checker

OFFSETS = (0, 1, 5)


def val(x: F | int) -> int:
    """Dyadic valuation of a nonzero rational."""
    x = F(x)
    if not x:
        raise ValueError('zero has no finite valuation')
    n, d = abs(x.numerator), x.denominator
    return (n & -n).bit_length() - (d & -d).bit_length()


def native(y: F) -> tuple[F, int]:
    """One native 3x+1 step."""
    e = val(3 * y + 1)
    return (3 * y + 1) / 2**e, e


def take(y: F, word: tuple[int, ...], check: Checker) -> F:
    """Follow a prescribed word, checking every actual exponent."""
    for expected in word:
        y, actual = native(y)
        check.check('native prescribed exponent', actual == expected)
    return y


def orbit_to(y: F, goal: F, check: Checker) -> tuple[int, ...]:
    """Reconstruct a finite first-visit word with an explicit failure cap."""
    word: list[int] = []
    for _ in range(1000):
        if y == goal:
            break
        y, e = native(y)
        word.append(e)
    check.check('specified first visit occurs', y == goal)
    return tuple(word)


def rho(word: tuple[int, ...]) -> int:
    """Full affine target numerator."""
    r = a = 0
    for e in word:
        r = 3 * r + 2**a
        a += e
    return r


def source_data(labels: tuple[int, ...]) -> tuple[int, int, int]:
    """Full affine source data in the w coordinate."""
    k = a = d = 0
    for s in labels:
        d = 3 ** (s + 2) * d + 2**a * OFFSETS[s]
        k += s + 2
        a += s + 4
    return k, a, d


def source_word(labels: tuple[int, ...]) -> tuple[int, ...]:
    """The original individual source exponents."""
    return tuple(e for s in labels for e in (1,) * s + (2, 2))


def source_end(w: F, labels: tuple[int, ...]) -> F:
    """Apply the one source composition."""
    k, a, d = source_data(labels)
    return (3**k * w + d) / 2**a


def ordinary(labels: tuple[int, ...]) -> int:
    """Canonical positive integer cylinder, not a closed-source assertion."""
    k, a, d = source_data(labels)
    modulus = 2**a
    return (-d * pow(3**k, -1, modulus)) % modulus + modulus


def decode(n: int, k: int, a: int) -> tuple[int, ...] | None:
    """Decode the unique positive word with numerator n and counts k,a."""
    if k == 0:
        return () if n == a == 0 else None
    if n <= 0 or k < 0 or a < k:
        return None
    out = []
    while k > 1:
        difference = n - 3 ** (k - 1)
        if difference <= 0:
            return None
        e = val(difference)
        if e < 1 or e >= a:
            return None
        out.append(e)
        n = difference >> e
        a -= e
        k -= 1
    return (*out, a) if n == 1 and a >= 1 else None


def internal_row(exponents: tuple[int, ...]) -> tuple[int, F]:
    """Keep the exact forcing through an internal source cut."""
    a = 0
    d = F(0)
    for e in exponents:
        d = 3 * d + 2**a * F(4 - 2**e, 18)
        a += e
    return a, d
