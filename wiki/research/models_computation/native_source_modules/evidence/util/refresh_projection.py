"""Optimize the entire integer head progression before balanced projection."""

from fractions import Fraction as F
from util.projective_envelope import basis, ck, norm
from util.endpoint_refresh import (
    native_data,
    bounded_offset_control,
    make_bank,
    multiply,
    polys,
    optimum,
)
from util.wide_contact import integer_bill
from util.full_conductor import unit_hankel


def run(rows):
    cache = {}
    out = []
    for r in rows:
        if 'control' in r:
            continue
        n = r['source']
        a, bb = r['map']
        m = r['m']
        b = r['b']
        Q = r['Q']
        q = r['columns']
        key = (n, a, bb, m)
        if key not in cache:
            data = native_data(n, a, bb, m)
            cache[key] = (
                (data, basis(data, m // 2))
                if m % 2 == 0 and unit_hankel(data['x'], m // 2)
                else None
            )
        if cache[key] is None:
            continue
        data, B = cache[key]
        d = m // 2
        base = [x + y for x, y in zip(*B)]
        slope = [2 ** (m - Q) * x for x in B[0]]
        val, w, real = optimum(n, base, slope)
        row = [x + w * y for x, y in zip(base, slope)]
        billed = integer_bill(n, row[: d + 1], row[d + 1 :])
        ck(
            billed['K'] == m
            and billed['value_odd'] == '1'
            and (F(billed['paid_to_divisor']) == val / 2**m),
            'complete projected primitive pair and actual price',
        )
        bank = make_bank(data, b, min(q), max(q) - 1)
        ck(bank is not None and bank[2] == q, 'same exact old bank')
        c = multiply(
            bank[3],
            [-data['f'][m - b + s] for s in range(b)] + [1 - data['y'][m], F(w)],
        )
        A, P = polys(data, m, b, q, c, 1)
        wide = integer_bill(n, A, P)
        ck(
            wide['pair'] == billed['pair'] and wide['K'] == billed['K'],
            'same original primitive pair at optimal balanced progression parameter',
        )
        out.append(
            dict(
                source=n,
                map=[a, bb],
                m=m,
                b=b,
                Q=Q,
                mode=r['mode'],
                wide_optimum=r['price'],
                balanced_progression=str(val / 2**m),
                balanced_real=str(real / 2**m),
                w=w,
                wide_at_projected=str(F(wide['paid_to_divisor'])),
            )
        )
    return out
