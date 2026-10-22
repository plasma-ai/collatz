"""Finite controls for L792; no files written, stdlib plus tools only.

Run from the repository root with uv run --no-sync python <this path>.
Both modes retain the first-pair windows and zero runs of lengths 1..9.
Full: eight deterministic binary streams, rows 0..12, columns [16,48).
Quick: two streams, rows 0..8, columns [16,32). Every nearest-boundary
branch is checked at q=1,2,3,5,8 against a direct integer determinant.
Boundary inverse arrays are explicit inputs and independently checked;
this is not a test or proof of their local propagation. Expected runtime
is a few seconds. The universal theorem is in _proof.md.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path
from random import Random
from time import perf_counter

from tools import Checker, evidence_parser

from util.completion import boundary_value, inverse, require


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    require(spec is not None and spec.loader is not None, 'missing declared helper')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AREA = Path(__file__).resolve().parents[2]
WALL = load(
    'frame_integer_wall', AREA / 'L790_unit_skip_wall_identity/evidence/util/wall.py'
)
RANK = load(
    'frame_window_selector', AREA / 'L791_wall_window_rank_profile/evidence/main.py'
)


def inspect(
    word: list[int], top: int, left: int, side: int, counts: dict[str, int]
) -> None:
    RANK.inspect_window(word, top, left, side)
    wall = WALL.DirectWall(word)
    matrices, inverses = {}, {}
    for i in range(side):
        for j in range(side):
            m, n = top + i, left + j
            a = WALL.toeplitz(word, m, n)
            distances = dict(top=i + 1, bottom=side - i, left=j + 1, right=side - j)
            depth = min(distances.values())
            for q in (1, 2, 3, 5, 8):
                expected = wall.at(m, n) % (1 << q)
                if depth >= q:
                    require(expected == 0, 'depth-zero conclusion failed')
                    counts['depth_zero'] += 1
                    continue
                points = dict(
                    top=(top - 1, n),
                    bottom=(top + side, n),
                    left=(m, left - 1),
                    right=(m, left + side),
                )
                for direction, distance in distances.items():
                    if distance != depth:
                        continue
                    mm, nn = points[direction]
                    if (mm, nn) not in matrices:
                        matrices[mm, nn] = (
                            [] if mm == -1 else WALL.toeplitz(word, mm, nn)
                        )
                    b = matrices[mm, nn]
                    if (mm, nn, q) not in inverses:
                        inverses[mm, nn, q] = inverse(b, q)
                    value = boundary_value(
                        a,
                        b,
                        inverses[mm, nn, q],
                        wall.at(mm, nn),
                        depth,
                        direction,
                        q,
                        WALL.determinant,
                    )
                    require(
                        value == expected,
                        f'boundary formula {(top, left, side, i, j, q, direction)}',
                    )
                    counts[direction] += 1


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checks, started = Checker(), perf_counter()
    counts = dict(top=0, bottom=0, left=0, right=0, depth_zero=0)
    try:
        for base, top, left, side in ((2201, 5, 76, 3), (4952, 4, 75, 5)):
            inspect(RANK.digits(base, 7153, 128), top, left, side, counts)
        checks.check('both first-pair parity windows and every nearest boundary', True)
        for side in range(1, 10):
            word = [1] * 80
            word[24 : 24 + side] = [0] * side
            inspect(word, 0, 24, side, counts)
        checks.check('row-zero boundary, empty core, and all sides 1..9', True)
        streams, height, high = (2, 8, 32) if args.quick else (8, 12, 48)
        windows = 0
        for seed in range(streams):
            rng = Random(seed)
            word = [rng.randrange(2) for _ in range(80)]
            for top, left, side in RANK.completed_windows(word, height, 16, high):
                inspect(word, top, left, side, counts)
                windows += 1
        checks.check('selected completed parity windows', windows > 0)
        checks.check(
            'every boundary branch and forced-zero branch exercised',
            all(counts.values()),
        )
        try:
            inverse([[2, 0], [0, 1]], 8)
        except ValueError:
            rejected = True
        else:
            rejected = False
        checks.check('nonunit inverse request refused', rejected)
        minus = WALL.DirectWall(RANK.digits(4952, 7153, 128))
        a = WALL.toeplitz(minus.digits, 8, 76)
        b = WALL.toeplitz(minus.digits, 9, 76)
        value = boundary_value(
            a, b, inverse(b, 8), minus.at(9, 76), 1, 'bottom', 8, WALL.determinant
        )
        checks.check('unresolved minus cell: bottom-unit inverse gives 8', value == 8)
        print(
            {
                'random_streams': streams,
                'selected_random_windows': windows,
                'formula_counts': counts,
            }
        )
    except (ValueError, ArithmeticError, TypeError, KeyError) as error:
        checks.check('complete boundary-inverse instrument', False, str(error))
    print(f'Elapsed seconds: {perf_counter() - started:.3f}')
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
