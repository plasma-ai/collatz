"""Exact secants checks. Called by ../main.py; all failures survive python -O."""

from __future__ import annotations


def run(source_data):
    import sys
    from pathlib import Path

    util = Path(__file__).resolve().parents[3] / 'evidence' / 'util'
    sys.path.insert(0, str(util))
    import sys
    from fractions import Fraction as Q
    from pathlib import Path

    from completion import bank_data
    from forks import fork_data
    from histories import history

    z = 704
    H = history(z, 3, 10000)
    zs, bs, As, Es = H
    cuts = [(1, (13, 22, 46)), (2, (12, 37, 41)), (2, (21, 37, 41))]
    rs = [fork_data(H, 3, d, *abc) for d, abc in cuts]
    L = Q(z) + Q(Es[53], As[53])
    R = L / (L - z + 1)
    rows = []
    for r in rs:
        i, j, k = [t + r['d'] for t in r['starts']]
        hs = []
        for u, v in [(i, j), (j, k)]:
            h = (Q(As[u], 2**u) - Q(As[v], 2**v)) / (zs[u] - zs[v])
            Cu, Cv = (Q(z) + Q(Es[u], As[u]), Q(z) + Q(Es[v], As[v]))
            if not h == 1 / Cu + Q(zs[v], zs[u] - zs[v]) * (Cv - Cu) / (Cu * Cv):
                raise AssertionError(
                    'Exact obligation: h == 1 / Cu + Q(zs[v], zs[u] - zs[v]) * (Cv - Cu) / (Cu * Cv)'
                )
            hs.append(h)
        e = r['eval_F'] if 'eval_F' in r else r['F'][0] * z + r['F'][1]
        kap = bank_data(H, r)['K'][0]
        if not Q(r['F'][0], e) == (3 * hs[0] - hs[1]) / 2:
            raise AssertionError(
                "Exact obligation: Q(r['F'][0], e) == (3 * hs[0] - hs[1]) / 2"
            )
        if not Q(kap, e) == (hs[0] - hs[1]) / 2:
            raise AssertionError('Exact obligation: Q(kap, e) == (hs[0] - hs[1]) / 2')
        rows.append(dict(e=e, kappa=kap, h=hs))
    data = source_data
    tests = [
        ('small_cost_counterexample', [2, -17, 0], [-1, 2, 0]),
        (
            'three_bank_pure_square',
            data['actual_source_pure_completion']['raw_first_weights'],
            data['actual_source_pure_completion']['raw_zero_weights'],
        ),
    ]
    out = []
    for name, us, ts in tests:
        e = sum((u * r['e'] for u, r in zip(us, rows)))
        AA = sum(
            (u * r['F'][0] + t * s['kappa'] for u, t, r, s in zip(us, ts, rs, rows))
        )
        if not e != 0:
            raise AssertionError('Exact obligation: e != 0')
        actual = Q(AA, e)
        terms = [
            (Q(r['e'] * (3 * u + t), 2 * e), r['h'][0]) for u, t, r in zip(us, ts, rows)
        ]
        terms += [
            (Q(-r['e'] * (u + t), 2 * e), r['h'][1]) for u, t, r in zip(us, ts, rows)
        ]
        if not sum((w for w, h in terms)) == 1:
            raise AssertionError('Exact obligation: sum((w for w, h in terms)) == 1')
        predicted = sum((w * h for w, h in terms))
        if not predicted == actual:
            raise AssertionError('Exact obligation: predicted == actual')
        delta = max((abs(h - 1 / L) for w, h in terms if w))
        W = sum((abs(w) for w, h in terms))
        error = abs(actual - 1 / L)
        if not error <= delta * W:
            raise AssertionError('Exact obligation: error <= delta * W')
        D = abs(actual) + abs(1 - z * actual)
        if not D >= 1 / R - (z + 1) * error:
            raise AssertionError('Exact obligation: D >= 1 / R - (z + 1) * error')
        out.append(
            dict(
                name=name,
                coefficient_cost=sum(map(abs, us)) + sum(map(abs, ts)),
                reference_L=str(L),
                reference_R=str(R),
                leading_to_value_ratio=str(actual),
                secant_delta=str(delta),
                weighted_condition_number=str(W),
                charged_error_bound=str(delta * W),
                actual_error=str(error),
                real_ratio=str(1 / D),
                smallness_satisfied=delta * W < 1 / ((z + 1) * R),
            )
        )
    return out
