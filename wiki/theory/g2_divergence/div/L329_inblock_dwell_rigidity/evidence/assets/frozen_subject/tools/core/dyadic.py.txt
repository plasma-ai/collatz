"""Functions for p-adic valuations and odd parts."""

from __future__ import annotations

import fractions

__all__ = [
    'v2',
    'vp',
    'odd_part',
    'v2_fraction',
]


def v2(n: int) -> int:
    """Return the 2-adic valuation of ``n``: the exponent of 2 in ``n``.

    Negative integers are valued through their absolute value.

    Examples:
        >>> [v2(n) for n in (1, 2, 12, -40)]
        [0, 1, 2, 3]

    Raises:
        ValueError: If ``n`` is zero (the valuation is infinite).

    """
    # validate the boundary (v2(0) is infinite)
    if n == 0:
        raise ValueError('v2(0) is undefined (the valuation is infinite).')
    # count trailing zero bits via the isolated lowest set bit
    return (n & -n).bit_length() - 1


def vp(n: int, p: int) -> int:
    """Return the p-adic valuation of ``n``: the exponent of ``p`` in ``n``.

    Negative integers are valued through their absolute value.

    Examples:
        >>> vp(54, 3)
        3

    Raises:
        ValueError: If ``n`` is zero or ``p`` is less than 2.

    """
    # validate the boundary
    if n == 0:
        raise ValueError('vp(0, p) is undefined (the valuation is infinite).')
    if p < 2:
        raise ValueError(f'Valuation base must be at least 2, got {p!r}.')
    # divide out factors of p
    n = abs(n)
    result = 0
    while n % p == 0:
        n //= p
        result += 1
    # return the extracted exponent
    return result


def odd_part(n: int) -> int:
    """Return the odd part of ``n``: ``n / 2^{v2(n)}``.

    Examples:
        >>> [odd_part(n) for n in (1, 12, 40)]
        [1, 3, 5]

    Raises:
        ValueError: If ``n`` is zero.

    """
    # shift out the 2-adic valuation
    return n >> v2(n)


def v2_fraction(q: fractions.Fraction) -> int:
    """Return the 2-adic valuation of a nonzero rational: ``v2(num) - v2(den)``.

    Examples:
        >>> import fractions
        >>> v2_fraction(fractions.Fraction(12, 5))
        2
        >>> v2_fraction(fractions.Fraction(5, 8))
        -3

    Raises:
        ValueError: If ``q`` is zero.

    """
    # validate the boundary (v2(0) is infinite)
    if q == 0:
        raise ValueError('v2(0) is undefined (the valuation is infinite).')
    # value the numerator against the denominator
    return v2(q.numerator) - v2(q.denominator)
