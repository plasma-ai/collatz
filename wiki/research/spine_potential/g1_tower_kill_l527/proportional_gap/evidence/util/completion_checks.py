"""Exact joint polynomial completion, degree obstruction and output escape tests.

All inputs are rebuilt from their definitions. Decimal logs are diagnostics;
acceptance uses integer/rational equalities and inequalities, also under -O.
"""

from __future__ import annotations

from flint import fmpq

from tools import Checker
from util import (
    degree_ideal,
    joint_module,
    multiplier_escape,
    polynomial_kernel,
    real_inverse,
    slab_probe,
)


def run(checker: Checker, quick: bool = False, part: str = 'all') -> None:
    if part in ('all', 'multipliers'):
        out = multiplier_escape.run()
        checker.check(
            'descent and zero-projection dimensions',
            (out['dim_K5'], out['dim_W']) == (15, 14),
        )
        for name, det in zip(
            ('stabilize_K5', 'W_to_K5', 'stabilize_W'),
            (469860614144, -315746332704768, 143307487313920),
        ):
            checker.check(
                f'{name}: exact rational multiplier space',
                out[name]['dimension'] == 1
                and int(out[name]['rank19_minor_det']) == det,
            )
        restrictions = out['two_multiplier_restrictions']
        checker.check(
            'all nineteen double-descents retain at least eight zero-projection dimensions',
            len(restrictions) == 19
            and all(row['zero_projected_A_dimension'] >= 8 for row in restrictions),
        )
        checker.check(
            'four forced zero-projection multipliers',
            [row['multiplier'] for row in restrictions if row['output_A_rank'] == 0]
            == [5, 8, 12, 15],
        )
    if part in ('all', 'degree'):
        for a in (3, 5):
            out = degree_ideal.run(a, 6)
            proper = [row for row in out['records'] if int(row['index']) > 1]
            checker.check(
                f'a={a}: five exact compulsory-degree stages',
                len(out['records']) == 10
                and [row['k'] for row in proper] == [-2, 0, 1, 3, 4],
            )
            checker.check(
                f'a={a}: bounded-index generators cannot retain degree',
                all(int(row['away_index']) > 2**127 for row in proper),
            )
    if part in ('all', 'real'):
        out = real_inverse.run()
        checker.check(
            'six exact full-grid right inverses',
            [(row['a'], row['r']) for row in out]
            == [(a, r) for a in (3, 5) for r in (2, 5, 10)],
        )
    if part in ('all', 'joint'):
        for a, D, full, descended, two in (
            (3, 4, 2**75 * 3**40, 2**56 * 3**40, 3),
            (3, 5, 1, 1, 0),
            (5, 4, 2**75 * 5**40 * 49, 2**56 * 5**40 * 49, 3),
        ):
            out = joint_module.run(6, a, D)
            checker.check(
                f'a={a},h=6,D={D}: full all-prime source containment index',
                int(out['source_index']) == full,
            )
            checker.check(
                f'a={a},h=6,D={D}: descended index and original A image',
                int(out['descended_index']) == descended and out['A_two_order'] == two,
            )
    if part in ('all', 'kernel'):
        for D, ranks in ((4, (40, 100)), (5, (100, 160))):
            out = polynomial_kernel.run(6, 3, D)
            checker.check(
                f'D={D}: primitive full integral evaluation kernel',
                (out['lower_rank'], out['upper_rank']) == ranks
                and out['primitive_index'] == 1,
            )
            if D == 5:
                checker.check(
                    'degree-five exact uniform coefficient completion constants',
                    fmpq(out['real_source_operator_squared_bound']) < 2**24
                    and fmpq(out['kernel_rounding_squared_bound']) < 2**210,
                )
                checker.check(
                    'original quotient metric is explicitly paid',
                    fmpq(out['original_source_operator_squared_bound']) <= 2**1554
                    and out['original_quotient_to_integer_polynomial_power'] <= 789,
                )
    if part in ('all', 'slab'):
        cases = ((6, 3), (6, 5)) if quick else ((6, 3), (12, 3), (6, 5))
        for h, a in cases:
            out = slab_probe.run(h, a)['summary']
            count = 50 if a == 5 else 55
            checker.check(
                f'a={a},h={h}: all nonzero tested outputs escape both slopes and local roots',
                out['count_nonzero']
                == out['uniform_escape_count']
                == out['a_adic_escape_count']
                == count,
            )
            checker.check(
                f'a={a},h={h}: complete raw image content and vertical step',
                out['output_global_content'] == ('2' if h == 12 else '1')
                and out['vertical_step_over_2V'] == ('6' if a == 5 else '2'),
            )
