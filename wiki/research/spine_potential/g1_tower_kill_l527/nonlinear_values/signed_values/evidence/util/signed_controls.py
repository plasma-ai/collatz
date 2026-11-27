"""Replay signed integer-root-free ceilings on both offsets and multipliers."""

from __future__ import annotations

from .envelope import permitted, rootfree_min
from .shared import common as c


def run():
    controls = []
    for p, e, x0 in [(3, 1, 1), (3, -1, 5), (3, -1, 17), (5, 1, 1), (5, -1, 1)]:
        N = (p - 2) * x0 + e
        for nu in (16, 32, 64, 128):
            x, bits = (x0, [])
            for _ in range(nu + 3):
                bits.append(x & 1)
                x = (p * x + e) // 2 if x & 1 else x // 2
            f, _ = c.series_from_parities(bits)
            modulus = 1 << nu
            alpha = (
                -e
                * sum(
                    (v * pow(2 * pow(p, -1, modulus), n, modulus) for n, v in f.items())
                )
                % modulus
            )
            if not alpha == N % modulus:
                raise AssertionError('exact mathematical obligation failed')
            length, witness = rootfree_min(alpha, nu)
            if not (modulus <= N * length and permitted(*witness)):
                raise AssertionError('exact mathematical obligation failed')
        controls.append(
            {'p': p, 'e': e, 'x0': x0, 'N': N, 'checked_nu': [16, 32, 64, 128]}
        )
    return controls
