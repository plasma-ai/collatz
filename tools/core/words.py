"""Functions for parity words and their affine data.

Under the shortcut map, the orbit of ``n`` is determined by its parity
word ``v_i(n) = T^i(n) mod 2``: after ``k`` steps,
``T^k(n) = (m^a n + rho) / 2^k`` where ``a`` counts the odd steps and
``rho`` depends only on the parity prefix. The first ``k`` parities
depend only on ``n mod 2^k`` (Terras), which is what makes
residue-class certificates possible.
"""

from __future__ import annotations

import fractions

from .maps import t_step

__all__ = [
    'parity_word',
    'word_affine',
    'prefix_affine',
    'class_word',
    'realizer',
]


def parity_word(n: int, k: int, *, m: int = 3, b: int = 1) -> tuple[int, ...]:
    """Return the first ``k`` parities of ``n`` under the shortcut map.

    Entry ``i`` is ``T^i(n) mod 2``.

    Examples:
        >>> parity_word(7, 5)
        (1, 1, 1, 0, 1)

    Raises:
        ValueError: If ``n`` is not positive or ``k`` is negative.

    """
    # delegate to the fused prefix computation
    word, _, _ = prefix_affine(n, k, m=m, b=b)
    return word


def word_affine(
    word: tuple[int, ...],
    *,
    m: int = 3,
    b: int = 1,
) -> tuple[int, int]:
    """Return ``(a, rho)`` with ``T^k(n) = (m^a n + rho) / 2^k`` over ``word``.

    ``a`` counts the odd steps in ``word`` (its length is ``k``);
    ``rho`` is accumulated by the recurrence ``rho -> m*rho + b*2^i``
    at each odd step ``i``. The identity holds for every ``n`` whose
    parity word starts with ``word``.

    Examples:
        >>> word_affine((1, 1, 1, 0, 1))
        (4, 73)

    Raises:
        ValueError: If ``word`` has an entry other than 0 or 1.

    """
    # validate the boundary (words are 0/1 sequences)
    for parity in word:
        if parity not in (0, 1):
            raise ValueError(f'Parity words hold only 0 and 1, got {parity!r}.')
    # accumulate the affine coefficients over the word
    a = 0
    rho = 0
    for i, parity in enumerate(word):
        if parity:
            rho = m * rho + b * (1 << i)
            a += 1
    # return the coefficient pair
    return a, rho


def prefix_affine(
    n: int,
    k: int,
    *,
    m: int = 3,
    b: int = 1,
) -> tuple[tuple[int, ...], int, int]:
    """Return ``(word, a, rho)`` for the first ``k`` shortcut steps of ``n``.

    Fuses :func:`parity_word` with :func:`word_affine`, so
    ``T^k(n) = (m^a n + rho) / 2^k`` comes out of one orbit pass.

    Examples:
        >>> prefix_affine(7, 5)
        ((1, 1, 1, 0, 1), 4, 73)

    Raises:
        ValueError: If ``n`` is not positive or ``k`` is negative.

    """
    # validate the boundary
    if n <= 0:
        raise ValueError(f'Map domain is positive integers, got {n!r}.')
    if k < 0:
        raise ValueError(f'Prefix length must be non-negative, got {k!r}.')
    # walk the orbit, accumulating parities and affine coefficients
    word = []
    a = 0
    rho = 0
    value = n
    for i in range(k):
        parity = value % 2
        word.append(parity)
        if parity:
            rho = m * rho + b * (1 << i)
            a += 1
        value = t_step(value, m=m, b=b)
    # return the word with its coefficient pair
    return tuple(word), a, rho


def class_word(residue: int, k: int, *, m: int = 3, b: int = 1) -> tuple[int, ...]:
    """Return the parity word shared by the residue class ``residue mod 2^k``.

    The first ``k`` parities depend only on ``n mod 2^k`` (Terras),
    so the word of any representative is the word of the class; the
    map from classes to length-``k`` words is a bijection.

    Examples:
        >>> class_word(7, 3)
        (1, 1, 1)
        >>> sorted({class_word(r, 2) for r in range(4)})
        [(0, 0), (0, 1), (1, 0), (1, 1)]

    Raises:
        ValueError: If ``k`` is negative.

    """
    # validate the boundary
    if k < 0:
        raise ValueError(f'Class width must be non-negative, got {k!r}.')
    # canonicalize to a positive representative of the class
    representative = (residue % (1 << k)) + (1 << k)
    # return the representative's parity word
    return parity_word(representative, k, m=m, b=b)


def realizer(
    word: tuple[int, ...],
    *,
    m: int = 3,
    b: int = 1,
) -> fractions.Fraction:
    """Return the exact rational fixed point of the affine map over ``word``.

    Solving ``x = (m^a x + rho) / 2^k`` gives
    ``x = rho / (2^k - m^a)`` -- the unique rational whose shortcut
    orbit repeats ``word`` forever. A cycle of the map with parity
    word ``word`` exists exactly when this value is a positive
    integer.

    Examples:
        >>> realizer((1, 0))
        Fraction(1, 1)
        >>> realizer((1, 1, 0, 0))
        Fraction(5, 7)

    Raises:
        ValueError: If ``word`` is empty or ``2^k`` equals ``m^a``.

    """
    # validate the boundary (the empty word has no fixed-point equation)
    if not word:
        raise ValueError('Realizers need a non-empty parity word.')
    # solve the cycle equation
    a, rho = word_affine(word, m=m, b=b)
    denominator = (1 << len(word)) - m**a
    if denominator == 0:
        raise ValueError(f'Degenerate word: 2^{len(word)} equals {m}^{a}.')
    # return the exact fixed point
    return fractions.Fraction(rho, denominator)
