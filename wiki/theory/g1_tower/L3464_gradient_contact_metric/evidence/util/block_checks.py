"""Exact auxiliary checks for the retained failure analysis."""

from fractions import Fraction as F
import reset_common as bl
from reset_common import qm, ex, ck

qmod = qm
log = bl.log
psd = bl.psd
dyadic_cap = bl.dyadic_cap


def covariance(phi, D, L, r, a, b):
    rows = ex.kernel(phi, D, L)
    if not rows:
        return None
    ww = [2**j * 3 ** (D - j) for j in range(D + 1)]
    ww = [a * w for w in ww] + [b * w for w in ww]
    bw = qm.matrix([[x * w for x, w in zip(u, ww)] for u in rows])
    gram = bw * bw.transpose()
    vals = qm.matrix([[ex.defect(u, phi, D, L + j) for j in range(r)] for u in rows])
    return vals.transpose() * gram.solve(vals)


def inspect(phi, D, L, r, m, a, b, label, bankmap=None, clock=0):
    ck(1 <= r <= m <= D and D < L, 'contact_block: exact obligation 74')
    q = qm.Quotient(phi, D, L, a, b, 3, bankmap, clock)
    w = qm.matrix([[ex.defect(u, phi, D, L + j) for j in range(r)] for u in q.rows])
    total = w.transpose() * q.source_gram.solve(w)
    defect = w.transpose() * qm.matrix(q.T)
    s = total - defect * q.metric_matrix.inv() * defect.transpose()
    low = covariance(phi, D - m, L, r, a, b)
    rec = dict(
        label=label,
        D=D,
        L=L,
        r=r,
        m=m,
        total_rank=total.rank(),
        low_rank=0 if low is None else low.rank(),
    )
    if low is None or low.rank() < r:
        rec['positive_definite_comparison'] = False
        print(label, D, L, r, 'lower defect rank', rec['low_rank'], 'of', r, flush=True)
        return rec
    low = low / 3 ** (2 * m)
    ck(psd(s - low / 4), 'contact_block: exact obligation 88')
    ck(psd(total - low), 'contact_block: exact obligation 89')
    R = dyadic_cap(total, low)
    qa = qm.Quotient(phi, D, L + r, a, b, 3, bankmap, clock)
    ck(
        psd(4 * R * q.metric_matrix - qa.metric_matrix),
        'contact_block: exact obligation 92',
    )
    directed = q.metric_matrix + 4 * defect.transpose() * low.solve(defect)
    ck(psd(directed - qa.metric_matrix), 'contact_block: exact obligation 94')
    directed_cap = dyadic_cap(directed, q.metric_matrix)
    ratio = qm.frac(qa.metric_matrix.det() / q.metric_matrix.det())
    ck(ratio == qm.frac(total.det() / s.det()), 'contact_block: exact obligation 97')
    actual_cap = dyadic_cap(qa.metric_matrix, q.metric_matrix)
    rec.update(
        positive_definite_comparison=True,
        degree_covariance_cap=R,
        multiplier_cost_cap_bits=1 + log(F(R)) / 2,
        directed_multiplier_cost_cap_bits=log(F(directed_cap)) / 2,
        determinant_cost_cap_bits=log(ratio) / 2,
        exact_metric_dyadic_cost_bits=log(F(actual_cap)) / 2,
        determinant_ratio=ratio,
        normalized_lower=qm.qmat(low),
        total=qm.qmat(total),
        remaining=qm.qmat(s),
    )
    print(
        label,
        D,
        L,
        r,
        'degree-cap bits',
        rec['multiplier_cost_cap_bits'],
        'directed bits',
        rec['directed_multiplier_cost_cap_bits'],
        'actual determinant bits',
        round(rec['determinant_cost_cap_bits'], 6),
        'metric dyadic bits',
        rec['exact_metric_dyadic_cost_bits'],
        flush=True,
    )
    return rec
