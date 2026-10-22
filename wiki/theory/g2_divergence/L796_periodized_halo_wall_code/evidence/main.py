"""Finite checks of the empty-state periodized-halo wall construction.

Run from repository root with uv run --no-sync python <this path>.
First: source columns83/95 to targets64/76, both signs. Then 170 binary
halos of lengths1,3,5,7 at q=1,2,3,8 and full symbols. Full adds sixteen
deterministic inputs per order5..10; quick four per order5..8. Signed
integer residue controls and terminal-branch controls are retained in
both modes. Stdlib plus tools and declared claim helpers, no files written.
The constructor never uses a target determinant, Gaussian seed inverse,
conductor or multiplicative order. Expected runtime: a few seconds.
"""

from __future__ import annotations

import importlib.util
from itertools import product
from pathlib import Path
from random import Random
from time import perf_counter

from tools import Checker, evidence_parser

from util.periodic import STRIP, require, wall_residue, wall_symbol


PATH = (
    Path(__file__).resolve().parents[2]
    / 'L790_unit_skip_wall_identity/evidence/util/wall.py'
)
SPEC = importlib.util.spec_from_file_location('halo_integer_control', PATH)
require(
    SPEC is not None and SPEC.loader is not None, 'missing integer determinant helper'
)
WALL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(WALL)


def exact(segment: list[int]) -> int:
    m = len(segment) // 2
    return WALL.determinant(
        [[segment[m + j - i] for j in range(m + 1)] for i in range(m + 1)]
    )


def inspect(segment: list[int], branches: set[str], full_symbol: bool = True) -> None:
    control = exact(segment)
    for q in (1, 2, 3, 8):
        residue, metadata = wall_residue(segment, q)
        require(residue == control % (1 << q), 'periodized residue mismatch')
        require(
            metadata['auxiliary_period'] == len(segment), 'auxiliary geometry changed'
        )
        branches.add(metadata['branch'])
    if full_symbol:
        symbol, metadata = wall_symbol(segment, 8)
        require(
            symbol == STRIP.valuation_symbol(control, 8), 'exact-zero symbol mismatch'
        )
        branches.add(metadata['branch'])


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checks, started = Checker(), perf_counter()
    branches = set()
    try:
        for sigma, original, base, expected, states in (
            (1, 5, 2201, (41, 15), ((1, 1), (1, 0))),
            (-1, 8, 4952, (30, 8), ((0, 0), (0, 1))),
        ):
            source = STRIP.rational_digits(original, 13, 147)[19:]
            correction = STRIP.correction_bits((8, 5), (19, 12), sigma, 128)
            word, incoming = STRIP.add_streams(source, correction)
            require(
                tuple((correction[n], incoming[n]) for n in (64, 76)) == states,
                'first prescribed state split failed',
            )
            require(
                word == STRIP.rational_digits(base, 7153, 128),
                'independent digit control',
            )
            for n, value in zip((64, 76), expected):
                row0, _ = wall_symbol([word[n]], 8)
                require(row0 == STRIP.valuation_symbol(word[n], 8), 'row-zero output')
                symbol, metadata = wall_symbol(word[n - 8 : n + 9], 8)
                require(
                    symbol == STRIP.valuation_symbol(value, 8),
                    'first-pair propagated symbol',
                )
                require(
                    symbol == STRIP.valuation_symbol(exact(word[n - 8 : n + 9]), 8),
                    'independent row-eight determinant',
                )
                print({'sign': sigma, 'column': n, 'symbol': symbol, **metadata})
            checks.check(
                f'first-pair empty-state full-symbol construction, sign {sigma:+d}',
                True,
            )
        count = 0
        for m in range(4):
            for values in product((0, 1), repeat=2 * m + 1):
                inspect(list(values), branches)
                count += 1
        checks.check(
            '170 exhaustive binary halos, four precisions and exact symbols',
            count == 170,
        )
        seeds, maximum = (4, 8) if args.quick else (16, 10)
        random_cases = 0
        for size in range(5, maximum + 1):
            for number in range(seeds):
                rng = Random(1000 * size + number)
                word = [rng.randrange(2) for _ in range(2 * size - 1)]
                inspect(word, branches)
                random_cases += 1
        checks.check(
            'larger deterministic binary halos', random_cases == seeds * (maximum - 4)
        )
        for number in range(12):
            word = [(i * i + number * i + number) % 7 - 3 for i in range(11)]
            inspect(word, branches, False)
        checks.check('signed integer residue controls', True)
        special = [0, 1, 0, 1, 1, 1, 0]
        require(
            exact(special) == 2
            and wall_residue(special, 8)[1]['branch'] == 'terminal-schur',
            'terminal nonzero-even control',
        )
        inspect(special, branches)
        require(
            branches
            == {
                'unit',
                'finite-window',
                'finite-zero',
                'terminal-schur',
                'terminal-zero',
            },
            'a propagation branch was not exercised',
        )
        checks.check('all five branches, including even nonzero terminal output', True)
        try:
            wall_symbol([2], 8)
        except ValueError:
            rejected = True
        else:
            rejected = False
        checks.check('binary exact-symbol domain mutation refused', rejected)
        print(
            {
                'small_halos': count,
                'larger_halos': random_cases,
                'signed_halos': 12,
                'branches': sorted(branches),
            }
        )
    except (ValueError, ArithmeticError, TypeError, KeyError, StopIteration) as error:
        checks.check('complete periodized-halo instrument', False, str(error))
    print(f'Elapsed seconds: {perf_counter() - started:.3f}')
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
