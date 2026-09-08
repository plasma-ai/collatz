"""Functions for the canonical Collatz step maps.

Three maps appear across the corpus and its literature, and step
counts are never comparable across them, so every function names its
map explicitly:

- the charter map ``C(n) = n/2`` for even ``n``, ``3n+1`` for odd
  ``n`` -- the corpus target theorem quantifies over this map;
- the Terras shortcut map ``T(n) = n/2`` for even ``n``, ``(3n+1)/2``
  for odd ``n`` -- most stopping-time and cycle literature works here;
- the Syracuse odd-to-odd map ``Syr(n) = (3n+1) / 2^{v2(3n+1)}`` for
  odd ``n``.

The generalized steps take the affine parameters ``m`` and ``b``
(``mn+b`` in place of ``3n+1``), covering the ``3n-1`` twin and the
``5n+1`` cousin the corpus evidence sweeps.
"""

from __future__ import annotations

from .dyadic import v2

__all__ = [
    'collatz_c',
    'collatz_t',
    'syracuse',
    'c_step',
    't_step',
    'syr_step',
]


def collatz_c(n: int) -> int:
    """Apply the charter map ``C``: ``n/2`` for even ``n``, ``3n+1`` for odd.

    The trivial positive cycle is ``1 -> 4 -> 2 -> 1`` (length 3).

    Examples:
        >>> [collatz_c(n) for n in (1, 2, 3, 4)]
        [4, 1, 10, 2]

    Raises:
        ValueError: If ``n`` is not positive.

    """
    return c_step(n)


def collatz_t(n: int) -> int:
    """Apply the Terras shortcut map ``T``: ``n/2`` for even, ``(3n+1)/2`` for odd.

    The trivial positive cycle is ``1 -> 2 -> 1`` (length 2).

    Examples:
        >>> [collatz_t(n) for n in (1, 2, 3, 4)]
        [2, 1, 5, 2]

    Raises:
        ValueError: If ``n`` is not positive.

    """
    return t_step(n)


def syracuse(n: int) -> int:
    """Apply the Syracuse odd-to-odd map: the odd part of ``3n+1``.

    The domain is odd positive integers; the value is again odd. The
    trivial cycle is ``1 -> 1`` (length 1).

    Examples:
        >>> [syracuse(n) for n in (1, 3, 5, 7)]
        [1, 5, 1, 11]

    Raises:
        ValueError: If ``n`` is not a positive odd integer.

    """
    # return the odd part, discarding the extracted valuation
    result, _ = syr_step(n)
    return result


def c_step(n: int, *, m: int = 3, b: int = 1) -> int:
    """Apply the generalized charter step: ``n/2`` for even ``n``, ``mn+b`` for odd.

    ``m=3, b=1`` is the charter map ``C``; ``m=3, b=-1`` is its twin.

    Raises:
        ValueError: If ``n`` is not positive.

    """
    # validate the boundary (evidence inputs are arbitrary integers)
    if n <= 0:
        raise ValueError(f'Map domain is positive integers, got {n!r}.')
    # apply the even branch
    if n % 2 == 0:
        return n // 2
    # apply the odd branch
    return m * n + b


def t_step(n: int, *, m: int = 3, b: int = 1) -> int:
    """Apply the generalized shortcut step: ``n/2`` for even, ``(mn+b)/2`` for odd.

    ``m=3, b=1`` is the Terras shortcut map ``T``. For odd ``n`` and
    odd ``m``, ``b`` must be odd so ``mn+b`` is even and the division
    is exact.

    Raises:
        ValueError: If ``n`` is not positive.

    """
    # validate the boundary (evidence inputs are arbitrary integers)
    if n <= 0:
        raise ValueError(f'Map domain is positive integers, got {n!r}.')
    # apply the even branch
    if n % 2 == 0:
        return n // 2
    # apply the odd branch (mn+b is even for odd n, m, b)
    return (m * n + b) // 2


def syr_step(n: int, *, m: int = 3, b: int = 1) -> tuple[int, int]:
    """Apply the generalized Syracuse step, returning ``(odd_value, valuation)``.

    For odd ``n``, computes ``y = mn+b`` and returns the pair
    ``(y / 2^{v2(y)}, v2(y))`` -- the next odd orbit point together
    with the number of halvings it absorbed.

    Examples:
        >>> syr_step(7)
        (11, 1)
        >>> syr_step(5)
        (1, 4)

    Raises:
        ValueError: If ``n`` is not a positive odd integer.

    """
    # validate the boundary (the odd domain is part of the definition)
    if (n <= 0) or (n % 2 == 0):
        raise ValueError(f'Syracuse domain is positive odd integers, got {n!r}.')
    # compute the affine image
    value = m * n + b
    # extract the 2-adic valuation
    valuation = v2(value)
    # return the odd part with its valuation
    return value >> valuation, valuation
