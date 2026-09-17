#!/usr/bin/env python3
"""Deterministic exact-arithmetic checks for the coset_is_full_mod9_fiber lead.

The lead's counting proof carries its universal quantifiers; this program
checks exact finite shadows on a declared grid, independently of the parent
claim's evidence program: representatives come from the closed form
``2^{-1} = (3^n+1)/2`` and a multiplicative walk by
``8^{-1} = ((3^n+1)/2)^3`` modulo ``3^n``, with no modular-inverse builtin,
and window minima come from block decomposition, not a rolling queue.

* EQUALITY: the walk closes exactly at ``P_n = 2*3^(n-2)`` and never earlier,
  each value is visited once, and the value set equals
  ``S_n = {r : 1 <= r < 3^n, r == 4 or 5 (mod 9)}`` as a set, so ``C_n = S_n``
  on the grid;
* ORDER STATISTICS: the sorted period values match
  ``9*floor((j-1)/2) + 4 + ((j-1) mod 2)`` at every rank ``j``;
* COUNTING: ``#{k in [0,P_n) : M_n(k) <= X} = floor((X+5)/9) + floor((X+4)/9)``,
  exhaustively in ``X`` for ``n <= 8`` and at 61 deterministic points per
  larger conductor, always including ``X = 3^n - 1``;
* POSITIONS: the value 5 sits at ``k = 0,4,10,46,154,154,640,3556`` for
  ``n = 2..9`` -- the fence's pinned witness that positions move with ``n``;
* BEST WINDOW: the exact table ``B(n,L)``, the maximum over cyclic windows of
  length ``L`` of the window minimum of ``M_n``, for
  ``L = max(1, P_n // 3^j)`` and ``j = 0..4``, matches the pinned integers,
  with ``B(n, P_n) = 4`` at every conductor.

``--quick`` runs conductors ``n = 2..9`` (best-window rows ``n = 4..9``); the
default full run widens to ``n = 2..13`` (best-window rows ``n = 4..13``).
All arithmetic is exact Python integer arithmetic.  There is no RNG and there
are no Python ``assert`` statements.
"""

from __future__ import annotations

import sys
import time
from bisect import bisect_right
from collections.abc import Callable, Sequence
from functools import cache

from tools import Checker, evidence_parser


class Requirements:
    """Count substantive checks and raise on the first discrepancy."""

    def __init__(self) -> None:
        self.count = 0

    def require(self, condition: bool, message: object = "") -> None:
        """Record one check without depending on Python optimization flags."""

        if not condition:
            raise AssertionError(message)
        self.count += 1


CHECKS = Requirements()

POSITION_OF_FIVE = {2: 0, 3: 4, 4: 10, 5: 46, 6: 154, 7: 154, 8: 640, 9: 3556}

BEST_WINDOW_TABLE: dict[int, tuple[tuple[int, int], ...]] = {
    4: ((18, 4), (6, 50), (2, 59), (1, 77), (1, 77)),
    5: ((54, 4), (18, 22), (6, 140), (2, 212), (1, 239)),
    6: ((162, 4), (54, 58), (18, 166), (6, 545), (2, 697)),
    7: ((486, 4), (162, 22), (54, 122), (18, 508), (6, 1606)),
    8: ((1458, 4), (486, 23), (162, 193), (54, 679), (18, 1940)),
    9: ((4374, 4), (1458, 76), (486, 221), (162, 742), (54, 2876)),
    10: ((13122, 4), (4374, 86), (1458, 148), (486, 490), (162, 2578)),
    11: ((39366, 4), (13122, 49), (4374, 122), (1458, 941), (486, 3325)),
    12: ((118098, 4), (39366, 23), (13122, 337), (4374, 994), (1458, 3803)),
    13: ((354294, 4), (118098, 49), (39366, 265), (13122, 1058), (4374, 2164)),
}


def period(n: int) -> int:
    """Return the order ``P_n`` of 8 modulo ``3^n`` proved by the claim."""

    if n < 2:
        raise ValueError(("outside L561 domain", n))
    return 2 * 3 ** (n - 2)


@cache
def period_walk(n: int) -> tuple[int, ...]:
    """Return ``(M_n(0), ..., M_n(P_n - 1))`` by a closed-form walk.

    The start ``(3^n + 1) / 2`` and step ``((3^n + 1) / 2)^3`` are certified
    as the inverses of 2 and 8 by direct multiplication, and the first return
    to the start certifies the exact period.
    """

    modulus = 3**n
    start = (modulus + 1) // 2
    step = start * start % modulus * start % modulus
    CHECKS.require(2 * start % modulus == 1, ("closed-form inverse of 2", n))
    CHECKS.require(8 * step % modulus == 1, ("closed-form inverse of 8", n))
    values = []
    value = start
    for k in range(period(n)):
        CHECKS.require(k == 0 or value != start, ("period closed early", n, k))
        CHECKS.require(value % 3 != 0, ("nonunit representative", n, k, value))
        values.append(value)
        value = value * step % modulus
    CHECKS.require(value == start, ("period did not close", n, value))
    return tuple(values)


def fibre(n: int) -> set[int]:
    """Return ``S_n``, the full ``{4,5}`` fiber modulo 9 below ``3^n``."""

    modulus = 3**n
    return set(range(4, modulus, 9)) | set(range(5, modulus, 9))


def rank_value(j: int) -> int:
    """Return the lead's conductor-free ``j``-th smallest period value."""

    return 9 * ((j - 1) // 2) + 4 + ((j - 1) % 2)


def best_window_floor(values: Sequence[int], window: int) -> int:
    """Return ``max`` over cyclic windows of the window minimum.

    Uses block decomposition: the extended array splits into blocks of the
    window length, and each window minimum is the minimum of one block
    suffix and one block prefix.
    """

    count = len(values)
    if not 1 <= window <= count:
        raise ValueError(("window outside period", window, count))
    extended = list(values) + list(values[: window - 1])
    total = len(extended)
    prefix = [0] * total
    for index, value in enumerate(extended):
        prefix[index] = value if index % window == 0 else min(prefix[index - 1], value)
    suffix = [0] * total
    for index in range(total - 1, -1, -1):
        value = extended[index]
        if index == total - 1 or (index + 1) % window == 0:
            suffix[index] = value
        else:
            suffix[index] = min(suffix[index + 1], value)
    best = 0
    for begin in range(count):
        window_minimum = min(suffix[begin], prefix[begin + window - 1])
        if window_minimum > best:
            best = window_minimum
    return best


def check_equality(n_values: Sequence[int]) -> str:
    """Check ``C_n = S_n`` as sets, with every value visited exactly once."""

    for n in n_values:
        values = period_walk(n)
        CHECKS.require(len(set(values)) == period(n), ("value revisited", n))
        CHECKS.require(set(values) == fibre(n), ("coset differs from fiber", n))
        CHECKS.require(len(fibre(n)) == period(n), ("fiber size", n))
    return f"n={n_values[0]}..{n_values[-1]}; C_n == S_n as sets, single visits"


def check_order_statistics(n_values: Sequence[int]) -> str:
    """Check the conductor-free closed form at every rank."""

    ranks = 0
    for n in n_values:
        for j, value in enumerate(sorted(period_walk(n)), start=1):
            CHECKS.require(value == rank_value(j), ("rank mismatch", n, j, value))
            ranks += 1
    return f"n={n_values[0]}..{n_values[-1]}; {ranks} ranks match the closed form"


def counting_grid(n: int) -> Sequence[int]:
    """Return the declared deterministic ``X`` grid for one conductor."""

    modulus = 3**n
    if n <= 8:
        return range(modulus)
    grid = tuple(index * (modulus - 1) // 60 for index in range(61))
    CHECKS.require(len(set(grid)) == 61, ("duplicate grid point", n))
    CHECKS.require(grid[0] == 0 and grid[-1] == modulus - 1, ("grid endpoints", n))
    return grid


def check_counting(n_values: Sequence[int]) -> str:
    """Check the counting identity on the declared ``X`` grid."""

    tested = 0
    for n in n_values:
        ordered = sorted(period_walk(n))
        for x in counting_grid(n):
            observed = bisect_right(ordered, x)
            CHECKS.require(
                observed == (x + 5) // 9 + (x + 4) // 9,
                ("counting identity", n, x, observed),
            )
            tested += 1
        CHECKS.require(
            bisect_right(ordered, 3**n - 1) == period(n), ("full-range count", n)
        )
    return f"n={n_values[0]}..{n_values[-1]}; {tested} counting points"


def check_positions(n_values: Sequence[int]) -> str:
    """Check the fence's pinned positions of the value 5."""

    pinned = [n for n in n_values if n in POSITION_OF_FIVE]
    for n in pinned:
        positions = [k for k, value in enumerate(period_walk(n)) if value == 5]
        CHECKS.require(
            positions == [POSITION_OF_FIVE[n]], ("position of 5", n, positions)
        )
    return f"n={pinned[0]}..{pinned[-1]}; positions {POSITION_OF_FIVE}"


def check_best_window(n_values: Sequence[int]) -> str:
    """Recompute the probe's exact ``B(n,L)`` table and compare it pinned."""

    rows = 0
    for n in n_values:
        if n not in BEST_WINDOW_TABLE:
            continue
        values = period_walk(n)
        CHECKS.require(
            BEST_WINDOW_TABLE[n][0] == (period(n), 4), ("full-period row", n)
        )
        for j, (expected_window, expected_best) in enumerate(BEST_WINDOW_TABLE[n]):
            window = max(1, period(n) // 3**j)
            CHECKS.require(
                window == expected_window, ("window length", n, j, window)
            )
            best = best_window_floor(values, window)
            CHECKS.require(
                best == expected_best, ("best-window floor", n, window, best)
            )
            rows += 1
    checked = [n for n in n_values if n in BEST_WINDOW_TABLE]
    return f"n={checked[0]}..{checked[-1]}; {rows} pinned rows; B(n, P_n)=4 throughout"


def record(checker: Checker, name: str, function: Callable[[], str]) -> None:
    """Run one leg and report its verdict through ``Checker``."""

    try:
        detail = function()
    except AssertionError as error:
        checker.check(name, False, repr(error))
    else:
        checker.check(name, True)
        print(f"    {detail}")


def main() -> None:
    """Run the selected bounded exact-arithmetic suite."""

    args = evidence_parser(__doc__).parse_args()
    n_values = tuple(range(2, 10 if args.quick else 14))
    started = time.monotonic()
    checker = Checker()

    record(checker, "equality C_n == S_n", lambda: check_equality(n_values))
    record(
        checker,
        "conductor-free order statistics",
        lambda: check_order_statistics(n_values),
    )
    record(checker, "counting identity", lambda: check_counting(n_values))
    record(checker, "pinned positions of 5", lambda: check_positions(n_values))
    record(checker, "exact best-window table", lambda: check_best_window(n_values))

    elapsed = time.monotonic() - started
    mode = "quick" if args.quick else "full"
    print(
        f"coset_is_full_mod9_fiber finite checks completed in {elapsed:.3f}s; "
        f"{CHECKS.count} substantive checks; mode={mode}"
    )
    sys.exit(checker.finish())


if __name__ == "__main__":
    main()
