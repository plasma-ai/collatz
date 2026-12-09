"""Functions for exact logarithm comparisons.

The package's mathematical primitives use exact integer and rational
arithmetic, and the quantity that keeps appearing in drift and cycle
bounds is ``log2(3)``. Both entry points here decide with integers only:
the sign of ``a + b*log2(3)`` reduces to an integer power comparison,
and ``log2`` enclosures come from directed-rounding repeated squaring
with a guard-bit escalation ladder.
"""

from __future__ import annotations

import fractions
from typing import Optional, Union

__all__ = [
    'sign_log2_form',
    'log2_enclosure',
]

#: guard-bit escalation ladder for enclosure extraction
_GUARD_LADDER = (16, 32, 64, 128, 256, 512, 1024)


def sign_log2_form(
    a: Union[int, fractions.Fraction],
    b: Union[int, fractions.Fraction],
) -> int:
    """Return the exact sign of ``a + b*log2(3)`` for rational ``a``, ``b``.

    Reduces to an integer power comparison: for ``b > 0`` the form is
    positive exactly when ``3^v > 2^u`` where ``u/v = -a/b`` in lowest
    terms. Because ``log2(3)`` is irrational, the form vanishes only
    when ``a == b == 0``.

    Examples:
        >>> sign_log2_form(-8, 5)
        -1
        >>> sign_log2_form(-11, 7)
        1

    """
    # degenerate linear form: the sign of a alone
    if b == 0:
        if a == 0:
            return 0
        return 1 if a > 0 else -1
    # reduce to the threshold t = -a/b with positive denominator
    t = -fractions.Fraction(a) / fractions.Fraction(b)
    u = t.numerator
    v = t.denominator
    # compare log2(3) against u/v via 3^v versus 2^u
    if u <= 0:
        # 3^v >= 3 > 1 >= 2^u, so log2(3) > t always
        greater = True
    else:
        greater = 3**v > (1 << u)
    # positive b keeps the comparison's orientation; negative b flips it
    if b > 0:
        return 1 if greater else -1
    return -1 if greater else 1


def log2_enclosure(
    n: int,
    precision: int,
) -> tuple[fractions.Fraction, fractions.Fraction]:
    """Return exact ``(lo, hi)`` with ``lo <= log2(n) <= hi`` at width ``2^-precision``.

    Extracts ``precision`` binary digits of ``log2(n)`` by
    directed-rounding repeated squaring of an integer mantissa pair,
    escalating guard bits until every digit resolves; the bounds are
    Fractions with denominator ``2^precision``.

    Examples:
        >>> lo, hi = log2_enclosure(3, 20)
        >>> 2**lo.numerator <= 3**lo.denominator  # 2^lo <= 3, so lo <= log2(3)
        True
        >>> 3**hi.denominator <= 2**hi.numerator  # log2(3) <= hi
        True
        >>> hi - lo == fractions.Fraction(1, 2**20)
        True

    Raises:
        ValueError: If ``n`` is not positive or ``precision`` is negative.
        RuntimeError: If the guard-bit ladder is exhausted (never
            observed in practice; a safety valve, not an expected path).

    """
    # validate the boundary
    if n <= 0:
        raise ValueError(f'log2 domain is positive integers, got {n!r}.')
    if precision < 0:
        raise ValueError(f'Precision must be non-negative, got {precision!r}.')
    # escalate guard bits until every digit resolves
    for guard in _GUARD_LADDER:
        digits = _extract_digits(n, precision, guard)
        if digits is not None:
            break
    else:
        raise RuntimeError(
            f'Guard-bit ladder exhausted for log2_enclosure({n}, {precision}).'
        )
    # assemble the bounds around the extracted digits
    e = n.bit_length() - 1
    lo = e + fractions.Fraction(digits, 1 << precision)
    hi = lo + fractions.Fraction(1, 1 << precision)
    # return the enclosure
    return lo, hi


# ------ helper functions


def _extract_digits(n: int, precision: int, guard: int) -> Optional[int]:
    """Extract ``precision`` binary digits of the fractional part of ``log2(n)``.

    Runs the repeated-squaring digit extraction on an integer mantissa
    interval ``[lo, hi] / 2^w`` enclosing ``n / 2^e``, rounding ``lo``
    down and ``hi`` up at every squaring so the true mantissa never
    escapes. Returns ``None`` when the interval straddles a digit
    boundary -- the caller retries with more guard bits.
    """
    # scale the mantissa n / 2^e into [1, 2) at w fractional bits
    e = n.bit_length() - 1
    w = precision + guard
    lo = (n << w) >> e
    if (n << w) % (1 << e) == 0:
        hi = lo
    else:
        hi = lo + 1
    # square out one digit per round, directed-rounding both ends
    digits = 0
    for _ in range(precision):
        lo = (lo * lo) >> w
        hi = -((-hi * hi) >> w)
        digits <<= 1
        # a straddling interval cannot decide this digit
        threshold = 1 << (w + 1)
        if lo >= threshold:
            digits |= 1
            lo >>= 1
            hi = -(-hi >> 1)
        elif hi > threshold:
            return None
    # return the resolved digit block
    return digits
