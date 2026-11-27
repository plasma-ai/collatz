"""Exact bounded inverse basins and the isolated offset-2617 control."""

from __future__ import annotations

from collections import deque
from fractions import Fraction
from math import gcd

from tools import Checker

from .block_extraction import cycles_below, data, orbit, require


def bounded_basin(offset: int, source: list[int]) -> set[int]:
    """Compute all bounded inverse ancestors of the literal source cycle."""
    maximum = max(source)
    seen = set(source)
    queue = deque(source)
    while queue:
        y = queue.popleft()
        predecessors = [2 * y]
        if (2 * y - offset) % 3 == 0:
            odd = (2 * y - offset) // 3
            if odd % 2:
                predecessors.append(odd)
        for x in predecessors:
            if 1 <= x <= maximum and x not in seen:
                require(
                    (x // 2 if x % 2 == 0 else (3 * x + offset) // 2) == y,
                    'inverse edge',
                )
                seen.add(x)
                queue.append(x)
    return seen


def path_to_source(offset: int, start: int, source: set[int]) -> list[int]:
    """Replay the bounded ancestor path into the source."""
    path = []
    x = start
    while x not in source:
        path.append(x)
        x = x // 2 if x % 2 == 0 else (3 * x + offset) // 2
        require(len(path) <= max(source), 'finite bounded basin')
    path.append(x)
    return path


def basin_fixture_checks() -> None:
    """Check basin minima and their necessary local restrictions."""
    expected = {
        (5, 19): 3,
        (5, 23): 23,
        (13, 131): 19,
        (55, 209): 33,
        (119, 125): 45,
        (283, 821): 453,
        (71, 3985): 2301,
        (149, 667): 395,
        (991, 6481): 2745,
    }
    fixtures = [
        (5, 19),
        (5, 23),
        (13, 131),
        (55, 209),
        (119, 125),
        (283, 821),
        (71, 3985),
        (149, 667),
        (991, 6481),
    ]
    for offset, start in fixtures:
        source = orbit(offset, start)
        basin = bounded_basin(offset, source)
        minimum = min(basin)
        require(minimum == expected[offset, start], 'exact bounded-basin minimum')
        path_to_source(offset, minimum, set(source))
        require(minimum % 2 == 1, 'basin minimum odd')
        if minimum > offset:
            require(
                (3 * minimum + offset) % 4 == 2,
                'no contracting terminal pair at basin minimum',
            )
        if (2 * minimum - offset) % 3 == 0:
            predecessor = (2 * minimum - offset) // 3
            require(
                predecessor <= 0 or predecessor >= minimum,
                'no smaller positive inverse neighbor',
            )


def isolated_basin_check() -> None:
    """Exhaust the smaller cycles and bounded basin of the offset-2617 witness."""
    s = 2617
    source = [
        10339,
        16817,
        26534,
        13267,
        21209,
        33122,
        16561,
        26150,
        13075,
        20921,
        32690,
        16345,
        25826,
        12913,
        20678,
    ]
    require(orbit(s, source[0]) == source, 'literal full source cycle')
    word = tuple(x & 1 for x in source)
    a, n, q = data(word)
    d = q - a
    require(
        (len(source), sum(word), d, n) == (15, 9, 13085, 51695),
        'source type and numerator',
    )
    require(
        gcd(d, n) == 5 and Fraction(n, d) == Fraction(10339, 2617),
        'unit conductor 2617',
    )
    smaller = cycles_below(s, max(source))
    require(smaller == [[2617, 5234]], 'complete list below source maximum')
    closed = cycles_below(s, max(source) + 1)
    require(closed == [[2617, 5234], source], 'complete list including source')
    basin = bounded_basin(s, source)
    require(basin == set(source), 'no external bounded predecessors')
    require(min(basin) > 3 * s, 'strong basin floor control')


def run_checks(checker: Checker) -> None:
    """Run the complete finite offset-control checks."""
    basin_fixture_checks()
    isolated_basin_check()
    checker.check(
        'complete native-offset basins and the isolated 2617 counterexample', True
    )
