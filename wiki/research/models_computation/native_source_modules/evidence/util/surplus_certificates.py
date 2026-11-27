"""Reconstruct full surplus-degree primal/dual witnesses without an optimizer."""

from fractions import Fraction as F
import json
from pathlib import Path

from util.degree_completion import (
    rows,
    full_minimum,
    native_data,
    poly_product,
    ck,
    integer_bill,
)


def replay():
    records = json.loads(
        (
            Path(__file__).resolve().parents[1] / 'assets/surplus_contacts.json'
        ).read_text()
    )
    domain = [
        (27, 32, 1),
        (27, 32, 2),
        (27, 32, 4),
        (871, 48, 1),
        (871, 48, 2),
        (871, 48, 4),
        (63728127, 48, 1),
        (63728127, 48, 2),
        (63728127, 48, 4),
        (63728127, 80, 1),
        (63728127, 80, 2),
        (63728127, 99, 1),
        (63728127, 99, 2),
        (63728127, 99, 4),
        (63728127, 99, 8),
        (27, 62, 12),
        (871, 100, 19),
    ]
    ck(
        [(r['source'], r['d'], r['k']) for r in records] == domain,
        'complete seventeen-case surplus input domain',
    )
    for rec in records:
        n, d, k = rec['source'], rec['d'], rec['k']
        m, D = 2 * d, d + k
        ck(
            rec['map'] == [3, 1]
            and rec['m'] == m
            and rec['degree'] == D
            and rec['dimension'] == 2 * k + 2,
            'literal source and full degree metadata',
        )
        data = native_data(n, 3, 1, m)
        seen = {}
        repeat = None
        for j, value in enumerate(data['x']):
            if value in seen:
                repeat = (seen[value], j, value)
                break
            seen[value] = j
        expected_repeat = {(27, 124): (69, 71, 2), (871, 200): (112, 114, 2)}.get(
            (n, m)
        )
        ck(
            repeat == expected_repeat,
            'fifteen nonrepeating prefixes and two explicit cycle-containing controls',
        )
        rec['first_repeat'] = repeat
        B = rows(data, d)
        _, balanced = full_minimum(data, d, B)
        origin = F(rec['head_origin'])
        ck(origin == balanced[1], 'reconstruct the full balanced centering image')

        def pad(p):
            return list(p) + [F(0)] * (D + 1 - len(p))

        heads = pad(B[0][0]) + pad(B[0][1])
        base = [x + origin * y for x, y in zip(pad(B[1][0]) + pad(B[1][1]), heads)]
        cols = [heads]
        for j in range(k):
            mon = [F(0)] * j + [F(-2), F(1)]
            for A, P in B:
                cols.append(pad(poly_product(mon, A)) + pad(poly_product(mon, P)))
        weights = [F(n * 2**j, 2**m) for j in range(D + 1)] + [
            F(2**j, 2**m) for j in range(D + 1)
        ]
        wb = [w * x for w, x in zip(weights, base)]
        wc = [[w * x for w, x in zip(weights, c)] for c in cols]
        x = list(map(F, rec['real_point']))
        dual = list(map(F, rec['dual_real']))
        ck(
            len(x) == len(cols) and len(dual) == len(base),
            'full primal and dual coordinates retained',
        )
        realrow = [
            wb[i] + sum(c[i] * z for c, z in zip(wc, x)) for i in range(len(base))
        ]
        upper = sum(abs(z) for z in realrow)
        lower = sum(a * b for a, b in zip(wb, dual))
        ck(all(abs(z) <= 1 for z in dual), 'exact dual coordinate bounds')
        ck(
            all(sum(a * b for a, b in zip(c, dual)) == 0 for c in wc),
            'dual annihilates every surplus direction',
        )
        ck(
            upper == F(rec['real_upper'])
            and lower == F(rec['real_lower'])
            and lower <= upper,
            'independent full-norm primal-dual interval',
        )
        ck(
            not rec['exact_real_minimum'] or upper == lower,
            'every claimed exact minimum has equality',
        )
        ix = list(map(F, rec['point']))
        u = F(rec['head'])
        ck(
            len(ix) == len(cols)
            and u.denominator == 1
            and u.numerator % 2 == 1
            and ix[0] + origin == u,
            'full odd integer source image',
        )
        ck(ix[1:] == x[1:], 'rounding retains the entire zero-image correction')
        row = [
            base[i] + sum(c[i] * z for c, z in zip(cols, ix)) for i in range(len(base))
        ]
        A, P = row[: D + 1], row[D + 1 :]
        prod = poly_product(A, data['f'][:m])
        ck(
            prod[: D + 1] == P and all(z == 0 for z in prod[D + 1 : m]),
            'exact contact through the entire original prefix',
        )
        paid = integer_bill(n, A, P)
        ck(
            paid['pair'] == [str(u.numerator), str(2**m - n * u.numerator)],
            'unchanged complete primitive source pair',
        )
        ck(
            paid['K'] == m
            and paid['value_odd'] == '1'
            and paid['D'] == paid['content'] == rec['clearing'],
            'least clearing and entire original affine content',
        )
        ck(
            F(paid['paid_to_divisor']) == F(rec['odd_upper']),
            'actual rounded original coefficient price',
        )
        g = [2**i * f for i, f in enumerate(data['f'][:m])]
        r = [sum(g[i] for i in range(D + 1 - j, m - j)) for j in range(D + 1)]
        nonzero = min(r) > 0
        guard = (n + 1) * 3 ** (D + 1) < 2**m
        ck(
            nonzero == rec['all_windows_nonzero'] and guard == rec['ceiling_guard'],
            'actual windows and ordinary-source degree ceiling',
        )
        ck(not guard or nonzero, 'source ceiling excludes every all-even high window')
        sign_lower = (
            1 + F(2 * n) * min(r) / (2**m * data['y'][m] * max(r)) if nonzero else F(1)
        )
        ck(
            sign_lower == F(rec['sign_lower']) and upper >= sign_lower,
            'full signed lower bound with actual finite endpoint',
        )
    ck(
        sum(r['exact_real_minimum'] for r in records) == 7,
        'seven certified minima and ten certified intervals',
    )
    ck(
        all(r['all_windows_nonzero'] for r in records)
        and sum(r['ceiling_guard'] for r in records) == 14,
        'complete nonzero-window and ceiling-guard counts',
    )
    print(
        'Seventeen complete surplus contacts, seven exact minima and ten intervals pass.',
        flush=True,
    )
    return records
