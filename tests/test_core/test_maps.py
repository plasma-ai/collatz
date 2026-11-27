"""Test the ``tools.core.maps`` module."""

from __future__ import annotations

import itertools
from collections.abc import Callable

import pytest

from tools.core.maps import c_step, collatz_c, collatz_t, syr_step, syracuse, t_step

__all__ = [
    'test_canonical_maps_agree_with_their_definitions',
    'test_maps_reject_values_outside_their_domain',
    'test_generalized_steps_cover_the_twin_map',
    'test_generalized_steps_cover_the_5n_plus_1_cousin',
    'test_syr_step_returns_the_odd_part_with_its_valuation',
]


@pytest.mark.parametrize(
    argnames=('n', 'c', 't'),
    argvalues=[
        # the trivial cycle region
        (1, 4, 2),
        (2, 1, 1),
        (4, 2, 2),
        # odd growth
        (3, 10, 5),
        (7, 22, 11),
        (27, 82, 41),
        # even halving
        (10, 5, 5),
        (256, 128, 128),
    ],
)
def test_canonical_maps_agree_with_their_definitions(n: int, c: int, t: int) -> None:
    """Test that ``collatz_c`` and ``collatz_t`` produce the defined values."""
    assert collatz_c(n) == c
    assert collatz_t(n) == t


def test_maps_reject_values_outside_their_domain() -> None:
    """Test that every map raises ``ValueError`` off its domain."""
    # reject non-positive integers on all maps
    for n in (0, -3):
        with pytest.raises(ValueError):
            collatz_c(n)
        with pytest.raises(ValueError):
            collatz_t(n)
        with pytest.raises(ValueError):
            syracuse(n)
    # reject even integers on the odd-to-odd map
    with pytest.raises(ValueError):
        syracuse(6)


def test_generalized_steps_cover_the_twin_map() -> None:
    """Test that ``(m, b) = (3, -1)`` steps compute the ``3n-1`` twin."""
    # follow the twin's known nontrivial cycle 5 -> 7 -> 10 -> 5
    assert c_step(5, m=3, b=-1) == 14
    values = [5, 7, 10, 5]
    for current, following in itertools.pairwise(values):
        stepped = t_step(current, m=3, b=-1)
        assert stepped == following, (current, stepped)


@pytest.mark.parametrize(
    argnames=('step', 'values'),
    argvalues=[
        # the charter step's cycle through 13
        (
            lambda n: c_step(n, m=5),
            [13, 66, 33, 166, 83, 416, 208, 104, 52, 26, 13],
        ),
        # the shortcut step's cycle through 13
        (lambda n: t_step(n, m=5), [13, 33, 83, 208, 104, 52, 26, 13]),
        # the Syracuse step's cycle through 13
        (lambda n: syr_step(n, m=5)[0], [13, 33, 83, 13]),
    ],
    ids=['c_step', 't_step', 'syr_step'],
)
def test_generalized_steps_cover_the_5n_plus_1_cousin(
    step: Callable[[int], int],
    values: list[int],
) -> None:
    """Test that ``m = 5`` steps follow the ``5n+1`` cousin's cycle through 13."""
    for current, following in itertools.pairwise(values):
        stepped = step(current)
        assert stepped == following, (current, stepped)


@pytest.mark.parametrize(
    argnames='n',
    argvalues=[1, 3, 5, 7, 27, 255],
)
def test_syr_step_returns_the_odd_part_with_its_valuation(n: int) -> None:
    """Test that ``syr_step`` splits ``3n+1`` into an odd part and a valuation."""
    value, valuation = syr_step(n)
    # the pieces recompose exactly and the value is odd
    assert value * 2**valuation == 3 * n + 1
    assert value % 2 == 1
    assert syracuse(n) == value
