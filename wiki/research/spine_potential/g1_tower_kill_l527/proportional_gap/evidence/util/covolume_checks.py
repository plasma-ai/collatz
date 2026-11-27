"""Finite exact support for L3699, distinct from its asymptotic proof."""

from __future__ import annotations

from util import (
    covolume_determinants,
    covolume_index,
    covolume_rates,
    covolume_residual,
    covolume_units,
)


def run(checker):
    for label, function in [
        (
            'thirty finite source determinant and left-extension identities',
            covolume_determinants.run,
        ),
        (
            'linear annihilator and 459 collision-removal identities',
            covolume_residual.test_annihilator,
        ),
        (
            '62 formal collisions and the insufficient-degree control',
            covolume_residual.test_formal_collision,
        ),
        (
            '180 prime-power local multiplicity checks',
            covolume_residual.test_local_bound,
        ),
        ('36 deep-period local checks', covolume_residual.test_deep_periods),
        ('actual source image indices through h48', covolume_index.run),
        ('factorized valuations on h60,120,180,240', covolume_rates.run),
        ('86 unit-identity parameters and the a5 obstruction', covolume_units.bezout),
        ('actual six-window projective conic counterexample', covolume_units.conic),
    ]:
        function()
        checker.check(label, True)
