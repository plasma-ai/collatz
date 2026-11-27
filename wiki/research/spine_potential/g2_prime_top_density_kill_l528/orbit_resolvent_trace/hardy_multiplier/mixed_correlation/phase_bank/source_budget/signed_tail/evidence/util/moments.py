"""Exact resolvent checks behind the sharpened two-moment log bound."""

from tail_paths import require
from fractions import Fraction as Q
import random


def moments(points):
    require(sum((p for x, p in points)) == 1, 'sum((p for x, p in points)) == 1')
    return (sum((p * x for x, p in points)), sum((p * x * x for x, p in points)))


def run():
    rng = random.Random(12477)
    checked = 0
    for _ in range(100):
        xs = [rng.randrange(0, 100) for _ in range(7)]
        ps = [rng.randrange(1, 30) for _ in xs]
        denom = sum(ps)
        points = [(Q(x), Q(p, denom)) for x, p in zip(xs, ps)]
        mu, E = moments(points)
        for lam in [Q(1), Q(1, 4), Q(1, 64), Q(1, 1024)]:
            kappa = sum((p * lam * x / (1 + lam * x) for x, p in points))
            lower = lam * mu * mu / (mu + lam * E)
            require(kappa >= lower, 'kappa >= lower')
            checked += 1
    indistinguishable = []
    for N in [4, 16, 64, 1024]:
        a = [(Q(0), 1 - Q(2, N)), (Q(N * N, 2), Q(2, N))]
        b = [(Q(N, 2), 1 - Q(1, 2 * N - 3)), (Q(N * (N - 1)), Q(1, 2 * N - 3))]
        require(
            moments(a) == moments(b) == (N, Q(N**3, 2)),
            'moments(a) == moments(b) == (N, Q(N ** 3, 2))',
        )
        require(
            max((x for x, p in a + b)) <= N * N, 'max((x for x, p in a + b)) <= N * N'
        )
        indistinguishable.append(
            dict(
                N=N,
                mean=N,
                second=str(Q(N**3, 2)),
                low_mass=str(Q(2, N)) + ' * log(1+N^2/2)',
                high_mass_lower=str(1 - Q(1, 2 * N - 3)) + ' * log(1+N/2)',
            )
        )
    out = dict(
        resolvent_checks=checked,
        same_moment_examples=indistinguishable,
        sharpened_bound='M >= (N^2/E) log(1+E/N)',
        collision_free_bound='M >= N/(2N-1) log(2N)',
    )
    return out
