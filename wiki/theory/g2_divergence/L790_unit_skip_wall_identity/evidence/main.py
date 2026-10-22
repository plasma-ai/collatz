"""Exact controls of L790's universal polynomial and conditional ring rules.

Run from repository root: uv run --no-sync python <this path>.
Stdlib plus tools; no files written. Both modes have identical scope.
Controls: 512 binary 9-diagonal inputs at rows 2,3 (1024 cells); 12 signed integer
streams at rows 2..12, columns 16..39; both first-pair signs at rows
2..16, columns 64..95, q=1,2,8,16. Declared first columns are checked
before the larger scan. Nonunit and uncovered cells are counted, never
divided by. Expected runtime is a few seconds. Author evidence only.
"""

from __future__ import annotations

from itertools import product
from time import perf_counter

from tools import Checker, evidence_parser

from util.wall import DirectWall, determinant, frame_step, require, skip_parts


def digits(base: int, modulus: int, length: int) -> list[int]:
    output = []
    for _ in range(length):
        bit = base % 2
        output.append(bit)
        base = (base + modulus * bit) // 2
    return output


def check_cell(wall: DirectWall, m: int, n: int, qs: tuple[int, ...]) -> str:
    numerator, denominator = skip_parts(wall.at, m, n)
    exact = wall.at(m, n)
    require(numerator == denominator * exact, f'polynomial identity {(m, n)}')
    b = wall.at(m - 2, n)
    label = 'ordinary' if b % 2 else 'skip' if denominator % 2 else 'uncovered'
    for q in qs:
        modulus = 1 << q
        residue_at = lambda i, j: wall.at(i, j) % modulus
        if label == 'uncovered':
            try:
                frame_step(residue_at, m, n, q)
            except ValueError:
                pass
            else:
                raise ValueError('illegal branch was not refused')
        else:
            value, branch = frame_step(residue_at, m, n, q)
            require(
                value == exact % modulus and branch == label,
                'legal ring branch mismatch',
            )
    return label


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    started = perf_counter()
    try:
        for base, expected in (
            (2201, ((-1, 24, 41), (8, 56, 15))),
            (4952, ((-1, 15, 30), (4, 16, 8))),
        ):
            wall = DirectWall(digits(base, 7153, 128))
            actual = []
            for n in (64, 76):
                check_cell(wall, 8, n, (1, 2, 8, 16))
                actual.append(
                    (wall.at(6, n), skip_parts(wall.at, 8, n)[1], wall.at(8, n))
                )
            checks.check(
                f'first-pair row-eight branches, base {base}', tuple(actual) == expected
            )
        count = 0
        for segment in product((0, 1), repeat=9):
            wall = DirectWall(list(segment))
            for m in (2, 3):
                check_cell(wall, m, 4, (1, 2, 8))
                count += 1
        checks.check('1024 binary local polynomial/ring controls', count == 1024)
        signed_count = 0
        for seed in range(12):
            word = [
                (n * n + seed * n + (n // 3) * (seed + 1)) % 7 - 3 for n in range(64)
            ]
            wall = DirectWall(word)
            for m in range(2, 13):
                for n in range(16, 40):
                    check_cell(wall, m, n, (2, 8))
                    signed_count += 1
        checks.check('signed integer sequences through row 12', signed_count == 3168)
        counts = dict(ordinary=0, skip=0, uncovered=0, even_nonzero_skip=0)
        for base in (2201, 4952):
            wall = DirectWall(digits(base, 7153, 128))
            for m in range(2, 17):
                for n in range(64, 96):
                    label = check_cell(wall, m, n, (1, 2, 8, 16))
                    counts[label] += 1
                    if label == 'skip' and wall.at(m - 2, n) != 0:
                        counts['even_nonzero_skip'] += 1
        checks.check(
            '960 target-wall cells and all legal finite-ring branches',
            sum(counts[k] for k in ('ordinary', 'skip', 'uncovered')) == 960,
        )
        checks.check(
            'even nonzero pivots handled, uncovered cases honestly refused',
            counts['even_nonzero_skip'] > 0 and counts['uncovered'] > 0,
        )
        print({'first_pair_census': counts})
        wall = DirectWall(digits(2201, 7153, 128))
        require(
            (wall.at(2, 66), skip_parts(wall.at, 4, 66), wall.at(4, 66))
            == (2, (-5, -1), 5),
            'nonunit witness changed',
        )
        checks.check(
            'nonunit witness: pivot 2, skip numerator -5, unit denominator -1, output 5',
            frame_step(lambda i, j: wall.at(i, j) % 256, 4, 66, 8) == (5, 'skip'),
        )
        checks.check(
            'precision-loss control: 2x=2 modulo 256 has two solutions',
            2 * 1 % 256 == 2 * 129 % 256 == 2 and 1 != 129,
        )
        checks.check(
            'determinant boundary controls',
            determinant([]) == 1
            and determinant([[0, 1], [1, 0]]) == -1
            and determinant([[0, 0], [0, 2]]) == 0,
        )
    except (ValueError, ArithmeticError, TypeError) as error:
        checks.check('complete exact instrument', False, str(error))
    print(f'Elapsed seconds: {perf_counter() - started:.3f}')
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
