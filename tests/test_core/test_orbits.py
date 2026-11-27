"""Test the ``tools.core.orbits`` module."""

from __future__ import annotations

import pytest

from tools.core.maps import collatz_c
from tools.core.orbits import (
    coefficient_stopping_time,
    find_cycle,
    hitting_time,
    orbit,
    orbit_until,
    stopping_time,
    total_stopping_time,
)

__all__ = [
    'test_orbit_walks_the_chosen_map',
    'test_total_stopping_time_is_map_relative',
    'test_stopping_times_match_known_values',
    'test_coefficient_stopping_time_tracks_sigma_on_small_values',
    'test_stopping_times_follow_the_generalized_map',
    'test_searches_answer_none_at_the_cap',
    'test_searches_take_exactly_max_steps_steps',
    'test_find_cycle_returns_the_trivial_and_twin_cycles',
]


def test_orbit_walks_the_chosen_map() -> None:
    """Test that ``orbit`` and ``orbit_until`` follow the selected step map."""
    # prefix orbits under both canonical maps
    assert orbit(7, 4) == [7, 11, 17, 26, 13]
    assert orbit(7, 4, step=collatz_c) == [7, 22, 11, 34, 17]
    assert orbit(7, 0) == [7]
    # orbit_until stops at the first dip below the start, inclusive
    dip = orbit_until(7, lambda value: value < 7, max_steps=100)
    assert dip == [7, 11, 17, 26, 13, 20, 10, 5]
    # a start that already stops returns the singleton orbit
    assert orbit_until(1, lambda value: value == 1, max_steps=10) == [1]


@pytest.mark.parametrize(
    argnames=('n', 'shortcut_steps', 'charter_steps'),
    argvalues=[
        # the fixed point of the reaching-1 predicate
        (1, 0, 0),
        # a power of two rides the even branch alone
        (16, 4, 4),
        # the classic slow starter
        (27, 70, 111),
    ],
)
def test_total_stopping_time_is_map_relative(
    n: int,
    shortcut_steps: int,
    charter_steps: int,
) -> None:
    """Test that ``total_stopping_time`` counts steps in the named map."""
    assert total_stopping_time(n, max_steps=1000) == shortcut_steps
    assert total_stopping_time(n, step=collatz_c, max_steps=1000) == charter_steps
    # the hitting time of 1 is the same number by definition
    assert hitting_time(n, 1, max_steps=1000) == shortcut_steps


@pytest.mark.parametrize(
    argnames=('n', 'sigma'),
    argvalues=[
        (2, 1),
        (3, 4),
        (7, 7),
        (27, 59),
    ],
)
def test_stopping_times_match_known_values(n: int, sigma: int) -> None:
    """Test that ``stopping_time`` returns the shortcut-map ``sigma(n)``."""
    assert stopping_time(n, max_steps=1000) == sigma
    # the orbit really does stay at or above n before sigma
    prefix = orbit(n, sigma)
    assert all(value >= n for value in prefix[:-1]), prefix
    assert prefix[-1] < n, prefix


def test_coefficient_stopping_time_tracks_sigma_on_small_values() -> None:
    """Test that ``chi(n) == sigma(n)`` over a small verified range.

    Terras's coefficient stopping time conjecture asserts the equality
    for all ``n > 1``; this pins the library's two implementations to
    each other (and the conjecture's truth) on a checked range.
    """
    for n in range(2, 500):
        chi = coefficient_stopping_time(n, max_steps=10_000)
        sigma = stopping_time(n, max_steps=10_000)
        assert chi == sigma, (n, chi, sigma)


def test_stopping_times_follow_the_generalized_map() -> None:
    """Test that ``sigma`` and ``chi`` follow the ``5n+1`` cousin when ``m = 5``."""
    # 3 -> 8 -> 4 -> 2 dips below 3 at step 3 (the 3n+1 map needs 4)
    assert stopping_time(3, m=5, max_steps=100) == 3
    assert coefficient_stopping_time(3, m=5, max_steps=100) == 3


def test_searches_answer_none_at_the_cap() -> None:
    """Test that exhausted caps answer ``None`` rather than raising."""
    # 1 never dips below itself, so sigma(1) exhausts any cap
    assert stopping_time(1, max_steps=100) is None
    # 27 needs 70 shortcut steps, so a tight cap exhausts
    assert total_stopping_time(27, max_steps=10) is None
    assert hitting_time(27, 31, max_steps=1) is None
    assert orbit_until(27, lambda value: value == 9232, max_steps=3) is None
    assert find_cycle(27, max_steps=5) is None


def test_searches_take_exactly_max_steps_steps() -> None:
    """Test that a hit at step ``max_steps`` counts and one a step later does not."""
    # 27 dips below itself at shortcut step 59 and reaches 1 at step 70
    assert stopping_time(27, max_steps=59) == 59
    assert stopping_time(27, max_steps=58) is None
    assert coefficient_stopping_time(27, max_steps=59) == 59
    assert coefficient_stopping_time(27, max_steps=58) is None
    assert total_stopping_time(27, max_steps=70) == 70
    assert total_stopping_time(27, max_steps=69) is None
    assert hitting_time(27, 1, max_steps=70) == 70
    assert hitting_time(27, 1, max_steps=69) is None
    assert orbit_until(27, lambda value: value == 1, max_steps=70) == orbit(27, 70)
    assert orbit_until(27, lambda value: value == 1, max_steps=69) is None
    # 7 reaches 1 at step 11 and repeats 2 at step 12
    assert find_cycle(7, max_steps=12) == [2, 1]
    assert find_cycle(7, max_steps=11) is None


def test_find_cycle_returns_the_trivial_and_twin_cycles() -> None:
    """Test that ``find_cycle`` lands on the known cycles of each map."""
    # the canonical maps fall into their trivial cycles
    assert find_cycle(7, max_steps=100) == [2, 1]
    assert find_cycle(7, step=collatz_c, max_steps=200) == [4, 2, 1]
    # the 3n-1 twin has a genuine nontrivial cycle through 5
    twin = lambda n: (3 * n - 1) // 2 if n % 2 else n // 2
    assert find_cycle(5, step=twin, max_steps=100) == [5, 7, 10]
