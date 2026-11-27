from collections import defaultdict
from fractions import Fraction as F
import math
from .checks import check
import gc
import numpy as np
from scipy.sparse import coo_matrix
from .polynomials import gradient, norm2, orbit, parse, product


def full_run(name, n, oldN, newN, rows, frozen=None):
    h, den = parse(rows)
    xs = orbit(n, newN)
    old = F(norm2(h) + norm2(product(h, xs[:oldN])), den * den)
    g = product(h, xs)
    forced = F(norm2(h) + norm2(g), den * den)
    b = gradient(h, g, xs)
    S = sorted(set(b) | {k for k in h if k != (0, 0)})
    check(
        'all((t > 0 or (t == 0 and x > 0) for t, x in S))',
        all((t > 0 or (t == 0 and x > 0) for t, x in S)),
    )
    del b, g
    gc.collect()
    m = len(S)
    rowmap = {(j, x): j for j, x in enumerate(xs)}
    rindex = np.empty(m * newN, dtype=np.int32)
    cindex = np.repeat(np.arange(m, dtype=np.int32), newN)
    at = 0
    for t, x in S:
        for j, y in enumerate(xs):
            k = (t + j, x + y)
            rindex[at] = rowmap.setdefault(k, len(rowmap))
            at += 1
    height = len(rowmap)
    last_time = max((t for t, x in rowmap))
    check('height < 2 ** 31', height < 2**31)
    del rowmap
    Bi = coo_matrix(
        (np.ones(at, dtype=np.int64), (rindex, cindex)), shape=(height, m)
    ).tocsr()
    del rindex, cindex
    g0 = np.zeros(height, dtype=np.int64)
    g0[:newN] = 1
    Q = 1000000000
    check("frozen['proposal_denominator'] == Q", frozen['proposal_denominator'] == Q)
    coeff = np.array(frozen['proposal_numerators'], dtype=np.int64)
    check('len(coeff) == m', len(coeff) == m)
    maxc = max((abs(int(v)) for v in coeff), default=0)
    check('newN * maxc + Q < 2 ** 62', newN * maxc + Q < 2**62)
    gq = Q * g0 + Bi @ coeff
    maxg = max((abs(int(v)) for v in gq), default=0)
    check('newN * maxg + maxc < 2 ** 62', newN * maxg + maxc < 2**62)
    residual = coeff + Bi.T @ gq
    numerator = (
        Q * Q + sum((int(v) ** 2 for v in coeff)) + sum((int(v) ** 2 for v in gq))
    )
    value = F(numerator, Q * Q)
    residual2 = F(sum((int(v) ** 2 for v in residual)), Q * Q)
    lower = value - residual2
    check('value <= forced', value <= forced)
    zero_l1 = F(sum((abs(int(v)) for (t, x), v in zip(S, coeff) if t == 0)), Q)
    return dict(
        name=name,
        source=n,
        old_cut=oldN,
        new_cut=newN,
        old=str(old),
        forced=str(forced),
        final=str(value),
        minimum_lower=str(lower),
        residual_squared=str(residual2),
        unpaid=str(value - old),
        old_decimal=float(old),
        forced_decimal=float(forced),
        final_decimal=float(value),
        minimum_lower_decimal=float(lower),
        unpaid_decimal=float(value - old),
        support_size=m,
        product_rows=height,
        full_last_time=last_time,
        zero_row_l1=str(zero_l1),
        zero_row_outer_by_l1=bool(zero_l1 < 1),
        proposal_denominator=Q,
        proposal_numerators=[int(v) for v in coeff],
    )
