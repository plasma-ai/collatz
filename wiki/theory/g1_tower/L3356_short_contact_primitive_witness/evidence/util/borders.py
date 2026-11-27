"""Exact real and 2-primary contact-border payments."""

from fractions import Fraction as F
from flint import fmpq, fmpq_mat
from checks import check
from kernel import c, snapshot, mat_list, v2


def border(f, J, n, N, support, a, Y):
    old = snapshot(f, J, n, N, support, a, Y)
    new = snapshot(f, J, n, N + 1, support, a, Y)
    out = dict(
        n=n,
        N=N,
        a=a,
        old_kernel=old['kernel'],
        new_kernel=new['kernel'],
        old_rank=old['image_rank'],
        new_rank=new['image_rank'],
    )
    if old['image_rank'] != 2:
        return out
    row = fmpq_mat([[f[m + N - n]] for m in support])
    h = fmpq_mat(old['K']) * row
    eh = old['E'].solve(h)
    t = fmpq_mat(old['I'].transpose()) * eh
    delta = c.Q.fq((h.transpose() * eh - t.transpose() * old['Q'] * t)[0, 0])
    b = old['Q'] * t
    check(delta >= 0, 'delta >= 0')
    if delta:
        check(new['image_rank'] == 2, "new['image_rank'] == 2")
        prediction = old['Q'] + b * b.transpose() / fmpq(
            delta.numerator, delta.denominator
        )
        check(prediction == new['Q'], "prediction == new['Q']")
    elif any(b.entries()):
        check(new['image_rank'] < 2, "new['image_rank'] < 2")
    else:
        check(old['Q'] == new['Q'], "old['Q'] == new['Q']")
    rvalues = old['lifts'] * row
    freer = [
        sum((int(old['canonical'][i, j]) * int(row[j, 0]) for j in range(len(support))))
        for i in range(2, old['kernel'])
    ]
    nonzero = [v2(v) for v in freer if v]
    bv = [v2(c.Q.fq(v)) for v in rvalues.entries() if v]
    if nonzero:
        free_v = min(nonzero)
        exponent = max(0, free_v - min(bv)) if bv else 0
        check(
            new['area_index'] == old['area_index'] * 2**exponent,
            "new['area_index'] == old['area_index'] * 2 ** exponent",
        )
        out.update(
            index_bits=exponent,
            free_row_valuation=free_v,
            image_row_valuations=[v2(c.Q.fq(v)) for v in rvalues.entries()],
        )
    elif not bv:
        check(
            old['area_index'] == new['area_index'],
            "old['area_index'] == new['area_index']",
        )
        out['index_bits'] = 0
    else:
        check(new['image_rank'] < 2, "new['image_rank'] < 2")
    out['free_real_nonzero'] = bool(delta)
    if new['image_rank'] == 2:
        out.update(
            precision_gain=new['M'] - old['M'],
            norm_gain=c.bitlog(new['mu2'] / old['mu2']) / 2,
            determinant_metric_gain=c.bitlog(c.Q.fq(new['Q'].det() / old['Q'].det()))
            / 2,
            value_ideal_gain=v2(new['ideal']) - v2(old['ideal']),
            old_margin=old['M'] - c.bitlog(old['l1'] * old['price']),
            new_margin=new['M'] - c.bitlog(new['l1'] * new['price']),
        )
    return out


def block(f, J, n, N0, N1, support, a, Y):
    old = snapshot(f, J, n, N0, support, a, Y)
    new = snapshot(f, J, n, N1, support, a, Y)
    check(
        old['image_rank'] == new['image_rank'] == 2,
        "old['image_rank'] == new['image_rank'] == 2",
    )
    H = lambda x: fmpq_mat([[x['a2'], x['b2']], [0, x['c2']]])
    inclusion = H(new) * H(old).inv()
    check(
        all((c.Q.fq(x).denominator == 1 for x in inclusion.entries())),
        'all((c.Q.fq(x).denominator == 1 for x in inclusion.entries()))',
    )
    k = v2(c.Q.fq(inclusion.det()))
    s = min((v2(c.Q.fq(x)) for x in inclusion.entries() if x))
    exponent = k - s
    inverse_scaled = H(old) * H(new).inv() * 2**exponent
    check(
        all((c.Q.fq(x).denominator == 1 for x in inverse_scaled.entries())),
        'all((c.Q.fq(x).denominator == 1 for x in inverse_scaled.entries()))',
    )
    comparison = old['Q'].inv() * new['Q']
    trace = c.Q.fq(comparison[0, 0] + comparison[1, 1])
    check(trace >= 2, 'trace >= 2')
    cost2 = F(2 ** (2 * exponent)) * trace
    check(new['mu2'] <= old['mu2'] * cost2, "new['mu2'] <= old['mu2'] * cost2")
    exact_vector_gain2 = (
        F(2 ** (2 * exponent))
        * c.Q.quadratic(old['w'], old['w'], mat_list(new['Q']))
        / old['mu2']
    )
    check(
        new['mu2'] <= old['mu2'] * exact_vector_gain2 <= old['mu2'] * cost2,
        "new['mu2'] <= old['mu2'] * exact_vector_gain2 <= old['mu2'] * cost2",
    )
    gain_positive = cost2 < 2 ** (2 * (new['M'] - old['M']))
    if (n, N0, N1) == (181, 288, 301):
        check(
            cost2 < 2 ** (2 * (new['M'] - old['M'] - 6)),
            "cost2 < 2 ** (2 * (new['M'] - old['M'] - 6))",
        )
    return dict(
        n=n,
        N0=N0,
        N1=N1,
        a=a,
        index_bits=k,
        smith_small_bits=s,
        containment_exponent=exponent,
        precision_gain=new['M'] - old['M'],
        metric_operator_gain_interval=[(c.bitlog(trace) - 1) / 2, c.bitlog(trace) / 2],
        guaranteed_gain_positive=gain_positive,
        guaranteed_margin_gain=new['M'] - old['M'] - c.bitlog(cost2) / 2,
        transported_vector_norm_gain=c.bitlog(exact_vector_gain2) / 2,
        actual_minimum_norm_gain=c.bitlog(new['mu2'] / old['mu2']) / 2,
    )
