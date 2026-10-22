"""L791 finite rank/divisibility controls, standard library and tools only.

Run from repository root: uv run --no-sync python <this path>.
Default: both specified first-pair windows, zero-run windows of sides
1..9, and completed parity windows in 32 deterministic length-80 binary
streams on rows 0..12, columns [16,48). --quick uses 4 streams, rows
0..8, columns [16,32), retaining all specified windows. Rank is computed
over F_2; integer determinants use checked fraction-free elimination.
The universal field theorem is proved in _proof.md, not inferred from
these samples. No files written. Expected full runtime: a few seconds.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path
from random import Random
from time import perf_counter

from tools import Checker, evidence_parser


HELPER = (
    Path(__file__).resolve().parents[2]
    / 'L790_unit_skip_wall_identity/evidence/util/wall.py'
)
SPEC = importlib.util.spec_from_file_location('rank_wall_controls', HELPER)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError('missing declared determinant/rank helper')
WALL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(WALL)


def digits(base: int, modulus: int, length: int) -> list[int]:
    output = []
    for _ in range(length):
        bit = base % 2
        output.append(bit)
        base = (base + modulus * bit) // 2
    return output


def depth(i: int, j: int, side: int) -> int:
    return min(i + 1, side - i, j + 1, side - j)


def inspect_window(
    word: list[int], top: int, left: int, side: int, check_kernel: bool = False
) -> tuple[int, int]:
    """Check the precise hypothesis before any conclusion; return cells/zeros."""
    wall = WALL.DirectWall(word)
    require = WALL.require
    for n in range(left - 1, left + side + 1):
        require(wall.at(top - 1, n) % 2 == 1, 'top unit row fails')
        require(
            wall.at(top, n) % 2 == int(n in (left - 1, left + side)),
            'top zero run or nonzero flank fails',
        )
    for m in range(top - 1, top + side + 1):
        for n in range(left - 1, left + side + 1):
            border = m in (top - 1, top + side) or n in (left - 1, left + side)
            if border:
                require(
                    wall.at(m, n) % 2 == 1,
                    'top-run data did not force its complete frame',
                )
    cells, zeros = 0, 0
    for i in range(side):
        for j in range(side):
            m, n = top + i, left + j
            matrix = WALL.toeplitz(word, m, n)
            rank = WALL.rank_mod2(matrix)
            d = depth(i, j, side)
            require(m + 1 - rank == d, f'rank profile {(top, left, side, i, j)}')
            exact = wall.at(m, n)
            require(exact % 2 == 0, 'top run did not force the zero interior')
            require(exact % (1 << d) == 0, 'integer divisibility failed')
            for q in (1, 2, 3, 8):
                if d >= q:
                    require(exact % (1 << q) == 0, 'deep interior not zero modulo 2^q')
            if check_kernel and m <= 7:
                count = sum(
                    all(
                        sum(row[h] * ((v >> h) & 1) for h in range(m + 1)) % 2 == 0
                        for row in matrix
                    )
                    for v in range(1 << (m + 1))
                )
                require(count == 1 << d, 'enumerated kernel size differs from rank')
            cells += 1
            zeros += int(exact == 0)
    return cells, zeros


def completed_windows(
    word: list[int], height: int, low: int, high: int
) -> list[tuple[int, int, int]]:
    """Select only fully witnessed squares with a full nonzero border."""
    parity = {}
    for m in range(height + 1):
        for n in range(low, high):
            matrix = WALL.toeplitz(word, m, n)
            parity[m, n] = int(WALL.rank_mod2(matrix) == m + 1)
    unseen = {point for point, value in parity.items() if value == 0}
    result = []
    while unseen:
        initial = min(unseen)
        unseen.remove(initial)
        todo, component = [initial], {initial}
        while todo:
            m, n = todo.pop()
            for neighbor in ((m - 1, n), (m + 1, n), (m, n - 1), (m, n + 1)):
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    component.add(neighbor)
                    todo.append(neighbor)
        top, bottom = min(m for m, _ in component), max(m for m, _ in component)
        left, right = min(n for _, n in component), max(n for _, n in component)
        side = bottom - top + 1
        if left == low or right == high - 1 or bottom == height:
            continue
        if right - left + 1 != side or len(component) != side * side:
            continue  # The theorem asserts no global shape classification.

        def at(m, n):
            return 1 if m == -1 else parity[m, n]

        border = [
            (m, n)
            for m in range(top - 1, bottom + 2)
            for n in range(left - 1, right + 2)
            if m in (top - 1, bottom + 1) or n in (left - 1, right + 1)
        ]
        if all(at(m, n) for m, n in border):
            result.append((top, left, side))
    return sorted(result)


def top_run_windows(
    word: list[int], height: int, low: int, high: int
) -> list[tuple[int, int, int]]:
    """Select from the top run and flanks only, never testing the lower frame."""
    wall = WALL.DirectWall(word)
    result = []
    for top in range(height):
        left = low + 1
        while left < high - 1:
            if wall.at(top, left) % 2 or wall.at(top, left - 1) % 2 == 0:
                left += 1
                continue
            end = left
            while end < high and wall.at(top, end) % 2 == 0:
                end += 1
            side = end - left
            if (
                end < high
                and top + side <= height
                and all(wall.at(top - 1, n) % 2 for n in range(left - 1, end + 1))
            ):
                result.append((top, left, side))
            left = end + 1
    return sorted(result)


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checks = Checker()
    started = perf_counter()
    try:
        total = zeros = 0
        for base, top, left, side in ((2201, 5, 76, 3), (4952, 4, 75, 5)):
            cells, exact_zeros = inspect_window(
                digits(base, 7153, 128), top, left, side, True
            )
            total += cells
            zeros += exact_zeros
        checks.check(
            'first-pair 3x3 and 5x5 parity windows: every rank and divisibility',
            total == 34,
        )
        checks.check(
            'controls include exact zeros as well as even nonzeros', 0 < zeros < total
        )
        for side in range(1, 10):
            word = [1] * 80
            word[24 : 24 + side] = [0] * side
            inspect_window(word, 0, 24, side, True)
        checks.check(
            'row-zero windows, every side 1..9 and kernel enumeration through size 8',
            True,
        )
        seed_count, height, low, high = (
            (4, 8, 16, 32) if args.quick else (32, 12, 16, 48)
        )
        found, cells = 0, 0
        side_counts = {}
        for seed in range(seed_count):
            rng = Random(seed)
            word = [rng.randrange(2) for _ in range(80)]
            selected = top_run_windows(word, height, low, high)
            WALL.require(
                selected == completed_windows(word, height, low, high),
                'top-run and completed-window selectors disagree',
            )
            for top, left, side in selected:
                count, _ = inspect_window(word, top, left, side)
                cells += count
                found += 1
                side_counts[side] = side_counts.get(side, 0) + 1
        checks.check(
            'selected completed windows all satisfy the claimed profile',
            found > 0 and cells >= found,
        )
        checks.check(
            'top-run-only selection agrees with independent completed-window census',
            True,
        )
        print(
            {
                'streams': seed_count,
                'rows': [0, height],
                'columns': [low, high],
                'completed_windows': found,
                'interior_cells': cells,
                'side_histogram': dict(sorted(side_counts.items())),
            }
        )
        plus = WALL.DirectWall(digits(2201, 7153, 128))
        minus = WALL.DirectWall(digits(4952, 7153, 128))
        checks.check(
            'rank depth is not exact valuation',
            depth(0, 0, 3) == 1 and plus.at(5, 76) == 8,
        )
        checks.check(
            'parity-zero interior need not be exactly zero',
            minus.at(8, 76) == 8 and depth(4, 1, 5) == 1,
        )
        try:
            inspect_window(digits(2201, 7153, 128), 5, 75, 3)
        except ValueError:
            rejected = True
        else:
            rejected = False
        checks.check(
            'shifted-square mutation rejected by the hypothesis check', rejected
        )
    except (ValueError, ArithmeticError, TypeError, KeyError) as error:
        checks.check('complete rank/valuation instrument', False, str(error))
    print(f'Elapsed seconds: {perf_counter() - started:.3f}')
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
