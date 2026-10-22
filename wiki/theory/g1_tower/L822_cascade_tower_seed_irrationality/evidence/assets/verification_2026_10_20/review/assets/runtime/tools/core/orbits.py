"""Functions for orbit iteration and stopping times.

Whether an orbit reaches 1 is the open question, so every unbounded
search here takes a required ``max_steps`` cap and answers ``None``
when the cap is exhausted -- exhaustion is data, not an error.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Optional

from .maps import collatz_t, t_step

__all__ = [
    'orbit',
    'orbit_until',
    'hitting_time',
    'total_stopping_time',
    'stopping_time',
    'coefficient_stopping_time',
    'find_cycle',
]


def orbit(
    n: int,
    k: int,
    *,
    step: Callable[[int], int] = collatz_t,
) -> list[int]:
    """Return the length-``k+1`` orbit prefix ``[n, step(n), ..., step^k(n)]``.

    Examples:
        >>> orbit(7, 4)
        [7, 11, 17, 26, 13]
        >>> from tools.core.maps import collatz_c
        >>> orbit(7, 4, step=collatz_c)
        [7, 22, 11, 34, 17]

    Raises:
        ValueError: If ``k`` is negative.

    """
    # validate the boundary
    if k < 0:
        raise ValueError(f'Orbit length must be non-negative, got {k!r}.')
    # walk k steps from n
    result = [n]
    value = n
    for _ in range(k):
        value = step(value)
        result.append(value)
    # return the orbit prefix
    return result


def orbit_until(
    n: int,
    stop: Callable[[int], bool],
    *,
    step: Callable[[int], int] = collatz_t,
    max_steps: int,
) -> Optional[list[int]]:
    """Return the orbit of ``n`` up to the first value satisfying ``stop``.

    The returned list runs from ``n`` through the first stopping value
    inclusive (``[n]`` when ``n`` itself stops). Returns ``None`` when
    no orbit point within ``max_steps`` steps satisfies ``stop``.

    Examples:
        >>> orbit_until(7, lambda value: value < 7, max_steps=100)
        [7, 11, 17, 26, 13, 20, 10, 5]

    """
    # walk until the stop predicate fires
    result = [n]
    value = n
    for _ in range(max_steps + 1):
        if stop(value):
            return result
        value = step(value)
        result.append(value)
    # report cap exhaustion
    return None


def hitting_time(
    n: int,
    target: int,
    *,
    step: Callable[[int], int] = collatz_t,
    max_steps: int,
) -> Optional[int]:
    """Return the least ``k`` with ``step^k(n) == target``, or ``None`` at the cap.

    ``k = 0`` is allowed: an orbit includes its start.

    Examples:
        >>> hitting_time(7, 1, max_steps=100)
        11

    """
    # walk until the target is hit
    value = n
    for k in range(max_steps + 1):
        if value == target:
            return k
        value = step(value)
    # report cap exhaustion
    return None


def total_stopping_time(
    n: int,
    *,
    step: Callable[[int], int] = collatz_t,
    max_steps: int,
) -> Optional[int]:
    """Return the least ``k`` with ``step^k(n) == 1``, or ``None`` at the cap.

    Step counts are map-relative: 27 reaches 1 in 70 shortcut steps
    but 111 charter steps.

    Examples:
        >>> total_stopping_time(27, max_steps=1000)
        70

    """
    # delegate to the hitting time of 1
    return hitting_time(n, 1, step=step, max_steps=max_steps)


def stopping_time(
    n: int,
    *,
    m: int = 3,
    b: int = 1,
    max_steps: int,
) -> Optional[int]:
    """Return ``sigma(n)``: the least ``k >= 1`` with ``T^k(n) < n``.

    Defined over the (generalized) shortcut map. Returns ``None`` when
    no orbit point within ``max_steps`` steps dips below ``n`` --
    in particular for ``n = 1``, whose orbit never does.

    Examples:
        >>> [stopping_time(n, max_steps=1000) for n in (2, 3, 7, 27)]
        [1, 4, 7, 59]

    Raises:
        ValueError: If ``n`` is not positive.

    """
    # validate the boundary
    if n <= 0:
        raise ValueError(f'Map domain is positive integers, got {n!r}.')
    # walk until the orbit dips below its start
    value = n
    for k in range(1, max_steps + 1):
        value = t_step(value, m=m, b=b)
        if value < n:
            return k
    # report cap exhaustion
    return None


def coefficient_stopping_time(
    n: int,
    *,
    m: int = 3,
    b: int = 1,
    max_steps: int,
) -> Optional[int]:
    """Return ``chi(n)``: the least ``k >= 1`` with ``m^{a(k)} < 2^k``.

    ``a(k)`` counts the odd steps among the first ``k`` shortcut steps
    of ``n``, so ``chi`` is the first time the linear coefficient of
    ``T^k(n) = (m^{a(k)} n + rho_k) / 2^k`` contracts. Terras's
    coefficient stopping time conjecture asserts ``chi(n) == sigma(n)``
    for all ``n > 1``. Returns ``None`` when the coefficient never
    contracts within ``max_steps`` steps.

    Examples:
        >>> [coefficient_stopping_time(n, max_steps=1000) for n in (2, 3, 7)]
        [1, 4, 7]

    Raises:
        ValueError: If ``n`` is not positive.

    """
    # validate the boundary
    if n <= 0:
        raise ValueError(f'Map domain is positive integers, got {n!r}.')
    # walk the orbit, comparing m^a against 2^k exactly
    value = n
    coefficient = 1
    for k in range(1, max_steps + 1):
        if value % 2 == 1:
            coefficient *= m
        value = t_step(value, m=m, b=b)
        if coefficient < (1 << k):
            return k
    # report cap exhaustion
    return None


def find_cycle(
    n: int,
    *,
    step: Callable[[int], int] = collatz_t,
    max_steps: int,
) -> Optional[list[int]]:
    """Return the cycle the orbit of ``n`` falls into, or ``None`` at the cap.

    Walks until a value repeats and returns the cycle as the list of
    its members in orbit order, starting from the first repeated
    value.

    Examples:
        >>> find_cycle(7, max_steps=100)
        [2, 1]
        >>> from tools.core.maps import collatz_c
        >>> find_cycle(7, step=collatz_c, max_steps=200)
        [4, 2, 1]

    """
    # walk the orbit, recording first-visit positions
    seen = {n: 0}
    trajectory = [n]
    value = n
    for _ in range(max_steps):
        value = step(value)
        # close the cycle at the first repeated value
        if value in seen:
            return trajectory[seen[value] :]
        seen[value] = len(trajectory)
        trajectory.append(value)
    # report cap exhaustion
    return None
