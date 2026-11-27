"""Exact source precision and root geometry; no cofinal upper estimate.

Default: five actual-map controls through normal cut 24, 300 dyadic
Hermite lattices, and sparse finite-prefix examples through order 20.
The --quick run uses cuts through 12 and 30 random lattices.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd
from random import Random

from util import core as c

from tools import evidence_parser


def actual_cases(limit):
    for seed, a, eta in ((27, 3, 1), (97, 3, 1), (7, 5, 1), (17, 3, -1), (5, 3, -1)):
        bank = (a - 2) * seed + eta
        f, clock, states = c.orbit_source(seed, 2 * limit + 2, a, eta)
        w = c.current(f, a, bank)
        partial = F(0)
        for m in range(len(f)):
            partial += F(f[m]) * F(2, a) ** m
            c.check(
                w[m] == 2 ** clock[m] * states[m],
                'current-value integrality and entire even clock',
            )
            c.check(
                bank + partial == F(2 ** (m + clock[m]) * states[m], a**m),
                'original-bank full-source identity',
            )
        for n in range(1, limit + 1):
            if not c.hankel(f, n):
                continue
            kernel, images, metric, sat = c.lattice(f, n, a)
            root_multiplier, g, selected, minimum2 = c.root_geometry(
                *sat, metric, bank, a
            )
            precision = 2 * n + clock[n - 1]
            c.check(
                g % 2**precision == 0,
                'actual values retain the elementary source precision',
            )
            for row in ((sat[0], sat[1]), (0, sat[2])):
                c.check(
                    (row[0] * bank + row[1]) % 2**precision == 0,
                    'each saturated generator has source precision',
                )
            p, actual_multiplier, _, _ = c.root_polynomial(f, n, a, bank)
            c.check(
                actual_multiplier == root_multiplier,
                'root denominator equals Hermite root multiplier',
            )
            c.check(
                c.image(p, c.convolution(p, f, n + 1), n, a) == (1, -bank),
                'unique root lift',
            )
            lift = (
                c.qm([selected])
                * images.inv()
                * c.qm(
                    [[int(kernel[i, ell]) for ell in range(n + 1)] for i in range(2)]
                )
            )
            paid = [c.fq(lift[0, ell]) for ell in range(n + 1)]
            cost = sum(abs(x) * 2**ell * a ** (n - ell) for ell, x in enumerate(paid))
            c.check(cost**2 <= (n + 1) * minimum2, 'weighted one-norm comparison')
            if eta == 1:
                price = bank + sum(F(f[m]) * F(2, a) ** m for m in range(n + 1))
                c.check(
                    cost * price >= 2**precision, 'paid positive original-bank ceiling'
                )
                c.check(
                    cost * states[n - 1] > a ** (n - 1) * 2**n,
                    'paid current-value ceiling',
                )
            if seed == 97 and n == 24:
                c.check(
                    sat == (1, 885443715538058477470, 2**70),
                    'retained source-index counterexample lattice',
                )
                c.check(
                    c.v2(sat[1] + bank) == 68 and precision == 60,
                    'image index is not actual value precision',
                )
        if a == 5:
            c.check(bank % 3 == 1, 'multiplier-five chart admissibility')


def sparse_cases(limit):
    for a in (3, 5):
        for n in range(2, limit + 1):
            f = [0] * (2 * n + 1)
            f[n] = 1
            _, _, metric, sat = c.lattice(f, n, a)
            reduced = c.gauss([[a * sat[0], a * sat[1]], [0, sat[2]]], metric)
            guarded = reduced[0] if reduced[0][1] % a else reduced[1]
            c.check(
                c.quadratic(guarded, guarded, metric) == a ** (2 * n),
                'sparse exact guarded minimum',
            )
            c.check(
                (sat[0] * sat[2]) ** 2 * c.fq(metric.det()) == (2 * a) ** (2 * n),
                'sparse exact area',
            )
            c.check(sat[0] * sat[2] == 4**n, 'sparse complete odd image index')
            if a == 3:
                r = -pow(3**n, -1, 2 ** (n + 1)) % 2 ** (n + 1)
                seed = 2**n * r - 1
                x = seed
                observed = []
                for _ in range(2 * n + 1):
                    bit = x % 2
                    observed.append(bit)
                    x = (3 * x + 1) // 2 if bit else x // 2
                c.check(
                    observed == [1] * n + [0] + [1] * n,
                    'sparse least positive realizer',
                )
                c.check(
                    F(3 * (2 * 3 ** (n - 1) * r), 2**n) == 2 * r * F(3, 2) ** n,
                    'exponential finite-duality gap',
                )


def main():
    args = evidence_parser(__doc__).parse_args()
    actual_cases(12 if args.quick else 24)
    sparse_cases(8 if args.quick else 20)
    rng = Random(3350)
    for _ in range(30 if args.quick else 300):
        alpha, gamma = 2 ** rng.randrange(8), 2 ** rng.randrange(8)
        beta, bank = rng.randrange(gamma), rng.randrange(1, 1000)
        u, v = rng.randrange(-10, 11), rng.randrange(-10, 11)
        metric = c.qm([[u * u + 1, u * v], [u * v, v * v + 1]])
        c.root_geometry(alpha, beta, gamma, metric, bank, rng.choice((3, 5)))
        c.check(gcd(alpha * bank + beta, gamma) > 0, 'root ideal is nonzero')
    return c.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
