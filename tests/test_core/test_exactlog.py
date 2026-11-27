"""Test the ``tools.core.exactlog`` module."""

from __future__ import annotations

import fractions

import pytest

import tools.core.exactlog
from tools.core.exactlog import log2_enclosure, sign_log2_form

__all__ = [
    'test_sign_log2_form_decides_convergents_exactly',
    'test_log2_enclosure_bounds_the_true_value_at_width',
    'test_log2_enclosure_nests_as_precision_grows',
    'test_log2_enclosure_stays_certified_when_digits_straddle',
    'test_exactlog_rejects_bad_input',
]


@pytest.mark.parametrize(
    argnames=('a', 'b', 'expected'),
    argvalues=[
        # continued-fraction convergents of log2(3), razor thin on both sides
        (-2, 1, -1),
        (-8, 5, -1),
        (-19, 12, 1),
        (-65, 41, -1),
        (-84, 53, 1),
        (-485, 306, -1),
        # rational coefficients and degenerate forms
        (fractions.Fraction(-19, 12), 1, 1),
        (0, 0, 0),
        (-3, 0, -1),
        (7, 0, 1),
        # a negative b flips the comparison
        (19, -12, -1),
        (8, -5, 1),
        # thresholds -a/b at most 0, where log2(3) always exceeds them
        (0, 1, 1),
        (1, 1, 1),
        (-1, -1, -1),
    ],
    ids=[
        'conv_2_1',
        'conv_8_5',
        'conv_19_12',
        'conv_65_41',
        'conv_84_53',
        'conv_485_306',
        'fraction_a',
        'zero_form',
        'negative_a',
        'positive_a',
        'flip_neg',
        'flip_pos',
        'zero_threshold',
        'negative_threshold',
        'negative_threshold_flip',
    ],
)
def test_sign_log2_form_decides_convergents_exactly(
    a: object,
    b: object,
    expected: int,
) -> None:
    """Test that ``sign_log2_form`` decides ``a + b*log2(3)`` at convergents.

    Convergents of the continued fraction of ``log2(3)`` are the
    hardest cases -- any float shortcut misdecides one of them
    eventually, so they pin the integer-only reduction.
    """
    assert sign_log2_form(a, b) == expected  # type: ignore[arg-type]


@pytest.mark.parametrize(
    argnames=('n', 'precision'),
    argvalues=[
        (3, 0),
        (3, 16),
        (5, 12),
        (12345, 14),
        # exact powers of two sit on the enclosure's lower bound
        (1, 10),
        (1024, 16),
    ],
)
def test_log2_enclosure_bounds_the_true_value_at_width(
    n: int,
    precision: int,
) -> None:
    """Test that ``log2_enclosure`` brackets ``log2(n)`` at the stated width.

    Containment is verified with exact integer power comparisons
    (``lo <= log2(n)`` exactly when ``2^p <= n^q`` for ``lo = p/q``),
    which is why the parametrized precisions stay small enough for the
    powers to be computable.
    """
    lo, hi = log2_enclosure(n, precision)
    # verify containment with exact integer power comparisons
    lower_holds = 2**lo.numerator <= n**lo.denominator
    assert lower_holds, (n, precision, lo)
    upper_holds = n**hi.denominator <= 2**hi.numerator
    assert upper_holds, (n, precision, hi)
    # the width is exactly one unit in the last place
    width = hi - lo
    assert width == fractions.Fraction(1, 2**precision)


def test_log2_enclosure_nests_as_precision_grows() -> None:
    """Test that a higher-precision enclosure sits inside a lower-precision one."""
    outer_lo, outer_hi = log2_enclosure(3, 16)
    inner_lo, inner_hi = log2_enclosure(3, 512)
    assert outer_lo <= inner_lo < inner_hi <= outer_hi


def test_log2_enclosure_stays_certified_when_digits_straddle(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test that enclosures stay certified when digit extraction straddles.

    A ladder starting at one guard bit makes extraction intervals straddle
    digit boundaries often, so the escalation path must run and every
    enclosure must still contain the true value.
    """
    # start the ladder low enough that straddles occur
    monkeypatch.setattr(
        tools.core.exactlog, '_GUARD_LADDER', (1, 2, 4, 8, 16, 32, 64, 128)
    )
    for n in range(2, 34):
        for precision in (10, 12):
            lo, hi = log2_enclosure(n, precision)
            # verify containment with exact integer power comparisons
            assert 2**lo.numerator <= n**lo.denominator, (n, precision, lo)
            assert n**hi.denominator <= 2**hi.numerator, (n, precision, hi)


def test_exactlog_rejects_bad_input() -> None:
    """Test that non-positive arguments and negative precision raise."""
    with pytest.raises(ValueError):
        log2_enclosure(0, 10)
    with pytest.raises(ValueError):
        log2_enclosure(-3, 10)
    with pytest.raises(ValueError):
        log2_enclosure(3, -1)
