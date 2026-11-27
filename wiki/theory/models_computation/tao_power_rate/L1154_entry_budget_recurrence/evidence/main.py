#!/usr/bin/env python3
"""Compare two exact organizations of the relaxed entry-budget maximum.

Full mode: 8 frequencies at each of levels 4,5,6,8,10,12, penalties 0,1,4,
height 4n, epsilon=1/128. Quick mode uses levels 6,8 and all penalties.
The recursive solver uses conductor deletion and v2; the independent solver
scans black runs at the original frequency and processes columns backwards.
Only this finite recurrence comparison is checked, not existence of a uniform
potential. Integer arithmetic; expected runtime a few seconds.
"""

from __future__ import annotations

import random
import sys
from collections.abc import Callable
from functools import lru_cache

from tools import Checker, evidence_parser

EPS_DEN = 128


def centered(value: int, modulus: int) -> int:
    """Return the centered residue for an odd modulus."""
    value %= modulus
    return value - modulus if 2 * value > modulus else value


def recursive_solver(penalty: int) -> Callable[[int, int, int], int]:
    """Build a memoized solver using conductor deletion."""

    @lru_cache(None)
    def solve(n: int, xi: int, height: int) -> int:
        if n < 2 or height < 1:
            return 0
        answer = 0
        for column in range(1, n // 2 + 1):
            modulus = 3 ** (n - 2 * column + 2)
            residue = xi % modulus
            for entry in range(1, height + 1):
                numerator = centered(residue, modulus)
                if EPS_DEN * abs(numerator) <= modulus:
                    if not numerator:
                        raise ValueError('primitive frequency required')
                    magnitude = abs(numerator)
                    depth = (magnitude & -magnitude).bit_length() - 1
                    top = entry + depth
                    if top <= height:
                        newlevel = n - 2 * column
                        newmodulus = 3**newlevel
                        odd = numerator // 2**depth
                        eta = (
                            (odd * pow(2, -1, newmodulus) % newmodulus)
                            if newlevel
                            else 0
                        )
                        answer = max(
                            answer,
                            depth - penalty + solve(newlevel, eta, height - top),
                        )
                residue = (residue + (modulus if residue & 1 else 0)) // 2
        return answer

    return solve


def column_solver(n: int, xi: int, height: int, penalty: int) -> int:
    """Optimize original-frequency black runs by backwards column scanning."""
    suffix = [0] * (height + 2)
    for column in range(n // 2, 0, -1):
        modulus = 3 ** (n - 2 * column + 2)
        black = [
            EPS_DEN * abs(centered(xi * pow(2, 1 - y, modulus), modulus)) <= modulus
            for y in range(1, height + 2)
        ]
        runs = []
        start = None
        for y in range(1, height + 1):
            if black[y - 1] and start is None:
                start = y
            if start is not None and not black[y]:
                runs.append((start, y))
                start = None
        current = suffix.copy()
        for start, top in runs:
            for entry in range(start, top + 1):
                current[entry] = max(
                    current[entry],
                    top - entry - penalty + suffix[top + 1],
                )
        for y in range(height, 0, -1):
            current[y] = max(current[y], current[y + 1])
        suffix = current
    return suffix[1]


def main() -> int:
    """Run the declared finite checks and report their combined exit status."""
    args = evidence_parser(__doc__).parse_args()
    levels = (6, 8) if args.quick else (4, 5, 6, 8, 10, 12)
    checker = Checker()
    rng = random.Random(43)
    tested = 0
    for penalty in (0, 1, 4):
        solve = recursive_solver(penalty)
        for n in levels:
            modulus = 3**n
            frequencies = {1, modulus - 1, pow(2, 2 * n, modulus)}
            while len(frequencies) < 8:
                xi = rng.randrange(1, modulus)
                if xi % 3:
                    frequencies.add(xi)
            for xi in sorted(frequencies):
                recursive = solve(n, xi, 4 * n)
                columns = column_solver(n, xi, 4 * n, penalty)
                checker.check(
                    f'n={n}, xi={xi}, penalty={penalty}: exact maxima',
                    recursive == columns,
                )
                tested += 1
    checker.check('complete declared domain', tested == len(levels) * 8 * 3)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
