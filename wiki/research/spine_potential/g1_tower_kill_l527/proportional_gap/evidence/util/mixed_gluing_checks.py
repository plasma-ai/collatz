"""Exact finite source divisors, mixed interpolation and complete integral prices.

Every selected helper raises on a failed exact obligation. Printed real
logarithms describe exact rational quantities; they are not acceptance tests.
"""

from tools import Checker

from util import (
    coordinate_divisors,
    gluing_matrix,
    grid_interpolation,
    mixed_congruences,
    moment_boundary,
    moment_ideal,
    projected_ideals,
    rational_grid,
    three_grid,
)


def run(checker: Checker, quick: bool = False, part: str = 'all') -> None:
    cases = ((6, 3), (6, 5)) if quick else ((6, 3), (12, 3), (6, 5))
    if part in ('all', 'algebra'):
        for h, a in ((6, 3), (12, 3), (6, 5)):
            moment_boundary.run(h, a)
            mixed_congruences.run(h, a)
            grid_interpolation.run(h, a)
            grid_interpolation.compressed_run(h, a, 1)
            grid_interpolation.compressed_run(h, a, 2)
            checker.check(
                f'a={a},h={h}: forcing, mixed graph and full-product interpolation',
                True,
            )
        moment_ideal.controls()
        checker.check('offset reflection and both actual cyclic bank charts', True)
    if part in ('all', 'divisors'):
        for h, a in cases:
            coordinate_divisors.run(h, a)
            projected_ideals.run(h, a)
            checker.check(
                f'a={a},h={h}: full coordinate divisors, exact index and bounded field action',
                True,
            )
    if part in ('all', 'fibers'):
        for h in (6,) if quick else (6, 12):
            gluing_matrix.run(h, 3)
            checker.check(
                f'a=3,h={h}: exact split, determinant identity and prescribed fiber bounds',
                True,
            )
    if part in ('all', 'lines'):
        for h, a in cases:
            rational_grid.run(h, a)
            rational_grid.run(h, a, parity=True)
            checker.check(
                f'a={a},h={h}: complete rational and parity interpolation line costs',
                True,
            )
    if part in ('all', 'matrix', 'jets', 'bezout'):
        for a in (3, 5):
            if part in ('all', 'matrix'):
                three_grid.run(6, a)
                checker.check(
                    f'a={a},h=6: full source module, two node orders and all-prime descended indices',
                    True,
                )
            if part in ('all', 'jets'):
                three_grid.run(6, a, jets=True)
                checker.check(
                    f'a={a},h=6: joint Taylor shears J=12,24,30 with complete source price',
                    True,
                )
            if part in ('all', 'bezout'):
                three_grid.run(6, a, ideals=True, bezout=True)
                checker.check(
                    f'a={a},h=6: ideal pivot and ten explicit Bezout image certificates',
                    True,
                )
