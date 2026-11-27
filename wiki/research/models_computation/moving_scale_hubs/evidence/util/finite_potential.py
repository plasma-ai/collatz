"""Exact finite-height quadratic potential on the same source panels."""

from __future__ import annotations

from fractions import Fraction as F
from math import isqrt

from .finite_pair_budget import MU, T, cp, energy, exits, level, require


def solve(q, c):
    records, done, cycles, peak = cp.trajectories(q, c)
    rows = []
    potentials = {}
    for A in [256, 512, 1024, 2048, 4096]:
        J = (3 * (A.bit_length() - 1) + 4) // 5
        K = [energy(cp.at_height(records, done, A * 2**j, 1, A)) for j in range(J + 1)]
        potentials[A] = dict(
            A=A,
            J=J,
            H=A * 2**J,
            E=K[0],
            value=sum((T**j * v for j, v in enumerate(K)), F(0)),
        )
    for A in [256, 512, 1024, 2048]:
        p, pnext = potentials[A], potentials[2 * A]
        J = p['J']
        Jnext = pnext['J']
        require(Jnext in (J, J + 1), 'one-step cutoff compatibility')
        Bhat = F(0)
        BH = F(0)
        for j in range(J):
            r, _, _ = level(records, done, A, j)
            Bhat += T**j * r['D']
            BH += T**j * r['DH']
        extra = sum(
            (
                T**j * energy(cp.at_height(records, done, A * 2 ** (j + 1), 1, 2 * A))
                for j in range(J, Jnext + 1)
            ),
            F(0),
        )
        require(
            pnext['value'] == MU * (p['value'] - p['E']) + Bhat + extra,
            'exact finite-potential scale identity',
        )
        require(extra <= F(17, 3) * A * A * T**J, 'universal extra-level bound')
        require((A * A * T**J) ** 4 <= A**5, 'extra-level exponent')
        atoms = exits(q, c, A)[1]
        EH = sum(len(src) ** 2 for src in atoms.values() if len(src) > isqrt(isqrt(A)))
        drift = pnext['value'] - MU * p['value']
        residual = BH - MU * EH
        remainder = drift - residual
        require(
            Bhat - BH <= F(24, 7) * A * isqrt(isqrt(A)), 'light terminal components'
        )
        require(
            remainder <= F(17, 3) * A * A * T**J + F(24, 7) * A * isqrt(isqrt(A)),
            'each positive finite remainder has its own bound',
        )
        # Check the sharper intended theorem directly with exact fourth powers.
        require(
            remainder <= 0 or remainder**4 <= F(191, 21) ** 4 * A**5,
            'finite heavy-supplier consumer on this panel',
        )
        panel_constant = {(3, 1): 27, (3, -1): 2, (5, 1): 3}[q, c]
        require(
            residual <= 0 or residual**4 <= panel_constant**4 * A**5,
            'exact finite heavy-component certificate',
        )
        require(
            drift <= 0 or drift**4 <= panel_constant**4 * A**5,
            'exact finite potential certificate',
        )
        rows.append(
            dict(
                A=A,
                E=p['E'],
                J=J,
                H=p['H'],
                F=p['value'],
                nextF=pnext['value'],
                extra=extra,
                Bhat=Bhat,
                heavy_residual=residual,
                drift=drift,
                finite_bound_remainder=remainder,
            )
        )
    # A finite height is not a finite time: this witness is in the old cohort.
    if (q, c) == (3, 1):
        x = 27
        steps = 0
        while x < 512:
            x = x // 2 if x % 2 == 0 else (q * x + c) // 2
            steps += 1
        require((x, steps) == (593, 21), 'long-clock first-exit witness')
    return dict(
        q=q,
        c=c,
        source_cutoff=4096,
        rows=rows,
        finite_panel_constant={(3, 1): 27, (3, -1): 2, (5, 1): 3}[q, c],
        final_potential=potentials[4096],
    )
