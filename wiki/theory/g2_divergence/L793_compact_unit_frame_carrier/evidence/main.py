"""Constructive finite controls of L793, stdlib plus tools; no files written.

Run from repository root with uv run --no-sync python <this path>.
The prescribed first pair runs before larger tests. All generated perimeter
steps use unit updates, never a direct determinant or new Gaussian solve.
Full: eight deterministic streams at rows 0..12, columns [16,48).
Quick: two streams at rows 0..8, columns [16,32). Both retain the first
windows, sides 1..9 at row zero, q=1,2,3,5,8 and cyclic-shift controls.
The theorem is proved in _proof.md; this finite instrument proves neither
a finite wall substitution nor uniform physical-window coverage.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path
from random import Random
from time import perf_counter

from tools import Checker, evidence_parser

from util.carrier import UnitCarrier, fill_window, matrix, require, walk_frame


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    require(spec is not None and spec.loader is not None, 'missing declared helper')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AREA = Path(__file__).resolve().parents[2]
STRIP = load(
    'carrier_strip', AREA / 'L789_reciprocal_carry_strip/evidence/util/strip.py'
)
WALL = load('carrier_wall', AREA / 'L790_unit_skip_wall_identity/evidence/util/wall.py')
RANK = load('carrier_rank', AREA / 'L791_wall_window_rank_profile/evidence/main.py')
UNIT = load(
    'carrier_unit',
    AREA / 'L792_unit_frame_inverse_completion/evidence/util/completion.py',
)


def seed(word: list[int], m: int, n: int, q: int) -> UnitCarrier:
    a = matrix(word, m, n, 1 << q)
    # The seed is the only Gaussian inversion in a complete frame walk.
    return UnitCarrier(word, m, n, q, WALL.determinant(a), UNIT.inverse(a, q))


def inspect(
    word: list[int], top: int, left: int, side: int, q: int
) -> tuple[dict, dict]:
    initial = seed(word, top - 1, left - 1, q)
    frame = walk_frame(initial, top, left, side)
    out = fill_window(
        frame,
        top,
        left,
        side,
        UNIT.boundary_value,
        lambda a: STRIP.division_free_det(a, 1 << q),
    )
    direct = WALL.DirectWall(word)
    for (m, n), carrier in frame.items():
        require(
            carrier.p == direct.at(m, n) % (1 << q),
            'generated perimeter determinant mismatch',
        )
        size = m + 1
        if size:
            require(
                UNIT.matmul(carrier.matrix(), carrier.expand(), 1 << q)
                == [[int(i == j) for j in range(size)] for i in range(size)],
                'two-vector inverse failed independent multiplication',
            )
    for (m, n), value in out.items():
        require(value == direct.at(m, n) % (1 << q), 'generated interior mismatch')
    return frame, out


def first_pair(checks: Checker) -> None:
    for sigma, original, target, window, expected, states in (
        (1, 5, 2201, (5, 76, 3), (41, 15), ((1, 1), (1, 0))),
        (-1, 8, 4952, (4, 75, 5), (30, 8), ((0, 0), (0, 1))),
    ):
        source = STRIP.rational_digits(original, 13, 147)[19:]
        correction = STRIP.correction_bits((8, 5), (19, 12), sigma, 128)
        word, incoming = STRIP.add_streams(source, correction)
        require(
            tuple((correction[n], incoming[n]) for n in (64, 76)) == states,
            'prescribed independent-state collision test failed',
        )
        require(
            word == STRIP.rational_digits(target, 7153, 128),
            'independent target digit control',
        )
        checks.check(
            f'first-pair arithmetic state split, sign {sigma:+d}',
            states[0] != states[1],
        )

        def lower(m, n):
            return STRIP.wall_symbol(word[n - m : n + m + 1], 7, 8)[0]

        at64, branch = WALL.frame_step(lower, 8, 64, 8)
        require(branch == 'ordinary', 'unexpected first unit branch')
        frame, interior = inspect(word, *window, 8)
        at76 = frame[8, 76].p if sigma == 1 else interior[8, 76]
        require((at64, at76) == expected, 'first-pair row-eight propagation failed')
        print(
            {
                'sign': sigma,
                'row8_at64_76': (at64, at76),
                'seed': (window[0] - 1, window[1] - 1),
                'initial_seed_order': window[0],
                'perimeter_sites': len(frame),
                'interior_sites': len(interior),
            }
        )
        checks.check(
            f'first-pair unit/perimeter/interior propagation, sign {sigma:+d}', True
        )


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checks, started = Checker(), perf_counter()
    try:
        first_pair(checks)
        walks = sites = 0
        for q in (1, 2, 3, 5, 8):
            for base, top, left, side in ((2201, 5, 76, 3), (4952, 4, 75, 5)):
                frame, inside = inspect(
                    STRIP.rational_digits(base, 7153, 128), top, left, side, q
                )
                walks += 1
                sites += len(frame) + len(inside)
            for side in range(1, 10):
                word = [1] * 80
                word[24 : 24 + side] = [0] * side
                frame, inside = inspect(word, 0, 24, side, q)
                walks += 1
                sites += len(frame) + len(inside)
        checks.check('all q=1,2,3,5,8, specified windows and empty seeds', walks == 55)
        streams, height, high = (2, 8, 32) if args.quick else (8, 12, 48)
        windows = 0
        for number in range(streams):
            rng = Random(number)
            word = [rng.randrange(2) for _ in range(80)]
            for top, left, side in RANK.completed_windows(word, height, 16, high):
                frame, inside = inspect(word, top, left, side, 8)
                windows += 1
                sites += len(frame) + len(inside)
        checks.check(
            'generated frames and interiors in deterministic binary streams',
            windows > 0,
        )
        for width in range(1, 5):
            size, half = 4 * width, 2 * width
            word = [int(n % size == half) for n in range(3 * size)]
            carrier = seed(word, size - 1, size, 8)
            require(carrier.x[0] == 0, 'cyclic control needs zero corner inverse')
            require(
                UNIT.matmul(carrier.matrix(), carrier.expand(), 256)
                == [[int(i == j) for j in range(size)] for i in range(size)],
                'cyclic displacement inverse failed',
            )
        checks.check(
            'cyclic-shift controls with zero corner inverses, widths 1..4', True
        )
        word = [1] * 32
        word[12] = 0
        try:
            seed(word, 0, 11, 8).step(0, 1)
        except ValueError:
            nonunit_rejected = True
        else:
            nonunit_rejected = False
        checks.check(
            'horizontal nonunit step refused before inversion', nonunit_rejected
        )
        try:
            walk_frame(seed([1] * 32, -1, 11, 8), 0, 12, 1)
        except ValueError:
            geometry_rejected = True
        else:
            geometry_rejected = False
        checks.check('invalid zero-window geometry refused', geometry_rejected)
        print(
            {
                'fixed_walks': walks,
                'random_streams': streams,
                'random_windows': windows,
                'checked_sites': sites,
            }
        )
    except (ValueError, ArithmeticError, TypeError, KeyError) as error:
        checks.check('complete compact-carrier instrument', False, str(error))
    print(f'Elapsed seconds: {perf_counter() - started:.3f}')
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
