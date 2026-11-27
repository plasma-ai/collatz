"""First-mismatch arithmetic and exact rank transport for binary source deletion."""

import json
from pathlib import Path
from util.source_cells import analyse, step


def v2(n):
    return (n & -n).bit_length() - 1


def rank_lt(row, t):
    ns = list(map(int, row['ns']))
    l0 = row['mus'][0] - row['ws'][0]
    lt = row['mus'][t] - row['ws'][t]
    return ns[t] ** 10 << lt < ns[0] ** 10 << l0


def paired(m, mult=3, add=1):
    k = m.bit_length() - 1
    lower = m - (1 << k)
    X, Y, ell, A, C = (m, lower, 0, 0, 0)
    while True:
        XX, a = step(X, mult, add)
        YY, b = step(Y, mult, add)
        if not (X - Y) * (1 << A) == mult**ell * (1 << k):
            raise AssertionError('(X - Y) * (1 << A) == mult ** ell * (1 << k)')
        if a != b:
            break
        C = mult * C + add * (1 << A)
        A += a
        ell += 1
        X, Y = (XX, YY)
    if not min(a, b) == k - A:
        raise AssertionError('min(a, b) == k - A')
    u, D = (abs(a - b), mult ** (ell + 1))
    if a < b:
        if not XX == (YY << u) + D:
            raise AssertionError('XX == (YY << u) + D')
    elif not XX << u == YY + D:
        raise AssertionError('XX << u == YY + D')
    hi, lo = (
        analyse(m, detail=True, mult=mult, add=add),
        analyse(lower, detail=True, mult=mult, add=add),
    )
    transports = []
    for t in range(1, min(ell, hi['T'], lo['T']) + 1):
        if not rank_lt(lo, t):
            continue
        gx = hi['mus'][t] - hi['mus'][0]
        gy = lo['mus'][t] - lo['mus'][0]
        cx = int(hi['carries'][t])
        cy = int(lo['carries'][t])
        if not cx == cy:
            raise AssertionError('cx == cy')
        left = ((mult**t * m + cx) * lower) ** 10
        right = ((mult**t * lower + cy) * m) ** 10
        if gx >= gy:
            left <<= gx - gy
        else:
            right <<= gy - gx
        transports.append(
            dict(
                t=t,
                delta=gx - gy,
                nonincreasing=left <= right,
                large_drops=rank_lt(hi, t),
                lower_gain=gy,
                higher_gain=gx,
            )
        )
        if left <= right:
            if not rank_lt(hi, t):
                raise AssertionError('rank_lt(hi, t)')
    return dict(
        m=m,
        lower=lower,
        common_letters=ell,
        common_A=A,
        mismatch=dict(
            a=a,
            b=b,
            lower_successor=YY,
            higher_successor=XX,
            power_offset=D,
            extra_twos=u,
        ),
        higher_first=hi['first_rank_drop'],
        lower_first=lo['first_rank_drop'],
        higher_T=hi['T'],
        lower_T=lo['T'],
        lower_j0=lo['J0'],
        higher_j0=hi['J0'],
        transports=transports,
    )


sources = [
    1723519,
    3732423,
    5649499,
    6649279,
    8400511,
    9973919,
    10507503,
    13298559,
    14960879,
    15761255,
    16408062403,
    10383226991,
]
out = {
    'named_pairs': [paired(m) for m in sources],
    'mersenne_mismatch': [],
    'controls': [],
}
for k in [3, 4, 5, 10, 20, 40, 80, 160]:
    high = (1 << k + 1) - 1
    low = (1 << k) - 1
    X, Y = (high, low)
    for ell in range(k - 1):
        X, a = step(X)
        Y, b = step(Y)
        if not a == b == 1:
            raise AssertionError('a == b == 1')
    XX, a = step(X)
    YY, b = step(Y)
    if not (a == 1 and b == 1 + v2(3**k - 1)):
        raise AssertionError('a == 1 and b == 1 + v2(3 ** k - 1)')
    if not (XX == 2 * 3**k - 1 and YY == 3**k - 1 >> b - 1):
        raise AssertionError('XX == 2 * 3 ** k - 1 and YY == 3 ** k - 1 >> b - 1')
    if not XX == (YY << b - 1) + 3**k:
        raise AssertionError('XX == (YY << b - 1) + 3 ** k')
    out['mersenne_mismatch'].append(
        dict(
            k=k,
            higher=high,
            lower=low,
            a=a,
            b=b,
            higher_successor=XX,
            lower_successor=YY,
        )
    )
for d, b, m in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 27)]:
    row = paired(m, d, b)
    if not row['higher_first'] is None:
        raise AssertionError("row['higher_first'] is None")
    out['controls'].append(dict(mult=d, add=b, **row))
for source, t, delta, lower in [(6649279, 1, 6, 2454975), (8400511, 4, 23, 11903)]:
    pair = next(row for row in out['named_pairs'] if row['m'] == source)
    comparison = next(row for row in pair['transports'] if row['t'] == t)
    if (
        pair['lower'] != lower
        or comparison['delta'] != delta
        or comparison['large_drops']
    ):
        raise AssertionError('stated rank-transport counterexample')
    if source == 8400511 and pair['mismatch']['extra_twos'] != 2:
        raise AssertionError('stated two-extra-divisions counterexample')
