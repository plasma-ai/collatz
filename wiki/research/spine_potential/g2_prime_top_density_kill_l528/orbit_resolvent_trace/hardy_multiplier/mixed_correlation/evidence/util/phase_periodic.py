"""Original-graph polynomial checks of the uniform periodic control repair."""

from phase_guard import require
from collections import Counter
from fractions import Fraction
from phase_orbits import orbit, complete, full_pd


def run():
    configs = [
        ('one', 1, 3, 1),
        ('source16', 16, 3, 1),
        ('source18', 18, 3, 1),
        ('source27', 27, 3, 1),
        ('n_j', (4**8 - 1) // 3, 3, 1),
        ('power', 2**14, 3, 1),
        ('signed_cycle', 5, 3, -1),
        ('quinary_cycle', 13, 5, 1),
    ]
    out = []
    for name, n, a, c in configs:
        base, K, p = complete(n, a, c)
        C = K + 2 * p + 1
        rows = []
        for N in [16, 64, 256]:
            xs = orbit(n, max(N + 2, len(base)), a, c)
            starts = full_pd(xs, K, p, V=6)
            for r in range(9):
                lam = Fraction(1, 4**r)
                if 1 << r < p or N < K + (1 << r) + 2 * p:
                    cost = Fraction(N * lam, 1 + N * lam)
                    kind = 'constant'
                else:
                    L = (1 << r) // p
                    for j in range(1, L + 1):
                        h = j * p
                        require(
                            sum((t + h < N and xs[t + h] == xs[t] for t in starts))
                            >= 2,
                            'sum((t + h < N and xs[t + h] == xs[t] for t in starts)) >= 2',
                        )
                    prod = Counter()
                    for t, x in enumerate(xs[:N]):
                        prod[t, x] += L
                        for j in range(1, L + 1):
                            prod[t + j * p, x] -= 1
                    energy = Fraction(sum((v * v for v in prod.values())), (L + 1) ** 2)
                    require(
                        energy <= K + Fraction(2 * p * L, 3),
                        'energy <= K + Fraction(2 * p * L, 3)',
                    )
                    cost = Fraction(1, L + 1) + lam * energy
                    kind = 'Fejer'
                require(cost <= Fraction(C, 1 << r), 'cost <= Fraction(C, 1 << r)')
                rows.append(dict(N=N, r=r, kind=kind, cost=str(cost)))
        out.append(dict(name=name, preperiod=K, period=p, C=C, rows=rows))
    return out
