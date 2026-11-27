"""Exact auxiliary checks for the retained failure analysis."""

import math
from fractions import Fraction as F
from reset_common import qm, ex, ck

qmod = qm


def log(x):
    return math.log2(x.numerator) - math.log2(x.denominator)


def lower_energy(phi, D, L, a, b):
    rows = ex.kernel(phi, D, L)
    if not rows:
        return (F(0), None)
    weights = [2**j * 3 ** (D - j) for j in range(D + 1)]
    weights = [a * w for w in weights] + [b * w for w in weights]
    BW = qm.matrix([[z * w for z, w in zip(u, weights)] for u in rows])
    gram = BW * BW.transpose()
    vals = [ex.defect(u, phi, D, L) for u in rows]
    delta = qm.matrix([[z] for z in vals])
    coeff = qm.qmat(gram.solve(delta))
    u = [sum((z[0] * v[k] for z, v in zip(coeff, rows))) for k in range(2 * D + 2)]
    tau = sum((z[0] * v for z, v in zip(coeff, vals)))
    ck(ex.defect(u, phi, D, L) == tau, 'contact_degree: exact obligation 39')
    ck(
        sum(((z * w) ** 2 for z, w in zip(u, weights))) == tau,
        'contact_degree: exact obligation 40',
    )
    return (tau, u)


def inspect(phi, D, L, a, b, label, clock=0, bankmap=None):
    q = qm.Quotient(phi, D, L, a, b, 3, bankmap, clock)
    vals = [ex.defect(u, phi, D, L) for u in q.rows]
    delta = qm.matrix([[z] for z in vals])
    total = qm.frac((delta.transpose() * q.source_gram.solve(delta))[0, 0])
    r = [sum((z * t[i] for z, t in zip(vals, q.T))) for i in range(2)]
    rr = qm.matrix([r])
    image = qm.frac((rr * q.metric_matrix.inv() * rr.transpose())[0, 0])
    s = total - image
    ck(total >= s >= 0, 'contact_degree: exact obligation 53')
    low, u = lower_energy(phi, D - 1, L, a, b)
    rec = dict(label=label, D=D, L=L, total=total, remaining=s, lower_degree_energy=low)
    if low:
        z = []
        for p in [u[:D], u[D:]]:
            out = [F(0)] * (D + 1)
            for i, c in enumerate(p):
                out[i] += c
                out[i + 1] -= F(3, 2) * c
            z += out
        ex.pair_check(z, phi, D, L)
        ck(ex.evaluate(z, D) == [0, 0], 'contact_degree: exact obligation 65')
        ck(ex.defect(z, phi, D, L) == low, 'contact_degree: exact obligation 66')
        cost2 = sum(((w * t) ** 2 for w, t in zip(q.weights, z)))
        ck(cost2 <= 36 * low, 'contact_degree: exact obligation 68')
        ck(s >= low**2 / cost2 >= low / 36, 'contact_degree: exact obligation 69')
        actual = total / s
        bound = 36 * total / low
        ck(actual <= bound, 'contact_degree: exact obligation 72')
        qa = qm.Quotient(phi, D, L + 1, a, b, 3, bankmap, clock)
        ck(
            qm.frac(qa.metric_matrix.det() / q.metric_matrix.det()) == actual,
            'contact_degree: exact obligation 74',
        )
        rec.update(
            actual_squared_price=actual,
            degree_bound_squared_price=bound,
            actual_cost_bits=log(actual) / 2,
            bound_cost_bits=log(bound) / 2,
            normalized_degree_energy_ratio=9 * total / low,
        )
        print(
            label,
            D,
            L,
            'actual bits',
            round(log(actual) / 2, 5),
            'degree bound bits',
            round(log(bound) / 2, 5),
            'normalized energy ratio bits',
            round(log(9 * total / low), 5),
            flush=True,
        )
    else:
        rec['collapse_or_redundancy'] = s == 0
        print(label, D, L, 'lower energy zero', 'remaining energy', s, flush=True)
    return rec
