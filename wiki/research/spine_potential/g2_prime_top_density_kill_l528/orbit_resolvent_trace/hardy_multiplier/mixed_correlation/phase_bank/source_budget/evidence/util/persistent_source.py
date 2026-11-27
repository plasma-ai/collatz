"""Exact ingredients of the persistent halving-prefix mass lower bound.

The all-N lower bound is proved in the L4821 proof by Cauchy-Schwarz
on each spatial circle and an exact periodic-tail denominator.  No
quadrature, sampled phase, or finite orbit limit decides the theorem.
"""

from budget_paths import require
from collections import Counter, defaultdict
import scale_dissipation as p


def clean(poly):
    return {key: value for key, value in poly.items() if value}


def moments(m):
    sums = defaultdict(Counter)
    for i in range(m):
        for j in range(m):
            sums[(1 << m - i) + (1 << m - j)][i + j] += 1
    require(
        all((len(v) == 1 for v in sums.values())),
        "persistent_source: all((len(v) == 1 for v in sums.values()))",
    )
    fourth = sum((sum(v.values()) ** 2 for v in sums.values()))
    require(fourth == 2 * m * m - m, "persistent_source: fourth == 2 * m * m - m")
    return dict(
        length=m, second=m, fourth=fourth, fourth_moment_independent_of_time_phase=True
    )


def tail_identity(cycle, L):
    period = len(cycle)
    R = Counter({(t, cycle[t % period]): 1 for t in range(L)})
    lhs = Counter(R)
    for (t, x), v in R.items():
        lhs[t + period, x] -= v
    rhs = Counter({(t, cycle[t]): 1 for t in range(period)})
    for t in range(period):
        rhs[L + t, cycle[(L + t) % period]] -= 1
    require(clean(lhs) == clean(rhs), "persistent_source: clean(lhs) == clean(rhs)")
    return dict(period=period, length=L, numerator_term_bound=2 * period)


def run():
    out = dict(moments=[], tails=[], completed_sources=[])
    for m in [1, 2, 3, 8, 32, 127, 128, 200, 256]:
        out["moments"].append(moments(m))
    for a, c, cycle in [(3, 1, [1, 2]), (3, -1, [1]), (5, 1, [1, 3, 8, 4, 2])]:
        require(
            all(
                (
                    p.step(cycle[t], a, c) == cycle[(t + 1) % len(cycle)]
                    for t in range(len(cycle))
                )
            ),
            "persistent_source: all((p.step(cycle[t], a, c) == cycle[(t + 1) % len(cycle)] for t in range(len(cycle))))",
        )
        for L in [0, 1, 2, 3, 4, 5, 16, 127, 128, 257, 1000]:
            row = tail_identity(cycle, L)
            row.update(a=a, c=c)
            out["tails"].append(row)
        for m in [8, 32, 128]:
            n = 2**m
            xs, K, period = p.complete(n, a, c)
            require(
                xs[:m] == [2 ** (m - t) for t in range(m)],
                "persistent_source: xs[:m] == [2 ** (m - t) for t in range(m)]",
            )
            full = p.orbit(n, m + 2 * len(cycle) + 1, a, c)
            require(
                full[m:] == [cycle[t % len(cycle)] for t in range(len(full) - m)],
                "persistent_source: full[m:] == [cycle[t % len(cycle)] for t in range(len(full) - m)]",
            )
            out["completed_sources"].append(
                dict(a=a, c=c, halving_length=m, seed=str(n), cycle=cycle)
            )
    for m in [8, 32, 128, 202, 256]:
        require(m % 2 == 0, "persistent_source: m % 2 == 0")
        n = (2**m - 1) // 3
        xs = p.orbit(n, m + 5)
        require(
            xs[1 : m + 1] == [2 ** (m - t) for t in range(1, m + 1)],
            "persistent_source: xs[1:m + 1] == [2 ** (m - t) for t in range(1, m + 1)]",
        )
        require(
            xs[m:] == [1, 2, 1, 2, 1], "persistent_source: xs[m:] == [1, 2, 1, 2, 1]"
        )
    out["proved_bound"] = (
        "For 3x+1, n=2^m, m>=128, every N>=m: M_N >= (1/12) log(1+m/8)."
    )
    out["odd_bound"] = (
        "For n=(2^m-1)/3, even m>=202, every N>=m: M_N >= (1/12) log(1+(m-1)/8)."
    )
    return out
