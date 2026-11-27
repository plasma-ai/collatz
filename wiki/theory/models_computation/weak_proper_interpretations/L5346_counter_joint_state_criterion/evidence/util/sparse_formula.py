"""Exact unbounded-real finite necessary formula; no solver verdict is a proof certificate."""

import z3


def build(config):
    d = config['dimension']
    s = z3.Solver()
    p = [z3.Real(f'initial_{i}') for i in range(d)]
    weights = [
        [[z3.Real(f'weight_{b}_{i}_{j}') for j in range(d)] for i in range(d)]
        for b in range(2)
    ]
    use = [
        [[z3.Bool(f'use_{b}_{i}_{j}') for j in range(d)] for i in range(d)]
        for b in range(2)
    ]
    maximum = [[z3.Bool(f'max_{b}_{i}') for i in range(d)] for b in range(2)]
    s.add(
        *[v >= 0 for v in p],
        maximum[0][0],
        z3.Not(maximum[1][0]),
        use[0][0][0],
        weights[0][0][0] >= z3.RealVal(config['zero_drift']),
    )
    if config['initial_zero']:
        s.add(*[v == 0 for v in p])
    elif config['sorted_auxiliary']:
        s.add(*[p[i] <= p[i + 1] for i in range(1, d - 1)])
    for b in range(2):
        for i in range(d):
            s.add(z3.Or(*use[b][i]))
            if config['single_min'] and (b, i) != (1, 0):
                s.add(maximum[b][i])
            if config['normalize_singletons'] and (b, i) != (1, 0):
                s.add(
                    z3.Implies(z3.PbEq([(v, 1) for v in use[b][i]], 1), maximum[b][i])
                )
            if 'fixed_types' in config:
                s.add(maximum[b][i] == (config['fixed_types'][b][i] == 'max'))
            if 'fixed_supports' in config:
                s.add(
                    *[
                        use[b][i][j] == (j in config['fixed_supports'][b][i])
                        for j in range(d)
                    ]
                )
    if config['omit_argument']:
        s.add(z3.Or(*[z3.Not(v) for mat in use for row in mat for v in row]))
    if config['genuine_odd_min']:
        s.add(z3.PbGe([(v, 1) for v in use[1][0]], 2))
    region = potential = None
    if config['odd_growth']:
        region = [z3.Bool(f'region_{i}') for i in range(d)]
        potential = [z3.Real(f'potential_{i}') for i in range(d)]
        s.add(region[0])
        for i in range(d):
            good = [
                z3.And(
                    region[j],
                    weights[1][i][j] + potential[j] >= potential[i] + z3.RealVal('1/2'),
                )
                for j in range(d)
            ]
            s.add(
                z3.Implies(
                    region[i],
                    z3.If(
                        maximum[1][i],
                        z3.Or(*[z3.And(use[1][i][j], good[j]) for j in range(d)]),
                        z3.And(*[z3.Implies(use[1][i][j], good[j]) for j in range(d)]),
                    ),
                )
            )
    cache = {1: p}

    def state(n):
        if n not in cache:
            previous = state(n // 2)
            b = n % 2
            cache[n] = [z3.Real(f'state_{n}_{i}') for i in range(d)]
            for i in range(d):
                raw = z3.Real(f'raw_{n}_{i}')
                terms = [previous[j] + weights[b][i][j] for j in range(d)]
                s.add(z3.Or(*[z3.And(use[b][i][j], raw == terms[j]) for j in range(d)]))
                s.add(
                    *[
                        z3.Implies(
                            use[b][i][j],
                            z3.If(maximum[b][i], raw >= terms[j], raw <= terms[j]),
                        )
                        for j in range(d)
                    ]
                )
                s.add(cache[n][i] == z3.If(raw >= 0, raw, 0))
        return cache[n]

    for x, y in config['comparisons']:
        s.add(x.bit_length() - 1 + state(x)[0] >= y.bit_length() - 1 + state(y)[0])
    if config['leading_drop']:
        s.add(z3.Or(*[state(2)[i] < p[i] for i in range(d)]))
    return s, dict(
        initial=p,
        weights=weights,
        support=use,
        maximum=maximum,
        region=region,
        potential=potential,
    )
