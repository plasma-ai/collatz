"""Exact retained checks; all obligations remain active under python -O."""

from fractions import Fraction as F
import reset_common as bl
from reset_common import qm, ex, ck


def inspect(phi, D, L, r, a, b, label, bankmap=None, clock=0):
    print('start', label, D, L, r, flush=True)
    q = qm.Quotient(phi, D, L, a, b, 3, bankmap, clock)
    qa = qm.Quotient(phi, D, L + r, a, b, 3, bankmap, clock)
    w = qm.matrix([[ex.defect(u, phi, D, L + j) for j in range(r)] for u in q.rows])
    total = w.transpose() * q.source_gram.solve(w)
    defect = w.transpose() * qm.matrix(q.T)
    s = total - defect * q.metric_matrix.inv() * defect.transpose()
    lowrows = ex.kernel(phi, D - 1, L)
    ck(len(lowrows) == len(q.rows) - 2, 'contact_gradient: exact obligation 23')
    weights = [2**j * 3 ** (D - 1 - j) for j in range(D)]
    weights = [a * z for z in weights] + [b * z for z in weights]
    bw = qm.matrix([[c * wt for c, wt in zip(u, weights)] for u in lowrows])
    lowgram = bw * bw.transpose()
    lowdef = qm.matrix(
        [[ex.defect(u, phi, D - 1, L + j) for j in range(r)] for u in lowrows]
    )
    lower = lowdef.transpose() * lowgram.solve(lowdef)
    J = qm.matrix(
        [
            [F(int(i == j)) - F(3, 2) * int(i == j + 1) for j in range(r)]
            for i in range(r)
        ]
    )
    Z = J * lower * J.transpose() / 9
    zeros = []
    for u in lowrows:
        z = []
        for p in [u[:D], u[D:]]:
            out = [F(0)] * (D + 1)
            for j, c in enumerate(p):
                out[j] += F(c, 3)
                out[j + 1] -= F(c, 2)
            z += out
        ex.pair_check(z, phi, D, L)
        ck(ex.evaluate(z, D) == [0, 0], 'contact_gradient: exact obligation 43')
        zeros.append(z)
    zw = qm.matrix([[c * wt for c, wt in zip(z, q.weights)] for z in zeros])
    zgram = zw * zw.transpose()
    zd = qm.matrix([[ex.defect(z, phi, D, L + j) for j in range(r)] for z in zeros])
    ck(zd == lowdef * J.transpose() / 3, 'contact_gradient: exact obligation 48')
    ck(zd.transpose() * zgram.solve(zd) == s, 'contact_gradient: exact obligation 49')
    ck(bl.psd(s - Z / 4), 'contact_gradient: exact obligation 50')
    ck(bl.psd(D * D * Z - s), 'contact_gradient: exact obligation 51')
    rec = dict(
        label=label,
        D=D,
        L=L,
        r=r,
        defect_rank=total.rank(),
        residual_rank=s.rank(),
        lower_rank=lower.rank(),
    )
    ck(
        s.rank() == lower.rank() == total.rank(),
        'contact_gradient: exact obligation 54',
    )
    if total.rank() < r:
        rec['redundant_contacts'] = True
        print('redundant contact block', rec, flush=True)
        return rec
    directed = q.metric_matrix + 4 * defect.transpose() * Z.solve(defect)
    ck(bl.psd(directed - qa.metric_matrix), 'contact_gradient: exact obligation 62')
    ck(
        bl.psd(4 * D * D * qa.metric_matrix - directed),
        'contact_gradient: exact obligation 63',
    )
    upper = bl.dyadic_cap(directed, q.metric_matrix)
    true = bl.dyadic_cap(qa.metric_matrix, q.metric_matrix)
    ratio = qm.frac(qa.metric_matrix.det() / q.metric_matrix.det())
    rec.update(
        gradient_upper_cost_bits=bl.log(F(upper)) / 2,
        exact_metric_dyadic_cost_bits=bl.log(F(true)) / 2,
        exact_determinant_cost_bits=bl.log(ratio) / 2,
        upper_metric=qm.qmat(directed),
        before_metric=qm.qmat(q.metric_matrix),
        after_metric=qm.qmat(qa.metric_matrix),
    )
    print(
        label,
        D,
        L,
        r,
        'gradient bits',
        rec['gradient_upper_cost_bits'],
        'actual metric dyadic bits',
        rec['exact_metric_dyadic_cost_bits'],
        'determinant bits',
        round(rec['exact_determinant_cost_bits'], 6),
        flush=True,
    )
    return rec
