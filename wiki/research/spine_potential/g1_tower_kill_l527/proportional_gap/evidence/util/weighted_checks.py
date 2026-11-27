"""Weighted descent, exact escape certificates, source connections and repairs.

All success predicates use integer or rational arithmetic. Floating output
only describes lengths and elapsed times; it supplies no acceptance test.
"""

from __future__ import annotations

from . import (
    centered_index,
    connection_smith,
    connection_symbolic,
    coupled_formula,
    coupled_pade,
    escape_spectrum,
    field_syzygy,
    null_preimage,
    source_connection,
    weighted_replay,
)
from .exact import require


def run(checker, quick=False):
    field_syzygy.controls()
    checker.check('both actual constant-depth cycles retain bank root one', True)
    weighted_replay.run()
    checker.check(
        'saved integer preimages, full content, rational source bounds and escape', True
    )
    connection_symbolic.run()
    checker.check(
        'all-order local valuations: every symbolic term and threshold h=1', True
    )
    for h in (2,) if quick else (2, 4, 6):
        source_connection.run(h)
    for a, eta in ((3, -1), (5, 1)):
        source_connection.run(2, a, eta)
    checker.check(
        'source connection, raw descent/output recurrence and one-form transport', True
    )
    for h in (3,) if quick else (2, 3, 4, 6, 19):
        rec = connection_smith.run(h)
        predicted2 = []
        for k in (-468 * h - 1116, 602, 260 * h + 1576):
            q, s = divmod(k, 20)
            predicted2 += [q] * (20 - s) + [q + 1] * s
        observed2 = [
            k
            for k, count in rec['local_invariant_exponents']['2'].items()
            for _ in range(count)
        ]
        observed3 = [
            k
            for k, count in rec['local_invariant_exponents']['3'].items()
            for _ in range(count)
        ]
        require(sorted(observed2) == sorted(predicted2), 'rational two-adic exponents')
        require(
            sorted(observed3)
            == sorted([-6 * h - 44] * 20 + [2 * h - 9] * 20 + [8 * h + 10] * 20),
            'rational three-adic exponents',
        )
    connection_smith.run(2, 5)
    for h, expected in ((7, [0, 1, 1]), (99, [0, 5, 5])):
        _, rec = connection_smith.exceptional_five(h, source_connection.transition(h))
        require(rec['field_smith_pi'] == expected, 'exceptional five-adic collision')
    checker.check(
        'integer Smith forms, localized diagonal and exceptional prime five', True
    )
    for h in (4,) if quick else (4, 6, 8):
        rec = escape_spectrum.run(h)
        require(
            rec['certified_short_escaper'] == (h in (6, 8)), 'exact Gram separation'
        )
        require(rec['rounded_radius_escaper'] == (h in (6, 8)), 'rounded escape radius')
        require(
            rec['conditional_raw_margin'] == {4: -18, 6: 39, 8: 89}[h],
            'complete source margin',
        )
    checker.check(
        'bad-lattice index, universal vector lower bound and Minkowski comparison', True
    )
    for n, expected in (
        (2, (2268, 2161, 107, 16)),
        (4, (28965, 25304, 3661, 158)),
        (6, (134514, 112411, 22103, 991)),
        (8, (406416, 331431, 74985, 2814)),
    ):
        if quick and n > 2:
            continue
        rec = centered_index.run(n)
        require(
            tuple(
                rec[k]
                for k in ('v2det', 'taylor_sum', 'dyadic_excess', 'odd_rest_bits')
            )
            == expected,
            'centered index exceeds coordinatewise Taylor minima',
        )
    checker.check('centered single-congruence counterexamples', True)
    for N, expected in ((2, 125), (4, 321), (6, 598), (8, 971), (10, 1449)):
        if quick and N > 2:
            continue
        rec = coupled_formula.run(N, 2 * N + 4)
        require(
            rec['primitive_coefficient_bits'] == expected, 'complete interpolant norm'
        )
    checker.check(
        'combined-source determinant, every interpolation equation and full multiplier content',
        True,
    )
    for N in (2,) if quick else (2, 4):
        rec = coupled_pade.run(N, 2 * N + 4)
        require(
            rec['rank'] == 35 and rec['best'][0]['margin'] == {2: -52, 4: -83}[N],
            'bounded combined-source repair',
        )
    for a, eta, margin in ((3, -1, -52), (5, 1, -164)):
        rec = coupled_pade.run(2, 8, a, eta)
        require(rec['best'][0]['margin'] == margin, 'combined-source control')
    checker.check('direct coupled finite preimages and controls', True)
    for h in (2,) if quick else (2, 4, 6, 8):
        rec = null_preimage.run(h)
        require(rec['rank'] == 53, 'zero-output rank differs from escape condition')
    checker.check('exact zero-output sublattice rank', True)
