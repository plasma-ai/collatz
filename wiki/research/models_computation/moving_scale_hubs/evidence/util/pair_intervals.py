"""Exact finite minimum for arbitrary bounded scalar quadratic weights."""

from __future__ import annotations

from fractions import Fraction as F

from .pair_resolvent import MU, exits


def require(ok, why):
    if not ok:
        raise ValueError(why)


def compute():
    output = []
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        scales = [256, 512, 1024, 2048, 4096]
        energies = []
        for A in scales:
            _, atoms, _ = exits(q, c, A)
            energies.append(sum(len(s) ** 2 for s in atoms.values()))
        K = F(0)
        witness = None
        for i, A in enumerate(scales):
            for j in range(i + 1, len(scales)):
                r = j - i
                den = A * (MU**r - 2**r) / (MU - 2)
                candidate = (energies[j] - 4 * MU**r * energies[i]) / den
                if candidate > K:
                    K = candidate
                    witness = [A, scales[j]]
        prices = []
        for i, A in enumerate(scales):
            value = max(
                MU ** (-(j - i)) * energies[j]
                - K * A / (MU - 2) * (1 - (2 / MU) ** (j - i))
                for j in range(i, len(scales))
            )
            require(energies[i] <= value <= 4 * energies[i], 'bounded potential')
            prices.append(value)
        for i in range(len(scales) - 1):
            require(
                prices[i + 1] <= MU * prices[i] + K * scales[i],
                'coherent finite quadratic drift',
            )
        row = dict(
            q=q,
            c=c,
            finite_optimal_QP_K=str(K),
            decimal=float(K),
            witness=witness,
            scalar_weights=[str(v / E) for v, E in zip(prices, energies)],
        )
        if (q, c) == (3, 1):
            require(
                F(500183, 5824) == K and witness == [512, 4096],
                'active optimal constraint',
            )
        else:
            require(K == 0, 'native finite zero-cost fit')
        output.append(row)
    return output
