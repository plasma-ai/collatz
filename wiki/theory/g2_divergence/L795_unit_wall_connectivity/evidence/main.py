"""Small periodic-field controls for L795, no files written.

Run from repository root with uv run --no-sync python <this path>.
Both modes exhaust F2 periods1..6, F3 periods1..4, F5 periods1..3:
401 words. Exact integer determinants reduced in the specified field,
then graph/component checks through row P+1. Stdlib plus tools and the
declared L790 determinant helper. The arbitrary-sequence connectivity
claim is proved in _proof.md, not inferred from periodic samples.
"""

from __future__ import annotations

import importlib.util
from itertools import product
from pathlib import Path
from time import perf_counter

from tools import Checker, evidence_parser


PATH = (
    Path(__file__).resolve().parents[2]
    / 'L790_unit_skip_wall_identity/evidence/util/wall.py'
)
SPEC = importlib.util.spec_from_file_location('connected_wall_control', PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError('missing declared determinant helper')
WALL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(WALL)


def inspect(word: tuple[int, ...], field: int) -> tuple[int, int]:
    period = len(word)
    values = {(-1, n): 1 for n in range(period)}
    for m in range(period + 2):
        for n in range(period):
            a = [
                [word[(n + j - i) % period] for j in range(m + 1)] for i in range(m + 1)
            ]
            values[m, n] = WALL.determinant(a) % field
    terminal = next(
        m for m in range(period + 1) if all(values[m, n] == 0 for n in range(period))
    )
    WALL.require(
        all(values[terminal - 1, n] != 0 for n in range(period)), 'terminal unit row'
    )
    WALL.require(
        all(
            values[m, n] == 0
            for m in range(terminal, period + 2)
            for n in range(period)
        ),
        'zero row revived',
    )
    units = {point for point, value in values.items() if value and point[0] < period}
    reached, todo = {(-1, 0)}, [(-1, 0)]
    while todo:
        m, n = todo.pop()
        for point in (
            (m - 1, n),
            (m + 1, n),
            (m, (n - 1) % period),
            (m, (n + 1) % period),
        ):
            if point in units and point not in reached:
                reached.add(point)
                todo.append(point)
    WALL.require(reached == units, 'nonzero component misses empty row')
    unseen = {
        (m, n) for m in range(terminal) for n in range(period) if values[m, n] == 0
    }
    squares = cells = 0
    while unseen:
        start = min(unseen)
        unseen.remove(start)
        component, todo = {start}, [start]
        while todo:
            m, n = todo.pop()
            for point in (
                (m - 1, n),
                (m + 1, n),
                (m, (n - 1) % period),
                (m, (n + 1) % period),
            ):
                if point in unseen:
                    unseen.remove(point)
                    component.add(point)
                    todo.append(point)
        top = min(m for m, _ in component)
        left = next(
            n for m, n in component if m == top and values[top, (n - 1) % period] != 0
        )
        side = 0
        while values[top, (left + side) % period] == 0:
            side += 1
            WALL.require(side < period, 'nonterminal all-zero row')
        expected = {
            (top + i, (left + j) % period) for i in range(side) for j in range(side)
        }
        WALL.require(component == expected, 'zero component is not a square')
        for i in range(-1, side + 1):
            for j in range(-1, side + 1):
                if i in (-1, side) or j in (-1, side):
                    WALL.require(
                        values[top + i, (left + j) % period] != 0,
                        'square frame contains zero',
                    )
        squares += 1
        cells += len(component)
    return squares, cells


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checks, started = Checker(), perf_counter()
    total = squares = cells = 0
    try:
        for field, maximum in ((2, 6), (3, 4), (5, 3)):
            count = 0
            for period in range(1, maximum + 1):
                for word in product(range(field), repeat=period):
                    a, b = inspect(word, field)
                    squares += a
                    cells += b
                    count += 1
            total += count
            checks.check(
                f'all periodic words in F_{field}, periods 1..{maximum}', count > 0
            )
        checks.check('complete declared exhaustive domain', total == 401)
        checks.check(
            'finite zero-square conclusions exercised', squares > 0 and cells >= squares
        )
        print({'words': total, 'zero_squares': squares, 'zero_square_cells': cells})
    except (ValueError, ArithmeticError, TypeError, KeyError, StopIteration) as error:
        checks.check('complete connectivity instrument', False, str(error))
    print(f'Elapsed seconds: {perf_counter() - started:.3f}')
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
