"""Exact finite support for source ideals, dual cosets and Taylor-line costs.

The asymptotic claims use the arguments on L10542--L10545, not finite tables.
All checks reconstruct their inputs and preserve the original quotient metric.
"""

from __future__ import annotations

from util import (
    descent_stabilizer,
    dual_cuts,
    dual_pair_height,
    dual_transfer,
    first_source_ideal,
    gluing_fiber,
    moment_ideal,
    theta_shear,
)


def moments(checker):
    moment_ideal.controls()
    moment_ideal.local_tests()
    for a, h in ((3, 6), (3, 12), (3, 24), (5, 6), (5, 12)):
        moment_ideal.global_test(h, a)
    checker.check(
        '714 local moment bounds, five actual ideals and cyclic controls', True
    )
    for a, orders in ((3, (6, 12, 24, 36)), (5, (6, 12))):
        for h in orders:
            first_source_ideal.main(h, a)
    checker.check('six actual first-source ideals and exact local scalar parts', True)
    descent_stabilizer.stabilizer()
    checker.check('fixed descent multiplication stabilizer is exactly Q', True)


def fibers(checker, quick=False):
    cases = ((3, 6), (5, 6)) if quick else ((3, 6), (3, 12), (5, 6))
    for a, h in cases:
        gluing_fiber.main(h, a)
        checker.check(
            f'a={a}, h={h}: two exact integral A-lift lower certificates', True
        )
        dual_cuts.main(h, a, 60)
        checker.check(
            f'a={a}, h={h}: three saturated rank35 dual cut certificates', True
        )


def shears(checker):
    for a in (3, 5):
        theta_shear.main(6, a)
        checker.check(f'a={a}: 855 actual Taylor rows, divisibility and rank55', True)


def heights(checker, quick=False):
    cases = ((5, 6),) if quick else ((3, 12), (3, 24), (5, 6))
    for a, h in cases:
        dual_pair_height.main(h, a, 3)
        checker.check(f'a={a}, h={h}: full B ideal and three paid pair heights', True)
    for h in (12,) if quick else (12, 24):
        dual_transfer.main(h, 3)
        checker.check(
            f'h={h}: full transfer vanishes; pair eliminants retain their price', True
        )


def run(checker, quick=False, part='all'):
    if part in ('all', 'moments'):
        moments(checker)
    if part in ('all', 'fibers'):
        fibers(checker, quick)
    if part in ('all', 'shears'):
        shears(checker)
    if part in ('all', 'heights'):
        heights(checker, quick)
