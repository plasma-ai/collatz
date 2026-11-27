"""Which contiguous or separated source minors generate the determinant ideal?"""

from __future__ import annotations

import itertools
import math
import time

from util.asymmetric_transfer import connection, scale
from util.asymmetric_windows import (
    ONE,
    ZERO,
    coords,
    det3,
    fmpq,
    fmpz_mat,
    inv,
    log2int,
    monomial,
    mul,
    vp_int,
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def ideal_volume(xs):
    den = math.lcm(*(int(c.q) for x in xs for c in coords(x)))
    A = fmpz_mat(
        [
            [int(c * den) for c in coords(mul(monomial(j), x))]
            for x in xs
            for j in range(20)
        ]
    )
    H = A.hnf()
    idx = math.prod((abs(int(H[i, i])) for i in range(20)))
    require(idx, 'Exact obligation: idx')
    return fmpq(idx, den**20)


def describe(q, a):
    v2 = vp_int(q.p, 2) - vp_int(q.q, 2)
    va = vp_int(q.p, a) - vp_int(q.q, a)
    odd = q / fmpq(2) ** v2 / fmpq(a) ** va
    return dict(
        log2=round(log2int(q.p) - log2int(q.q), 5),
        v2=v2,
        va=va,
        other_numerator_bits=int(odd.p).bit_length(),
        other_denominator_bits=int(odd.q).bit_length(),
        other=str(odd)
        if max(int(odd.p).bit_length(), int(odd.q).bit_length()) < 128
        else None,
    )


def run(h, a):
    start = time.monotonic()
    m = 18 * h // 5
    D = h // 6
    ds = list(range(-D, D + 2))
    cs = [[ONE, ZERO, ZERO], [ZERO, ONE, ZERO], [ZERO, ZERO, ONE]]
    for d in range(-D, D - 1):
        gam, _ = connection(h, m, d, a)
        cs.append(
            [
                -mul(
                    sum((mul(gam[j], cs[-3 + j][i]) for j in range(3)), ZERO),
                    inv(gam[3]),
                )
                for i in range(3)
            ]
        )
    ss = [scale(h, m, d, a) for d in ds]
    cs = [[x * ss[j] / ss[i] for i, x in enumerate(col)] for j, col in enumerate(cs)]
    triples = list(itertools.combinations(range(len(ds)), 3))
    vals = {ij: det3([cs[i] for i in ij]) for ij in triples}
    adj = [vals[i, i + 1, i + 2] for i in range(len(ds) - 2)]
    spread = adj + [vals[0, j, len(ds) - 1] for j in range(1, len(ds) - 1)]
    shifted = spread + [vals[0, j, len(ds) - 2] for j in range(1, len(ds) - 2)]
    shifted += [vals[1, j, len(ds) - 1] for j in range(2, len(ds) - 1)]
    full = ideal_volume(list(vals.values()))
    adjv = ideal_volume(adj)
    spreadv = ideal_volume(spread)
    shiftedv = ideal_volume(shifted)
    require(
        all((volume / full).q == 1 for volume in (adjv, spreadv, shiftedv)),
        'all three proposed minor ideals have integral index in the full ideal',
    )
    return dict(
        h=h,
        m=m,
        D=D,
        a=a,
        minors=len(triples),
        all_ideal=describe(full, a),
        adjacent_index=describe(adjv / full, a),
        spread_index=describe(spreadv / full, a),
        shifted_index=describe(shiftedv / full, a),
        seconds=round(time.monotonic() - start, 3),
    )
