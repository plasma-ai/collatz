"""Source-index, local-multiplicity, projective-pair and real-slope obligations."""

from __future__ import annotations

from . import (
    local_multiplicity,
    local_transform,
    projective_image,
    real_slope,
    source_index,
)


def run(checker, quick):
    orders = (1, 2, 4) if quick else (1, 2, 4, 6, 8, 10, 12, 20, 30, 40, 64)
    for h in orders:
        row = source_index.certificate(h, verify_index=h <= 12)
        checker.check(
            f'h={h}: complete source index certificate and multiplicity divisor',
            True,
            str(row),
        )
    for a, eta in ((3, -1), (5, 1)):
        for h in (2,) if quick else (2, 4, 8):
            source_index.certificate(h, a, eta, verify_index=True)
            checker.check(f'h={h},a={a},eta={eta}: complete index control', True)
    last = 4 if quick else 17
    for a, eta in ((3, 1), (3, -1), (5, 1)):
        for h in range(1, last):
            source_index.least_orders(h, a, eta)
    checker.check('specified source and W12 least orders', True)
    local = local_multiplicity.run()
    checker.check(
        '6000 local multiplicity and first-three-moment checks',
        local['cases'] == 6000,
        str(local),
    )
    trans = local_transform.run()
    checker.check(
        '1440 weighted norms and last minima preserved',
        trans['weighted_transform_cases'] == 1440,
        str(trans),
    )
    for h in (1,) if quick else (1, 2, 4):
        row = source_index.collision_counterexample(h)
        checker.check(
            f'h={h}: collision-product Wronskian shortcut refuted', True, str(row)
        )
    for row in projective_image.run():
        checker.check(
            f'h={row["h"]},a={row["a"]},eta={row["eta"]}: exact odd lifts, minima, content and pair payment',
            True,
            str(row),
        )
    row = real_slope.run()
    checker.check(
        'retained h=6 input passes the exact real-slope certificate', True, str(row)
    )
