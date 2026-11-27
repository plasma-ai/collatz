"""Exact microperiod jump matrices and actual-pd tests of refined selectors."""

import math
from fractions import Fraction as F

from .refined_targets import H, need
from .refined_transport import data, lower, normalize, report, shifted
from .source_orbits import orbit, pd_times


def profiles(m):
    boundaries = sorted({F(1), F(3)} | {3 / H(s) for s in range(1, m + 1)})
    for l, r in zip(boundaries, boundaries[1:]):
        x = (l + r) / 2
        exps = []
        for s in range(m + 1):
            k = 0
            while 3**k < 2**s:
                k += 1
            exps.append(k - int(H(s) * x >= 3))
        yield x, exps


def exact_jumps(m):
    count = 0
    for x, a in profiles(m):
        D = 2**m
        n = [3 ** a[s] * 2 ** (m - s) for s in range(m + 1)]
        need(len(set(n)) == len(n), 'distinct integer frequencies')
        need(all(F(D, 3) <= ns < 3 * D for ns in n), 'comparable frequencies')
        need(all(a[s] <= a[s + 1] <= a[s] + 1 for s in range(m)), 'clock monotonicity')
        need(all(a[s + 2] > a[s] for s in range(m - 1)), 'plateau length at most two')
        jump_columns = []
        for s, ns in enumerate(n):
            at = F(1, ns)
            gaps = []
            for nj in n:
                y = nj * at
                if y.denominator == 1:
                    gaps.append(F(1, nj))
                else:
                    gaps.extend(((y - math.floor(y)) / nj, (math.ceil(y) - y) / nj))
            eps = min(gaps) / 4
            jump = [
                math.floor(nj * (at + eps)) - math.floor(nj * (at - eps)) for nj in n
            ]
            need(
                jump == [int(nj % ns == 0) for nj in n],
                'literal jump equals divisibility',
            )
            expected = [
                int(j == s or (j == s - 1 and a[j] == a[s])) for j in range(m + 1)
            ]
            need(
                jump == expected,
                'only a predecessor on the same plateau can share jump',
            )
            jump_columns.append(jump)
        for s in range(m + 1):
            column = jump_columns[s][:]
            if s and a[s - 1] == a[s]:
                column = [v - u for v, u in zip(column, jump_columns[s - 1])]
            need(
                column == [int(j == s) for j in range(m + 1)],
                'unit target with at most two jumps',
            )
            count += 1
    return count


def actual(seed, m, h):
    xs = orbit(seed)
    D = data('collatz', seed, len(xs) - 1)
    L = normalize(D)
    low, _ = lower(D, L, h)
    eligible = [
        t
        for t in sorted(pd_times(xs))
        if t + m < len(xs) - 6 and min(L['a'][t : t + m + 1]) >= h
    ]
    groups = {}
    for t in eligible:
        profile = tuple(L['O'][t + s] - L['O'][t] for s in range(m + 1))
        col = tuple(low['u'][t + s] for s in range(m + 1))
        groups.setdefault(profile, []).append((t, col))
    best = None
    for profile, cols in groups.items():
        # Exact same-profile rows use minimal alignment lambda=1.
        same_prefix = {}
        for t, col in cols:
            key = col[:m]
            for u, old in same_prefix.get(key, []):
                delta = col[m] - old[m]
                if abs(delta) not in (1, 3):
                    continue
                gamma = [1, -1]
                starts = [t, u]
                f0, _ = shifted(D, low, starts, gamma, 0, 0)
                fm, _ = shifted(D, low, starts, gamma, 0, m)
                need(f0[2] == 0 and fm[2] == delta, 'actual zero prefix and failure')
                image = report(*fm, D['vals'][0], max(starts) + m)
                candidate = dict(
                    starts=starts,
                    gamma=gamma,
                    profile=profile,
                    first=delta,
                    source_nonzero=bool(f0[0]),
                    image=image,
                )
                if best is None or image['surplus'] > best['image']['surplus']:
                    best = candidate
            same_prefix.setdefault(key, []).append((t, col))
    return dict(
        seed=seed, m=m, h=h, eligible=len(eligible), profiles=len(groups), selector=best
    )


def run():
    jump_checks = sum(exact_jumps(m) for m in (1, 2, 3, 4, 8, 16, 32))
    rows = [
        actual(seed, m, h)
        for seed in (27, 77671, 837799)
        for m in (2, 4, 8)
        for h in (0, 2)
    ]
    result = dict(exact_unit_targets=jump_checks, actual_pd_cases=rows)
    return result
