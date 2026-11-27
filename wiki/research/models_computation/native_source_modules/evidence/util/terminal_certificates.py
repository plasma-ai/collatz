"""Replay exact rectangular certificates, without the discovery optimizer.

The retained rational head and dual vectors were proposed by a finite linear
program. Rebuilding every native equation and both exact bounds certifies
only the declared triangle program, not the full polynomial-norm minimum.
"""

from fractions import Fraction as F
import json

from flint import fmpq, fmpq_mat

from util.exact_offset import native_data, bounded_offset_control
from util.full_conductor import poly_product
from util.projective_envelope import ck, ev, norm
from util.wide_contact import integer_bill


def matrix(rows):
    return fmpq_mat([[fmpq(x.numerator, x.denominator) for x in row] for row in rows])


def problem(data, m, b):
    n, f = data['source'], data['f']
    d = m - b - 1
    g = [2**i * v for i, v in enumerate(f)]
    t = [2**i * v for i, v in enumerate(data['y'])]
    absolute_t = [F(n)]
    for v in g:
        absolute_t.append(absolute_t[-1] + abs(v))
    weights = [absolute_t[d + 1 - j] for j in range(d + 1)]
    ck(min(weights) > 0, 'positive full convolution weights')
    rows = [[g[k - j] / weights[j] for j in range(d + 1)] for k in range(d + 1, m)]
    scales = [max(abs(v) for v in row) for row in rows]
    if not all(scales):
        return None
    rows = [[v / s for v in row] for row, s in zip(rows, scales)]
    rows.append([t[m - j] / weights[j] for j in range(d + 1)])
    if matrix(rows).rank() != b + 1:
        return None
    return d, g, t, weights, rows


def check_certificate(data, m, b, certificate, system):
    d, g, t, weights, rows = system
    n = data['source']
    dh, dd = int(certificate['head_denominator']), int(certificate['dual_denominator'])
    ck(dh > 0 and dd > 0, 'positive exact certificate denominators')
    A = [F(0)] * (d + 1)
    seen = set()
    for j, numerator in certificate['head']:
        ck(0 <= j <= d and j not in seen, 'distinct valid head coefficient indices')
        seen.add(j)
        A[j] = F(int(numerator), dh)
    dual = [F(int(v), dd) for v in certificate['dual']]
    ck(len(dual) == b + 1, 'complete rectangular dual')
    h = [A[j] * 2**j * weights[j] for j in range(d + 1)]
    ck(
        all(
            sum(v * x for v, x in zip(row, h)) == F(i == b)
            for i, row in enumerate(rows)
        ),
        'exact entire primal equations',
    )
    ck(
        all(
            abs(sum(dual[i] * rows[i][j] for i in range(b + 1))) <= 1
            for j in range(d + 1)
        ),
        'exact dual feasibility at every column',
    )
    product = poly_product(A, data['f'][:m])
    P = product[: d + 1]
    ck(all(v == 0 for v in product[d + 1 : m]), 'full high contact reconstructed')
    value = n * ev(A) + ev(P)
    cost = n * norm(A) + norm(P)
    head = sum(abs(v) for v in h)
    ck(
        value == 1 and cost <= head and dual[-1] <= head,
        'entire original value and certified triangle interval',
    )
    lower = None
    if all(v >= 0 for v in data['f'][:m]):
        window = [sum(g[k - j] for k in range(d + 1, m)) for j in range(d + 1)]
        if min(window) > 0:
            lower = 2 * n * min(window) / (max(window) * t[m])
            ck(cost >= 1 + lower, 'complete rectangular signed excess')
    return dict(
        source=n,
        map=[data['a'], data['b']],
        m=m,
        b=b,
        d=d,
        head_upper=str(head),
        head_lower=str(dual[-1]),
        head_exact=dual[-1] == head,
        true_row_price=str(cost),
        signed_lower=str(lower) if lower is not None else None,
        primitive=integer_bill(n, A, P),
    )


def run(base):
    inputs = json.loads((base / 'assets/terminal_certificates.json').read_text())
    keys = lambda r: (
        r['source'],
        tuple(r['map']),
        r['m'],
        r['b'],
        tuple(r.get('control', [])),
    )
    records = {keys(r): r for r in inputs}
    ck(len(records) == len(inputs), 'no duplicated rectangular certificate')
    result, used = [], set()

    def replay(data, m, b, control=None):
        record = dict(source=data['source'], map=[data['a'], data['b']], m=m, b=b)
        if control is not None:
            record['control'] = control
        key = keys(record)
        system = problem(data, m, b)
        if system is None:
            ck(
                key not in records,
                'excluded rank-deficient rectangle has no certificate',
            )
            return
        ck(key in records, 'every declared full-rank rectangle has a certificate')
        used.add(key)
        row = check_certificate(data, m, b, records[key], system)
        if control is not None:
            row['control'] = control
        result.append(row)

    for n, a, offset in [
        (27, 3, 1),
        (871, 3, 1),
        (63728127, 3, 1),
        (5, 3, -1),
        (17, 3, -1),
        (13, 5, 1),
        (17, 5, 1),
    ]:
        data = native_data(n, a, offset, 192)
        cuts = [32, 64, 96, 128, 192] if (a, offset) == (3, 1) else [12, 20, 32]
        for m in cuts:
            for b in sorted(
                {1, 2, max(1, m // 8), max(1, m // 4), max(1, 3 * m // 8), m // 2 - 1}
            ):
                replay(data, m, b)
    data = bounded_offset_control(27, 8, 64, 32)
    for m in [32, 64, 96]:
        for b in [2, m // 4, m // 2 - 1]:
            replay(data, m, b, [27, 8, 64])
    ck(used == set(records), 'exact rectangular certificate domain, no unused inputs')
    ck(
        len(result) == 139 and sum(r['head_exact'] for r in result) == 118,
        '139 certified intervals include 118 exact triangle minima',
    )
    return result
