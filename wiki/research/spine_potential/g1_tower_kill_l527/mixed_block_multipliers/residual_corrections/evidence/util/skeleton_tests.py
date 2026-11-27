"""Scope tests for formal checkpoint schedules and bounded gaps.

The private-prime test is in exact_tests.py. These are formal schedules,
not claims that one positive integer realizes an infinite word.
"""

from fractions import Fraction as Q
import math


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


def kappa_window(L, kappa):
    u = 3 * L
    depths = []
    while u > kappa:
        d = (u - 3) // 5
        u -= 2 * d + 2
        depths.append(d)
    return depths


def tower_runs(count):
    runs = []
    for i in range(1, count + 1):
        L = 2 ** (i + 4)
        runs.extend(reversed(kappa_window(L, 25 * (i + 1))))
        runs.append(L)
    return [(d, 1) for d in runs]


def wr_runs(count):
    d = 24
    out = []
    for _ in range(count):
        out.append((d, (3 * d + 9) // 10))
        d = (6 * d + 4) // 5
    return out


def schedule_test(pairs):
    starts, odd_before = ([], [])
    t = o = 0
    for d, g in pairs:
        starts.append(t)
        odd_before.append(o)
        t += d + g
        o += d
    allowance = max(
        (Q(t + d) - Q(19, 12) * o for t, o, (d, g) in zip(starts, odd_before, pairs))
    )
    power = math.ceil(allowance) + 1
    value = Q(2**power)
    mus = []
    min_mu = float("inf")
    for d, g in pairs:
        core = value / 2**d
        need(core >= 1, "positive real core budget")
        mu = math.log2(core.numerator) - math.log2(core.denominator)
        mus.append(mu)
        min_mu = min(min_mu, mu)
        next_value = (value * Q(3, 2) ** d + (2**g - 1)) / 2**g
        need(
            next_value * 2**g == value * Q(3, 2) ** d + 2**g - 1,
            "complete pure-even gap toll",
        )
        value = next_value
    records = []
    scores = [3 * d - 2 * t for t, (d, g) in zip(starts, pairs)]
    anchors = [j for j in range(len(pairs) - 1) if scores[j] >= max(scores[j + 1 :])]
    for j, k in zip(anchors, anchors[1:]):
        a = pairs[j][0]
        e = starts[k] - starts[j] - a
        clearance = 3 * pairs[k][0] - 2 * e
        if clearance <= 0:
            continue
        ell = (5 * a - clearance) // 5 + 1
        b = a - ell + 1
        eps = scores[j] - 5 * (ell - 1) - scores[k]
        need(1 <= ell <= a and b >= 1 and (0 <= eps <= 4), "finite chain selection")
        need(3 * pairs[k][0] == 5 * b + 2 * e - eps, "finite selected skeleton")
        allowance = (5 * ell - 1 - (5 - 3 * math.log2(3)) * (a + e)) / 3
        change = mus[k] - mus[j]
        need(change <= allowance + 1e-08, "PC allowance diagnostic")
        records.append(
            dict(
                a=a,
                next_a=pairs[k][0],
                gap=e,
                length=ell,
                core_log2=mus[j],
                next_core_log2=mus[k],
                mu_change=change,
                pc_upper=allowance,
            )
        )
    return dict(
        runs=len(pairs),
        length=t,
        initial_shifted_power=power,
        min_core_log2=min_mu,
        tested_pairs=len(records),
        first_pairs=records[:4],
        last_pairs=records[-3:],
    )


def main():
    need(2**19 < 3**12 and 3**200 < 2**317, "logarithm bracket")
    a, h = (1000, 1)
    heads, depths = ([], [])
    for _ in range(40):
        heads.append(h)
        depths.append(a)
        ell = a // 20 + 1
        b = a - ell + 1
        rhs = 5 * b + 2
        an = rhs // 3
        eps = rhs - 3 * an
        need(0 <= eps <= 4 and 3 * an >= Q(3, 2) * 3 * a, "geometric first test")
        h += a + 1
        a = an
    ratios = [str(Q(heads[k + 2], heads[k])) for k in range(5, 35)]
    need(
        all((Q(heads[k + 2], heads[k]) > Q(317, 200) for k in range(5, 35))),
        "two-run clusters fail to cross the rational L823 ceiling",
    )
    out = dict(
        wr=schedule_test(wr_runs(32)),
        tower=schedule_test(tower_runs(8)),
        bounded_gap=dict(
            gap=1,
            tested_cluster_count=len(ratios),
            last_two_run_ratio=ratios[-1],
            comment="scope match only; no new use of the imported theorem",
        ),
    )
    return out
