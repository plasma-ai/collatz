"""Natural-arithmetic checker and positive calibrations for the cone template."""

import json

from .rewrites import rules, need


def known(which):
    need(which in ('odd', 'even'), 'known calibration')
    model = {}
    bound = 1 if which == 'odd' else 4
    for s in 'ft012':
        if which == 'odd':
            slope, constant = {
                'f': (0, 0),
                't': (1, 1),
                '0': (0, 0),
                '1': (0, 0),
                '2': (1, 0),
            }[s]
        else:
            slope, constant = (2, 1 + (s == 't')) if s in 'ft' else (3, int(s) + 2)
        model[f'M_{s}_0_0'] = slope
        model[f'M_{s}_0_1'] = constant
    model['a_0'] = int(which == 'odd')
    for a in (1, 2):
        for b in range(3):
            active = which == 'even' or (2 * a + b) % 3 == 2
            model[f'r_{a}_{b}_0_0'] = int(active)
            model[f'r_{a}_{b}_0_1'] = 0
            model[f'r_{a}_{b}_1_0'] = 0
            model[f'r_{a}_{b}_1_1'] = 1
    for a in (1, 2):
        for b in range(3):
            for h in (0, 1):
                row = [model[f'r_{a}_{b}_{h}_{i}'] for i in (0, 1)]
                for e, s in enumerate('ft'):
                    slope = model[f'M_{s}_0_0']
                    constant = model[f'M_{s}_0_1']
                    image = [row[0] * slope, row[0] * constant + row[1]]
                    na, nb = 2 * a % 3, (a * e + b) % 3
                    first = model[f'r_{na}_{nb}_0_0']
                    need(first or image[0] == 0, 'known cone closes')
                    model[f'k_{a}_{b}_{h}_{s}_0'] = image[0] if first else 0
                    model[f'k_{a}_{b}_{h}_{s}_1'] = image[1]
    return {
        'dimension': 1,
        'coefficient_bound': bound,
        'offset': 1,
        'partial_O_Q': False,
        'rays': 2,
        'only_dynamic': which,
        'strict': {'f': which == 'even', 't': which == 'odd'},
        'model': model,
    }


def verify(record):
    d, bound, ray_count = (
        record['dimension'],
        record['coefficient_bound'],
        record['rays'],
    )
    m = record['model']
    need(all(isinstance(v, int) and v >= 0 for v in m.values()), 'natural coefficients')
    need(
        all(
            v <= (max(2, bound) if key.startswith('k_') else bound)
            for key, v in m.items()
        ),
        'declared coefficient bounds',
    )
    M = {
        s: [[m[f'M_{s}_{i}_{j}'] for j in range(d + 1)] for i in range(d)]
        + [[0] * d + [1]]
        for s in 'ft012'
    }
    labels = [(a, b) for a in (1, 2) for b in range(3)]
    rows = {
        (g, h): [m[f'r_{g[0]}_{g[1]}_{h}_{i}'] for i in range(d + 1)]
        for g in labels
        for h in range(ray_count)
    }
    seed = [m[f'a_{i}'] for i in range(d)] + [1]
    need(any(rows[(1, 0), 0][:d]), 'nonzero terminal row')

    def rowmul(r, A):
        return [sum(r[i] * A[i][j] for i in range(d + 1)) for j in range(d + 1)]

    def matrixmul(A, B):
        return [
            [sum(A[i][k] * B[k][j] for k in range(d + 1)) for j in range(d + 1)]
            for i in range(d + 1)
        ]

    def scan(word):
        A = [[int(i == j) for j in range(d + 1)] for i in range(d + 1)]
        for s in word:
            A = matrixmul(M[s], A)
        return A

    for g in labels:
        a, b = g
        for h in range(ray_count):
            for e, s in enumerate('ft'):
                ng = (2 * a % 3, (a * e + b) % 3)
                target = [
                    sum(
                        m[f'k_{a}_{b}_{h}_{s}_{t}'] * rows[ng, t][i]
                        for t in range(ray_count)
                    )
                    for i in range(d + 1)
                ]
                need(rowmul(rows[g, h], M[s]) == target, 'exact cone closure')
    strict = record['strict']
    need(strict['f'] or strict['t'], 'one dynamic kind pays')
    only = record.get('only_dynamic')
    _, all_rules = rules(3, record['offset'])
    if record.get('partial_O_Q'):
        all_rules[9] = ('D', 'ttf', 'tt')
    required = (3 + record['offset']) // 2
    checks = 0
    for kind, lhs, rhs in all_rules:
        event = 't' if lhs == 't' else 'f'
        if kind == 'D' and only and event != ('t' if only == 'odd' else 'f'):
            continue
        A, B = scan(lhs), scan(rhs)
        allowed = (
            [(1, 0)]
            if kind == 'D'
            else [g for g in labels if (g[0] * int(lhs[-1]) + g[1]) % 3 == required]
        )
        for g in allowed:
            for h in (0,) if kind == 'D' else range(ray_count):
                left, right = rowmul(rows[g, h], A), rowmul(rows[g, h], B)
                if kind == 'B':
                    need(
                        sum(x * y for x, y in zip(left, seed))
                        >= sum(x * y for x, y in zip(right, seed)),
                        'boundary inequality',
                    )
                else:
                    need(
                        all(x >= y for x, y in zip(left, right)),
                        'guarded carry or dynamic inequality',
                    )
                    if kind == 'D' and strict[event]:
                        need(left[-1] > right[-1], 'strict dynamic payment')
                checks += 1
    return checks


def main():
    results = []
    for which in ('odd', 'even'):
        record = known(which)
        checks = verify(record)
        bad = dict(record)
        del bad['only_dynamic']
        try:
            verify(bad)
        except ValueError:
            rejected = True
        else:
            rejected = False
        need(rejected, 'known subsystem rank must fail the full system')
        results.append(
            {
                'subsystem': which,
                'inequalities': checks,
                'full_system_rejected': rejected,
            }
        )
    print(json.dumps(results, sort_keys=True))


if __name__ == '__main__':
    main()
