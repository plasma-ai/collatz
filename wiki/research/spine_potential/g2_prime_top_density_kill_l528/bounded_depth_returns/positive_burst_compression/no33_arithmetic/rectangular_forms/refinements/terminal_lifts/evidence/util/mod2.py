"""Weak Popov reduction over F_2[Y], testing the tagged degree obstruction.

This is a lower-bound diagnostic for an integral odd-tag lift, not such a lift.
All polynomial operations below are exact xor/shift operations.
"""

from common import require
import time
from common import word


def pmul(a, b):
    if a.bit_count() > b.bit_count():
        a, b = (b, a)
    ans = 0
    while a:
        low = a & -a
        ans ^= b << low.bit_length() - 1
        a ^= low
    return ans


def run(n, name, zero_r0=True):
    start = time.monotonic()
    M = 18 * n
    if name.startswith('bits:'):
        local = [int(b) for b in name[5:]]
        require(len(local) == 3 * n, 'len(local) == 3 * n')
        eps = [0] * (M + 5 * n + 10)
        eps[M - 2 * n : M + n] = local
    else:
        eps = word(name, M + 5 * n + 10, 17)
    C = [0]
    for b in eps:
        C.append(C[-1] + b)
    u = {h: h * (h - 1) // 2 + C[M + h] - C[M] for h in range(-2 * n, n + 2)}
    cols = list(range(1 if zero_r0 else 0, 2 * n + 1))
    nc = len(cols)
    A = [[1 << u[i - k] for k in cols] for i in range(1, n + 1)]
    rows = [
        [A[i][j] for i in range(n)] + [int(k == j) for k in range(nc)]
        for j in range(nc)
    ]
    W = 10 * n**3 + 10
    weights = [W] * n + [0] * nc

    def lead(row):
        val, pos = max(
            ((weights[j] + x.bit_length() - 1, j) for j, x in enumerate(row) if x)
        )
        return (val, pos, row[pos].bit_length() - 1)

    owners = {}
    pending = list(range(nc))
    steps = 0
    while pending:
        i = pending.pop()
        v, p, d = lead(rows[i])
        if p not in owners:
            owners[p] = i
            continue
        j = owners[p]
        vj, pj, dj = lead(rows[j])
        require(p == pj, 'p == pj')
        if v < vj:
            owners[p] = i
            i, j, d, dj = (j, i, dj, d)
        require(d >= dj, 'd >= dj')
        shift = d - dj
        rows[i] = [x ^ y << shift for x, y in zip(rows[i], rows[j])]
        pending.append(i)
        steps += 1
    K = [r[n:] for r in rows if not any(r[:n])]
    require(len(K) == nc - n, 'len(K) == nc - n')
    degrees = [max((x.bit_length() - 1 for x in r)) for r in K]
    require(sum(degrees) < W, 'sum(degrees) < W')
    require(
        len({lead([0] * n + r)[1] for r in K}) == len(K),
        'len({lead([0] * n + r)[1] for r in K}) == len(K)',
    )
    for r in K:
        for row in A:
            value = 0
            for x, y in zip(row, r):
                value ^= pmul(x, y)
            require(value == 0, 'value == 0')
    tagged = []
    for r, degree in zip(K, degrees):
        tag = 0
        for k, x in zip(cols, r):
            if u[n + 1 - k] == 0:
                tag ^= x & 1
        if tag:
            tagged.append((degree, r))
    require(tagged, 'tagged')
    degree, witness = min(tagged)
    return dict(
        n=n,
        name=name,
        zero_r0=zero_r0,
        degrees=sorted(degrees),
        min_odd_degree=degree,
        quadratic_bound=n * n,
        steps=steps,
        word=eps[M - 2 * n : M + n + 1],
        witness=witness,
        seconds=round(time.monotonic() - start, 3),
    )
