"""Exact normalized source-3 full-return overrun.

Run from the repository root with uv run --no-sync python -O and this
file's repository-relative path. Default and --quick agree. Exact rational
pairs represent A+B*beta, beta^2=3*beta-1. Finite full products at cuts
2 and 5 and full geometric tails at eight named cuts are checked. Standard
library and tools only; under ten seconds and 100 MiB; writes nothing.
The all-M statement additionally uses the mathematical trajectory proof.
"""

from fractions import Fraction as Q

from tools import Checker, evidence_parser


def orbit(length):
    n = 3
    xs = []
    for _ in range(length):
        xs.append(n)
        n = (3 * n + 1) // 2 if n % 2 else n // 2
    return xs


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def prod(x, y):
    return (x[0] * y[0] - x[1] * y[1],
            x[0] * y[1] + x[1] * y[0] + 3 * x[1] * y[1])


def power(x, k):
    z = Q(1), Q(0)
    for _ in range(k):
        z = prod(z, x)
    return z


def complete_energy(xs):
    """Sum all finite rows and the exact infinite geometric tail."""
    inverse = Q(7, 5), Q(-3, 5)
    energy = inverse
    for k in range(len(xs)):
        row = {}
        for t, x in enumerate(xs[:k + 1]):
            exponent = x + 2 * (k - t)
            row[exponent] = add(row.get(exponent, (Q(0), Q(0))),
                                power((Q(0), Q(-1)), k - t))
        value = Q(0), Q(0)
        for coefficient in row.values():
            value = add(value, prod(coefficient, coefficient))
        if k == len(xs) - 1:
            value = prod(value, inverse)
        energy = add(energy, value)
    return energy


def polynomial_energy(xs):
    """Direct bidisk multiplication, retaining every terminal coefficient."""
    h = {(k, 2 * k): power((Q(0), Q(-1)), k) for k in range(8)}
    hf = {}
    for (k, exponent), coefficient in h.items():
        for t, x in enumerate(xs):
            key = k + t, exponent + x
            hf[key] = add(hf.get(key, (Q(0), Q(0))), coefficient)
    energy = Q(0), Q(0)
    for coefficient in list(h.values()) + list(hf.values()):
        energy = add(energy, prod(coefficient, coefficient))
    return energy, max(t for t, _ in hf)


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    lo = Q(3819660112501051517, 10 ** 19)
    hi = Q(3819660112501051518, 10 ** 19)
    checker.check("rational isolating interval for the smaller root beta",
                  0 < lo < hi < 1 and lo * lo - 3 * lo + 1 > 0
                  and hi * hi - 3 * hi + 1 < 0)
    for length, target in ((2, (-317808, 832039)), (5, (-744192, 1948336))):
        energy, last_time = polynomial_energy(orbit(length))
        bounds = sorted((energy[0] + lo * energy[1], energy[0] + hi * energy[1]))
        side = bounds[1] < 3 if length == 2 else bounds[0] > 6
        checker.check(f"cut {length} complete polynomial product and strict energy side",
                      energy == target and last_time == length + 6 and side)
        if length == 2:
            factored = prod((Q(3), Q(-1)),
                            add((Q(1), Q(0)), power((Q(0), Q(1)), 16)))
            checker.check("cut two independent factorization and rational enclosure",
                          energy == factored and Q(2618033, 10 ** 6) < bounds[0]
                          and bounds[1] < Q(2618035, 10 ** 6))
    for length in (2, 3, 4, 5, 6, 10, 25, 70):
        xs = orbit(length)
        counts = [sum(xs[t + lag] - xs[t] == 2 * lag
                      for t in range(length - lag)) for lag in range(1, length)]
        target = Q(7 * length + 1, 5), Q(1 - 3 * length, 5)
        checker.check(f"cut {length} unique matching pair and complete rational tail",
                      counts == [1] + [0] * (length - 2)
                      and complete_energy(xs) == target)
    checker.check("literal complete return and subsequent period two",
                  orbit(10) == [3, 5, 8, 4, 2, 1, 2, 1, 2, 1])
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
