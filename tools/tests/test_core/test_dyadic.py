"""Test the ``tools.core.dyadic`` module."""

from __future__ import annotations

import fractions

import pytest

from tools.core.dyadic import odd_part, v2, v2_fraction, vp

__all__ = [
    'test_valuations_extract_exact_prime_powers',
    'test_valuations_reject_zero',
    'test_v2_fraction_values_rationals_through_both_sides',
]


@pytest.mark.parametrize(
    argnames=('n', 'expected'),
    argvalues=[
        # odd values carry no factor of 2
        (1, 0),
        (27, 0),
        # exact powers of two
        (2, 1),
        (1024, 10),
        # mixed values and negatives
        (12, 2),
        (-40, 3),
    ],
)
def test_valuations_extract_exact_prime_powers(n: int, expected: int) -> None:
    """Test that ``v2``, ``vp``, and ``odd_part`` factor ``n`` exactly."""
    assert v2(n) == expected
    assert vp(n, 2) == expected
    # the odd part times the extracted power recomposes n
    assert odd_part(n) * 2**expected == n
    assert odd_part(n) % 2 != 0
    # a general base agrees on a 3-adic probe
    assert vp(n * 27, 3) == vp(n, 3) + 3


def test_valuations_reject_zero() -> None:
    """Test that zero is refused everywhere (its valuation is infinite)."""
    with pytest.raises(ValueError):
        v2(0)
    with pytest.raises(ValueError):
        vp(0, 3)
    with pytest.raises(ValueError):
        odd_part(0)
    with pytest.raises(ValueError):
        v2_fraction(fractions.Fraction(0))
    # a valuation base below 2 is refused too
    with pytest.raises(ValueError):
        vp(6, 1)


@pytest.mark.parametrize(
    argnames=('q', 'expected'),
    argvalues=[
        (fractions.Fraction(12, 5), 2),
        (fractions.Fraction(5, 8), -3),
        (fractions.Fraction(3, 7), 0),
        (fractions.Fraction(-4, 6), 1),
    ],
)
def test_v2_fraction_values_rationals_through_both_sides(
    q: fractions.Fraction,
    expected: int,
) -> None:
    """Test that ``v2_fraction`` is the numerator's ``v2`` minus the denominator's."""
    assert v2_fraction(q) == expected
