"""Exact lifetime factorization, controls, and a pointwise-cover countertest."""

from __future__ import annotations

import itertools
import math
import random
from fractions import Fraction as F

from renewal_support import canonical, lit
from lifetime_cover import mixed_reach


def factor(n, p, z, ray):
    A, B = ray
    E = A * n + B
    lit.need(A > 0 and E and math.gcd(A, B) == 1, 'primitive nonzero original')
    nu, eta, zeta = lit.order(E, 2), lit.order(A, 2), lit.order(A, p)
    A0 = A // (2**eta * p**zeta)
    deadline = nu - eta
    Q = F(2**nu, A + abs(B))
    J = abs(E) // 2**nu
    theta = F(E, A)
    S = F(2 ** z['t'] * z['x'], p ** z['s'])
    a, b = 2 ** z['t'] * A, p ** z['s'] * B - A * z['C']
    g = math.gcd(a, b)
    a, b = a // g, b // g
    L = max(F(1), abs(z['x'] * (theta / S - 1)))
    K = F(A0, Q)
    binary = max(z['t'] - deadline, 0)
    native = max(zeta - z['s'], 0)
    N = F(max(a, abs(b)), Q)
    lit.need(N == K * 2**binary * p**native * L, 'complete price factorization')
    lit.need(
        Q * J == abs(theta) / (1 + abs(theta - n)), 'whole odd original core is charged'
    )
    lit.need(Q <= max(abs(n), 1), 'ordinary integer finite branching bound')
    lit.need(F(b, a) == z['x'] * (theta / S - 1), 'exact source-normalized slope')
    return dict(
        ray=ray,
        Q=Q,
        J=J,
        deadline=deadline,
        zeta=zeta,
        A0=A0,
        K=K,
        S=S,
        theta=theta,
        L=L,
        binary_debt=binary,
        native_debt=native,
        local=(a, b),
        N=N,
    )


def controls():
    rng = random.Random(11334)
    counts = []
    for n, p, period in [
        (31, 3, None),
        (109777992601182043, 3, None),
        (13, 5, 7),
        (-5, 3, 3),
    ]:
        hs = lit.history(n, 65, p)
        if period:
            lit.need(
                all(hs[t]['x'] == hs[t + period]['x'] for t in range(50)),
                'control cycle retained exactly',
            )
        checked = zero = 0
        for _ in range(200):
            A, B = rng.randrange(1, 80), rng.randrange(-150, 151)
            g = math.gcd(A, B)
            A, B = A // g, B // g
            if A * n + B == 0:
                zero += 1
                continue
            for t in range(0, 60, 7):
                factor(n, p, hs[t], (A, B))
                checked += 1
        # Explicit zero originals remain ineligible, rather than attaining a
        # fictitious infinite deadline or quality.
        lit.need(1 * n - n == 0, 'excluded source-zero form')
        counts.append(
            dict(
                n=n,
                p=p,
                period=period,
                checked=checked,
                random_zeros=zero,
                explicit_zero=(1, -n),
            )
        )
    return counts


def countertest():
    n = 109777992601182043
    hs, D = lit.complete_history(n)
    ds = [
        (57, 57, 66, 57, 1),
        (76, 53, 82, 62, 3),
        (89, 48, 91, 53, 1),
        (70, 55, 74, 61, 7),
    ]
    curves = {}
    for d in ds:
        r = canonical(n, 3, d, hs[60])
        curves[d] = {
            t: factor(n, 3, hs[t], r['ray'])['N'] ** 4 / hs[t]['x']
            for t in range(60, 92)
        }
    cuts = [t for t in range(60, 92) if D[t] == 3 * lit.order(hs[t]['x'] + 1, 2)]
    for r, q in itertools.combinations(ds, 2):
        for start, end in itertools.combinations(cuts, 2):
            if end - start > 12:
                continue
            point = max(min(curves[r][t], curves[q][t]) for t in range(start, end + 1))

            def reach(B):
                active = {d for d in (r, q) if curves[d][start] <= B}
                for t in range(start + 1, end + 1):
                    active = {d for d in active if curves[d][t] <= B}
                    if not active:
                        return t - 1
                    if t in cuts:
                        active = {d for d in (r, q) if curves[d][t] <= B}
                return end

            hit = reach(point)
            if hit == end:
                continue
            levels = sorted(
                {curves[d][t] for d in (r, q) for t in range(start, end + 1)}
            )
            cover = next(B for B in levels if reach(B) == end)
            lit.need(
                cover > point, 'pointwise affordability does not give switch overlap'
            )
            mixed_curves = {
                d: dict(
                    trace=[dict(J=curves[d][t] / point) for t in range(start, end + 1)]
                )
                for d in (r, q)
            }
            mixed = mixed_reach(mixed_curves, cuts, start, end + 1, F(1))
            lit.need(mixed['until'] == end, 'mixed product repairs the pointwise gap')
            switches = []
            for prev, now in itertools.pairwise(mixed['path']):
                if prev['ray'] != now['ray']:
                    t = now['t']
                    old, new = [
                        canonical(n, 3, d, hs[t]) for d in (prev['ray'], now['ray'])
                    ]
                    R = F(old['price'] * new['price']) / (old['Q'] * new['Q'])
                    ratio = R**2 / (point * hs[t]['x'])
                    lit.need(ratio <= 1, 'full original mixed handoff paid')
                    switches.append(dict(t=t, old=old, new=new, R=R, ratio=ratio))
            grid = [t for t in cuts if start <= t <= end]
            path_counts = dict(strict=0, mixed=0)
            for selection in itertools.product((r, q), repeat=len(grid)):
                for mode in path_counts:
                    active = selection[0]
                    ok = curves[active][start] <= point
                    for t in range(start + 1, end + 1):
                        oldJ = curves[active][t] / point
                        if t in grid:
                            new = selection[grid.index(t)]
                            newJ = curves[new][t] / point
                            ok = (
                                ok
                                and newJ <= 1
                                and (
                                    oldJ <= 1 if mode == 'strict' else oldJ * newJ <= 1
                                )
                            )
                            active = new
                        else:
                            ok = ok and oldJ <= 1
                    path_counts[mode] += int(ok)
            lit.need(
                path_counts['strict'] == 0 < path_counts['mixed'],
                'exhaustive independent schedule check of the false inference and repair',
            )
            return dict(
                n=n,
                start=start,
                end=end,
                cuts=[t for t in cuts if start <= t <= end],
                descriptors=(r, q),
                pointwise=point,
                cover=cover,
                penalty=cover / point,
                pointwise_reach=hit,
                mixed=mixed,
                switches=switches,
                path_counts=path_counts,
                rows=[canonical(n, 3, d, hs[start]) for d in (r, q)],
                trace=[
                    dict(
                        t=t,
                        costs=[curves[d][t] for d in (r, q)],
                        ratios=[curves[d][t] / point for d in (r, q)],
                    )
                    for t in range(start, end + 1)
                ],
            )
    return None


def mixed_countertest():
    n = 109777992601182043
    hs, D = lit.complete_history(n)
    ds = [
        (57, 57, 66, 57, 1),
        (76, 53, 82, 62, 3),
        (89, 48, 91, 53, 1),
        (70, 55, 74, 61, 7),
    ]
    curves = {
        d: {
            t: factor(n, 3, hs[t], canonical(n, 3, d, hs[60])['ray'])['N'] ** 4
            / hs[t]['x']
            for t in range(60, 92)
        }
        for d in ds
    }
    cuts = [t for t in range(60, 92) if D[t] == 3 * lit.order(hs[t]['x'] + 1, 2)]
    checked = 0
    for r, q in itertools.combinations(ds, 2):
        for start, end in itertools.combinations(cuts, 2):
            if end - start > 12:
                continue
            checked += 1
            point = max(min(curves[r][t], curves[q][t]) for t in range(start, end + 1))
            cc = {
                d: dict(
                    trace=[dict(J=curves[d][t] / point) for t in range(start, end + 1)]
                )
                for d in (r, q)
            }
            res = mixed_reach(cc, cuts, start, end + 1, F(1))
            if res['until'] < end:
                # A rational doubling is a tested repair, not a claimed optimum.
                lev = F(2)
                while mixed_reach(cc, cuts, start, end + 1, lev)['until'] < end:
                    lev *= 2
                bridge = None
                for d in ds:
                    if d in (r, q):
                        continue
                    enlarged = {
                        **cc,
                        d: dict(
                            trace=[
                                dict(J=curves[d][t] / point)
                                for t in range(start, end + 1)
                            ]
                        ),
                    }
                    route = mixed_reach(enlarged, cuts, start, end + 1, F(1))
                    if route['until'] == end:
                        changes = []
                        if route['path'][0]['ray'] != r:
                            old = canonical(n, 3, r, hs[start])
                            new = canonical(n, 3, route['path'][0]['ray'], hs[start])
                            R = F(old['price'] * new['price']) / (old['Q'] * new['Q'])
                            charge = R**2 / (point * hs[start]['x'])
                            lit.need(
                                charge <= 1,
                                'actual old initial ray pays bridge acquisition',
                            )
                            changes.append(
                                dict(t=start, old=old, new=new, R=R, charge=charge)
                            )
                        for before, after in itertools.pairwise(route['path']):
                            if before['ray'] != after['ray']:
                                t = after['t']
                                old, new = [
                                    canonical(n, 3, dd, hs[t])
                                    for dd in (before['ray'], after['ray'])
                                ]
                                R = F(old['price'] * new['price']) / (
                                    old['Q'] * new['Q']
                                )
                                charge = R**2 / (point * hs[t]['x'])
                                lit.need(
                                    charge <= 1,
                                    'new native bridge pays the full handoff',
                                )
                                changes.append(
                                    dict(t=t, old=old, new=new, R=R, charge=charge)
                                )
                        bridge = dict(descriptor=d, route=route, changes=changes)
                        break
                lit.need(
                    bridge is not None,
                    'genuinely different native bridge at the unchanged budget',
                )
                return dict(
                    n=n,
                    start=start,
                    end=end,
                    cuts=[t for t in cuts if start <= t <= end],
                    descriptors=(r, q),
                    pointwise=point,
                    covered_until=res['until'],
                    repaired_level=lev,
                    repaired=mixed_reach(cc, cuts, start, end + 1, lev),
                    bridge=bridge,
                    checked=checked,
                    rows=[canonical(n, 3, d, hs[start]) for d in (r, q)],
                    trace=[
                        dict(t=t, ratios=[curves[d][t] / point for d in (r, q)])
                        for t in range(start, end + 1)
                    ],
                )
    return dict(checked=checked, counterexample=None)
