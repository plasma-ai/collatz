"""Finite nested banks and the complete source-28 tail optimum.

Finite plateaus are not certificates of infinite stabilization; the theorem
has a separate proof. All inputs are deterministic ordinary seeds and cuts.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import combinations
from math import gcd

from .checks import require
from .cosets import image
from .local_limits import hist, vp
from .singleton import split_basis


def actual_trace(z0):
    z, seen, T = (z0, set(), 0)
    while z not in seen:
        seen.add(z)
        z = 3 * z // 2 if z % 2 == 0 else (z + 1) // 2
        T += 1
        require(T < 10000, 'exact check: T < 10000')
    require(z in (2, 3), 'exact check: z in (2, 3)')
    h = hist(z0, T + 3)
    depths = [vp(z, 2) for z in h[0]]
    pd = [
        t
        for t in range(T - 1)
        if depths[t] <= 3
        and all(
            (
                3 * depths[s] - 2 * (s - t) <= 3 * depths[t]
                for s in range(t, len(depths))
            )
        )
    ]
    return (h, pd)


def select(h, pd):
    best = None
    for i, j in combinations(pd, 2):
        k = vp(h[0][i] - h[0][j], 2)
        groups = {}
        for t in pd:
            if t <= j:
                continue
            kp = vp(h[0][j] - h[0][t], 2)
            if kp > k:
                groups.setdefault(kp, []).append(t)
        for kp, tails in groups.items():
            if len(tails) >= 2 and (best is None or len(tails) > len(best[-1])):
                best = (i, j, k, kp, tails)
    require(best, 'exact check: best')
    return best


def data(h, ts):
    N = max(ts)
    z = [h[0][t] for t in ts]
    a = [h[2][t] * 2 ** (N - t) for t in ts]
    gz = gcd(*(v - z[0] for v in z[1:]))
    minors = [
        (z[j] - z[i]) * (a[k] - a[i]) - (z[k] - z[i]) * (a[j] - a[i])
        for i, j, k in combinations(range(len(ts)), 3)
    ]
    delta = gcd(*minors)
    require(delta and delta % gz == 0, 'exact check: delta and delta % gz == 0')
    return dict(d=delta // gz, g=gz)


def run(z0):
    h, pd = actual_trace(z0)
    i, j, k, kp, tails = select(h, pd)
    tails = tails[:14]
    records = []
    for n in range(2, len(tails) + 1):
        ts = [i, j] + tails[:n]
        full, deleted = (data(h, ts), data(h, ts[1:]))
        d, dd, g, gd = (full['d'], deleted['d'], full['g'], deleted['g'])
        require(d % 2 == dd % 2 == 1, 'exact check: d % 2 == dd % 2 == 1')
        require(gd * dd % (g * d) == 0, 'exact check: gd * dd % (g * d) == 0')
        q = gd * dd // (g * d)
        require(vp(q, 2) == kp - k, 'exact check: vp(q, 2) == kp - k')
        d_again, basis = split_basis(h, ts)
        require(d_again == d, 'exact check: d_again == d')
        r = basis[0][0] % q
        require(r % 2 ** (kp - k) == 0, 'exact check: r % 2 ** (kp - k) == 0')
        N = max(ts)
        rec = dict(size=len(ts), N=N, d=d, deleted_d=dd, g=g, deleted_g=gd, q=q, r=r)
        if records:
            old = records[-1]
            require(
                old['d'] % d
                == old['deleted_d'] % dd
                == old['g'] % g
                == old['deleted_g'] % gd
                == 0,
                "exact check: old['d'] % d == old['deleted_d'] % dd == old['g'] % g == old['deleted_g'] % gd == 0",
            )
            if all((rec[t] == old[t] for t in ('d', 'deleted_d', 'g', 'deleted_g'))):
                require(q == old['q'], "exact check: q == old['q']")
                step = N - old['N']
                require(
                    (2**step * r - old['r']) % q == 0,
                    "exact check: (2 ** step * r - old['r']) % q == 0",
                )
                e = kp - k
                qo = q >> e
                require(
                    r >> e == (old['r'] >> e) * pow(2**step, -1, qo) % qo
                    if qo > 1
                    else r == 0,
                    "exact check: r >> e == (old['r'] >> e) * pow(2 ** step, -1, qo) % qo if qo > 1 else r == 0",
                )
                rec['plateau_from_previous'] = True
        records.append(rec)
    return dict(
        z0=z0,
        pd_cut_count=len(pd),
        fixed_cuts=[i, j],
        contacts=[k, kp],
        tail_cuts=tails,
        records=records,
    )


def plateau_optimum():
    h, _ = actual_trace(28)
    ts = [5, 7, 23, 44, 52]
    d, basis = split_basis(h, ts)
    require(d == 81, 'exact check: d == 81')
    a = 243
    W = [2**48 * 243, 2**48 * 76]
    q, r = (18, basis[0][0] % 18)
    require(r == 2, 'exact check: r == 2')
    require(
        image(h, ts, basis[0], 2)
        == [a + basis[0][0] * W[0], -28 * a + basis[0][0] * W[1]],
        'exact check: image(h, ts, basis[0], 2) == [a + basis[0][0] * W[0], -28 * a + basis[0][0] * W[1]]',
    )
    require(
        [J for J in range(84) if pow(2, J, 9) == 2 and (1 + pow(2, 48 + J, 5)) % 5 == 0]
        == [],
        'exact check: [J for J in range(84) if pow(2, J, 9) == 2 and (1 + pow(2, 48 + J, 5)) % 5 == 0] == []',
    )
    pure = []
    for ell in range(3):
        J = 64 + 84 * ell
        y = -(2**J)
        require((y - r) % q == 0, 'exact check: (y - r) % q == 0')
        A, B = (a + y * W[0], -28 * a + y * W[1])
        require(gcd(A, B) == 215, 'exact check: gcd(A, B) == 215')
        require(
            (28 * A + B) // 215 == -(2 ** (53 + J)),
            'exact check: (28 * A + B) // 215 == -2 ** (53 + J)',
        )
        ratio = Q(2 ** (53 + J), (abs(A) + abs(B)) // 215)
        require(ratio < Q(6880, 319), 'exact check: ratio < Q(6880, 319)')
        pure.append(dict(J=J, primitive_precision=53 + J, content=215, ratio=ratio))
    require(Q(28, 3) < Q(6880, 319), 'exact check: Q(28, 3) < Q(6880, 319)')
    return dict(
        z0=28, times=ts, q=q, r=r, a=a, W=W, supremum=Q(6880, 319), examples=pure
    )
