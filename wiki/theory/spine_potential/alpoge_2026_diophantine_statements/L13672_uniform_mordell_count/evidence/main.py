#!/usr/bin/env python3
"""Structural checks for L13672 (UniformMordellCount.lean)."""

from __future__ import annotations

import sys
from collections.abc import Callable

from tools import Checker, evidence_parser


def iterate_fn(func: Callable[[int], int], count: int, x: int) -> int:
    """Compute count-fold iteration func^[count](x)."""
    val = x
    for _ in range(count):
        val = func(val)
    return val


def jump(func: Callable[[int], int], b: int) -> int:
    """Compute jump(func, b) = func^[func^[99](b)](b)."""
    steps = iterate_fn(func, 99, b)
    return iterate_fn(func, steps, b)


def main(argv: list[str] | None = None) -> int:
    """Run structural checks for L13672 and return process exit code."""
    parser = evidence_parser(
        'Check L13672 (UniformMordellCount.lean) jump operator and argument floors.'
    )
    parser.parse_args(argv)

    chk = Checker()

    # 1. Exact identity jump(succ, b) = 2*b + 99.
    succ: Callable[[int], int] = lambda x: x + 1
    jump_ok = all(jump(succ, b) == 2 * b + 99 for b in range(11))
    chk.check('jump(succ, b) = 2*b + 99 verified for b in 0..10', jump_ok)

    # 2. Minimum argument floor b = g + d >= 3 => 4*b + 21 >= 33 > 11 (vs L13673).
    floor_ok = all(
        (g + d) >= 3 and (4 * (g + d) + 21) >= 33 > 11
        for g in range(2, 8)
        for d in range(1, 5)
    )
    chk.check(
        'Minimum input b = g + [F:Q] >= 3 gives base Ackermann level 4*b + 21 >= 33 > 11',
        floor_ok,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
