"""Test quality-slack certificates without assuming both inputs are already good.

Only declared literal output rows are tested. The third endpoint is selected
from the fixed original's full-pd anchors. All lookahead is reanchored at T.
"""

from literal import output_path

from fractions import Fraction as F
import json
import literal as j


def certify(n, cuts, offsets, q, T, prior):
    hs, D = j.complete_history(n)
    anchors = prior + cuts
    j.need(
        all(
            D[t] == 3 * j.order(hs[t]['x'] + 1, 2)
            and min(z['x'] for z in hs[: t + 1]) >= n
            for t in anchors
        ),
        'full-pd whole floor',
    )
    y, z = [j.partial_rows(j.original(n, t), o)[q] for t, o in zip(cuts, offsets)]
    target = j.pair(y, z, hs[T])
    j.need(target['Q'] >= 1, 'declared good target')
    best = None
    candidates = qualifying = 0
    for i in prior:
        if i >= cuts[0] or hs[i]['s'] >= hs[cuts[0]]['s']:
            continue
        for off in range(1, i + 1):
            levels = j.partial_rows(j.original(n, i), off)
            if q not in levels:
                continue
            x = levels[q]
            a, b, c = j.pair(x, y, hs[T]), j.pair(x, z, hs[T]), target
            if a is None or b is None or a['ray'] == b['ray']:
                continue
            W = [2 ** (r['N'] + r['k']) * r['p'] for r in (x, y, z)]
            alpha, beta, gamma = W[1] * b['G'], W[2] * a['G'], W[0] * c['G']
            lp, mp = (
                F(abs(alpha) * b['g'], abs(gamma) * c['g']),
                F(abs(beta) * a['g'], abs(gamma) * c['g']),
            )
            lq, mq = (
                F(abs(alpha) * 2 ** b['nu'], abs(gamma) * 2 ** c['nu']),
                F(abs(beta) * 2 ** a['nu'], abs(gamma) * 2 ** c['nu']),
            )
            price_bound = lp * b['price'] + mp * a['price']
            quality_lower = 1 / (lq / b['Q'] + mq / a['Q'])
            need = j.need
            need(
                c['price'] <= price_bound and c['Q'] >= quality_lower,
                'coupled inequalities',
            )
            ca, cb = (
                F(alpha * b['g'], gamma * c['g']),
                F(-beta * a['g'], gamma * c['g']),
            )
            need(
                all(
                    c['local'][u] == ca * b['local'][u] + cb * a['local'][u]
                    for u in (0, 1)
                ),
                'complete signed component identity',
            )
            candidates += 1
            if quality_lower < 1:
                continue
            qualifying += 1
            rec = dict(
                cuts=[i, *cuts],
                offsets=[off, *offsets],
                q=q,
                T=T,
                W=W,
                rows=[a, b, c],
                price_bound=price_bound,
                quality_lower=quality_lower,
                signed_local_weights=[ca, cb],
                quality_weights=[lq, mq],
                original_positive_combination=F(alpha, gamma) > 0
                and F(-beta, gamma) > 0,
            )
            if best is None or price_bound < best['price_bound']:
                best = rec
    j.need(best is not None, 'quality slack actually certifies a declared target')
    return dict(
        n=n, target=target, candidates=candidates, qualifying=qualifying, best=best
    )


if __name__ == '__main__':
    cases = [
        (4194303, [45, 48], [23, 32], 2, 45, [22, 26, 38, 40]),
        (4194303, [40, 47], [18, 25], 1, 45, [22, 26, 38]),
        (
            129999294555010143092735,
            [88, 96],
            [86, 75],
            2,
            96,
            [77, 78, 81, 82, 83, 84, 86, 87],
        ),
        (
            129999294555010143092735,
            [88, 96],
            [86, 75],
            1,
            96,
            [77, 78, 81, 82, 83, 84, 86, 87],
        ),
    ]
    out = [certify(*c) for c in cases]
    for first, second in ((out[0], out[1]), (out[2], out[3])):
        a, b = first['target']['ray'], second['target']['ray']
        j.need(a[0] * b[1] != a[1] * b[0], 'independent original output pair')
        j.need(first['best']['T'] == second['best']['T'], 'one common original cut')
    output_path('target_triangle.json').write_text(
        json.dumps(out, default=str, indent=2) + '\n'
    )
    print(
        json.dumps(
            [
                {
                    'n': r['n'],
                    'local': r['target']['local'],
                    'actual_price': r['target']['price'],
                    'T': r['best']['T'],
                    'cuts': r['best']['cuts'],
                    'q': r['best']['q'],
                    'offsets': r['best']['offsets'],
                    'price_bound': str(r['best']['price_bound']),
                    'quality_lower': str(r['best']['quality_lower']),
                    'input_Q': [str(z['Q']) for z in r['best']['rows'][:2]],
                    'signed_local_weights': [
                        str(x) for x in r['best']['signed_local_weights']
                    ],
                }
                for r in out
            ]
        )
    )
