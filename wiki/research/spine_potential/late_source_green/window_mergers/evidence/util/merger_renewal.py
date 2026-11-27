"""Complete-future, newly created p-energy renewal diagnostic.

e_(g+1) = P_p e_g + D_g, with e_g=(G^g v / x^(1/4))^p.
Each D_g is propagated by the LINEAR P_p through its full actual future.
The sharper norm defect delta_g=b_(g+1)-(P_p b_g^p)^(1/p) is propagated
as delta_g^p as well. Its original-source entropy allowance is checked.
No core is killed: once all states are in {1,2}, the exact geometric tail
formula is evaluated. Weights/norms are floating diagnostics of analytic
identities, not interval certificates. State trajectories are guarded ints.
"""

import json
import sys
import numpy as np
from window_core import advance

P = 7 / 5
S = 1 / 4
THETA = 1 - 1 / P


def F(x, e):
    h = np.floor(np.log2(x.astype(float))).astype(np.int64)
    h[(np.int64(1) << h) > x] -= 1
    xe = x.astype(float) ** (S * P) * e
    return sum(
        2.0 ** (hh * THETA) * float(xe[h == hh].sum()) ** (1 / P) for hh in np.unique(h)
    )


def cycle_future(x, e):
    if len(x) and int(x.max()) > 2:
        raise RuntimeError('unpaid noncore state')
    b1 = float(e[x == 1].sum()) ** (1 / P)
    b2 = float(e[x == 2].sum()) ** (1 / P)
    return (b1 * (1 + 2.0**THETA * 1.5**S) + b2 * (2.0 ** (S + THETA) + 1)) / (
        1 - (3 / 4) ** S
    )


def energy_green(x, e):
    x, e = x.copy(), e.copy()
    cost = 0.0
    for g in range(500):
        if not len(x) or int(x.max()) <= 2:
            return cost + cycle_future(x, e)
        cost += F(x, e)
        y, h, r = advance(x)
        d = r * (x.astype(float) / y.astype(float)) ** S
        z, inv = np.unique(y, return_inverse=True)
        e = np.bincount(inv, weights=d**P * e)
        x = z
    raise RuntimeError('energy generation guard; no unproved tail dropped')


def run(m, tag):
    x = np.asarray(m, dtype=np.int64)
    u = x + 1
    a = np.ones(len(x))
    while True:
        d = u % 3 == 0
        if not d.any():
            break
        a[d] *= 2
        u[d] //= 3
    b = a / (x.astype(float) + 1) ** 1.25 / x.astype(float) ** S
    capital_total = float(b.sum())
    entropy_allowance = THETA * (
        capital_total * np.log(capital_total) - float(np.dot(b, np.log(b)))
    )
    diagonal = energy_green(x, b**P)
    actual = 0.0
    injections = []
    for g in range(500):
        if not len(x) or int(x.max()) <= 2:
            actual += cycle_future(x, b**P)
            break
        actual += F(x, b**P)
        y, h, r = advance(x)
        d = r * (x.astype(float) / y.astype(float)) ** S
        incoming = d * b
        z, inv, count = np.unique(y, return_inverse=True, return_counts=True)
        b1 = np.bincount(inv, weights=incoming)
        diagonal1 = np.bincount(inv, weights=incoming**P)
        D = b1**P - diagonal1
        if np.any(D < -1e-12 * max(1, float((b**P).sum()))):
            raise RuntimeError('negative merger energy')
        keep = count > 1
        D = np.maximum(D[keep], 0)
        if len(D):
            cost = energy_green(z[keep], D)
            delta = np.maximum(b1[keep] - diagonal1[keep] ** (1 / P), 0)
            if np.any(delta**P > D + 1e-12 * max(1, float(D.sum()))):
                raise RuntimeError('norm defect exceeds energy defect')
            defect_cost = energy_green(z[keep], delta**P)
            injections.append(
                dict(
                    g=g,
                    endpoints=len(D),
                    energy=float(D.sum()),
                    weighted_energy=float(
                        np.dot(z[keep].astype(float) ** (5 * P / 4 - 1), D)
                    ),
                    full_future_cost=cost,
                    norm_defect=float(delta.sum()),
                    weighted_norm_defect=float(
                        np.dot(z[keep].astype(float) ** (S + THETA), delta)
                    ),
                    norm_defect_full_future_cost=defect_cost,
                )
            )
        x, b = z, b1
    else:
        raise RuntimeError('nonlinear generation guard; no tail dropped')
    renewal = diagonal + sum(row['full_future_cost'] for row in injections)
    defect_renewal = diagonal + sum(
        row['norm_defect_full_future_cost'] for row in injections
    )
    defect_total = sum(row['norm_defect'] for row in injections)
    if renewal + 1e-10 < actual:
        raise RuntimeError('renewal majorant below actual norm')
    if defect_renewal + 1e-10 < actual or defect_renewal > renewal + 1e-10:
        raise RuntimeError('norm-defect renewal order')
    if defect_total > entropy_allowance + 1e-10:
        raise RuntimeError('original-entropy allowance exceeded')
    print(
        json.dumps(
            dict(
                source=tag,
                actual_complete_norm=actual,
                diagonal_complete_norm=diagonal,
                new_merger_complete_norm=renewal - diagonal,
                renewal_complete_norm=renewal,
                renewal_ratio=renewal / actual,
                norm_defect_complete_norm=defect_renewal - diagonal,
                improved_renewal_complete_norm=defect_renewal,
                improved_renewal_ratio=defect_renewal / actual,
                normalized_defect_total=defect_total,
                entropy_allowance=entropy_allowance,
                weighted_norm_defect_total=sum(
                    row['weighted_norm_defect'] for row in injections
                ),
                rows=injections,
            )
        ),
        flush=True,
    )


if __name__ == '__main__':
    run([13, 20, 27, 31, 2047, 63728127], 'retained_controls')
    for K in map(int, sys.argv[1].split(',')):
        run(np.arange(1 << K, 1 << (K + 1), dtype=np.int64), 'B_' + str(K))
