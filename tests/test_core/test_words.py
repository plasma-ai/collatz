"""Test the ``tools.core.words`` module."""

from __future__ import annotations

import fractions

import pytest

from tools.core.orbits import orbit
from tools.core.words import (
    class_word,
    parity_word,
    prefix_affine,
    realizer,
    word_affine,
)

__all__ = [
    'test_prefix_affine_satisfies_the_terras_identity',
    'test_class_words_biject_with_residues',
    'test_realizer_solves_the_cycle_equation',
    'test_realizer_solves_the_cousin_cycle',
    'test_words_reject_malformed_input',
]


@pytest.mark.parametrize(
    argnames='n',
    argvalues=[1, 2, 7, 27, 97, 703],
)
@pytest.mark.parametrize(
    argnames='k',
    argvalues=[0, 1, 8, 20],
)
def test_prefix_affine_satisfies_the_terras_identity(n: int, k: int) -> None:
    """Test that ``T^k(n) == (3^a n + rho) / 2^k`` holds exactly."""
    # compute the affine data alongside the true orbit point
    word, a, rho = prefix_affine(n, k)
    endpoint = orbit(n, k)[-1]
    # verify the identity with exact integer arithmetic
    numerator = 3**a * n + rho
    assert numerator % 2**k == 0, (n, k, word)
    assert numerator // 2**k == endpoint, (n, k, word)
    # the fused pass agrees with its two halves
    assert word == parity_word(n, k)
    assert word_affine(word) == (a, rho)


def test_class_words_biject_with_residues() -> None:
    """Test that residues mod ``2^k`` map one-to-one onto length-``k`` words."""
    # every residue yields a distinct word (Terras's bijection)
    k = 6
    words = {class_word(r, k) for r in range(2**k)}
    word_count = len(words)
    assert word_count == 2**k
    # representatives inherit their class word
    assert class_word(7, 3) == parity_word(7, 3)
    assert class_word(7 + 8 * 12345, 3) == parity_word(7, 3)


def test_realizer_solves_the_cycle_equation() -> None:
    """Test that ``realizer`` returns the exact fixed point of the word's map."""
    # the trivial shortcut cycle 1 -> 2 -> 1 realizes the word (1, 0)
    assert realizer((1, 0)) == 1
    # a non-cycle word realizes a non-integer rational
    assert realizer((1, 1, 0, 0)) == fractions.Fraction(5, 7)
    # the twin map's cycle 5 -> 7 -> 10 -> 5 realizes its word at 5
    assert realizer((1, 1, 0), b=-1) == 5
    # the realizer is a fixed point: applying the affine data returns it
    word = (1, 1, 0, 1, 0)
    a, rho = word_affine(word)
    x = realizer(word)
    assert (3**a * x + rho) / 2 ** len(word) == x


def test_realizer_solves_the_cousin_cycle() -> None:
    """Test that the ``5n+1`` cousin's cycle word through 13 realizes 13."""
    # follow the cousin's shortcut cycle 13 -> 33 -> 83 -> 208 -> 104 -> 52 -> 26
    word = (1, 1, 1, 0, 0, 0, 0)
    assert prefix_affine(13, 7, m=5) == (word, 3, 39)
    assert parity_word(13, 7, m=5) == word
    assert class_word(13, 7, m=5) == word
    assert word_affine(word, m=5) == (3, 39)
    assert realizer(word, m=5) == 13


def test_words_reject_malformed_input() -> None:
    """Test that non-binary words, empty realizers, and bad prefixes raise."""
    with pytest.raises(ValueError):
        word_affine((1, 2, 0))
    with pytest.raises(ValueError):
        realizer(())
    with pytest.raises(ValueError):
        parity_word(0, 3)
    with pytest.raises(ValueError):
        parity_word(7, -1)
    with pytest.raises(ValueError):
        class_word(3, -2)
