"""Exact finite arithmetic controls; no asymptotic upper estimate. Invoked by the owning evidence/main.py, with all checks active under -O."""

import json
import sys
from fractions import Fraction as F
from math import lcm, log2
from pathlib import Path

HERE = Path(__file__).resolve().parent
from native import orbit

sys.set_int_max_str_digits(0)


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)))


def inner(a, b, weights):
    return sum((x * y * w for x, y, w in zip(a, b, weights)))


def literal_data(m, a, blocks):
    X, powers, carries, odds = orbit(m, blocks, a=a)
    lam = [F(a**o, 16**j) for j, o in enumerate(odds)]
    gamma = [F(x) / l for x, l in zip(X, lam)]
    hs = [gamma[j + 1] - gamma[j] for j in range(blocks)]
    for j, h in enumerate(hs):
        check(h == F(16**j * carries[j], a ** odds[j + 1]), 'literal increment')
    return (X, odds, lam, gamma, hs)


def states(m, a, H, K):
    X, odds, lam, gamma, hs = literal_data(m, a, H + K + 1)
    weights = [(j + 1) ** 2 for j in range(K + 1)]
    y = [gamma[j] / weights[j] for j in range(K + 1)]
    q = y[:]
    d0 = inner(q, q, weights)
    old_d = d0
    orthogonal_rows = []
    rows = []
    all_states = []
    total_energy = F(0)
    for h in range(H + 1):
        if h:
            i = h - 1
            f = [hs[i + j] / weights[j] for j in range(K + 1)]
            rows.append(hs[i : i + K + 1])
            p = f[:]
            for old, old_norm in orthogonal_rows:
                scale = inner(p, old, weights) / old_norm
                p = [x - scale * v for x, v in zip(p, old)]
            p2 = inner(p, p, weights)
            if p2:
                yp = inner(y, p, weights)
                zeta2 = yp**2 / p2
                q = [x - yp * v / p2 for x, v in zip(q, p)]
                orthogonal_rows.append((p, p2))
            else:
                zeta2 = F(0)
            new_d = inner(q, q, weights)
            check(new_d == old_d - zeta2, 'Bessel source-reserve identity')
            if not new_d:
                all_states.append({'h': h, 'feasible': False, 'source_reserve': '0'})
                break
            energy = zeta2 / (old_d * new_d)
            total_energy += energy
            beta = [v / new_d for v in q]
            previous_beta = all_states[-1]['beta']
            correction = [v - u for v, u in zip(beta, previous_beta)]
            check(
                inner(previous_beta, correction, weights) == 0,
                'orthogonal source-normalized innovation',
            )
            check(
                inner(correction, correction, weights) == energy,
                'paid energy with projected denominator',
            )
            check(
                1 / new_d == 1 / d0 + total_energy,
                'initial boundary plus all squared charges',
            )
            old_d = new_d
        else:
            energy = F(0)
            zeta2 = F(0)
            beta = [v / d0 for v in q]
        check(dot(beta, gamma[: K + 1]) == 1, 'actual source pairing')
        check(all((dot(beta, row) == 0 for row in rows)), 'all carry rows')
        check(inner(beta, beta, weights) == 1 / old_d, 'complete norm')
        all_states.append(
            {
                'h': h,
                'feasible': True,
                'beta': beta,
                'energy': energy,
                'bessel_drop': zeta2,
                'source_reserve': old_d,
                'squared_cost': 1 / old_d,
            }
        )
    live = [row for row in all_states if row['feasible']]
    final = live[-1]
    beta = final['beta']
    actual = [b / l for b, l in zip(beta, lam)]
    den = lcm(*(v.denominator for v in actual))
    c = [int(v * den) for v in actual]
    check(dot(c, X[: K + 1]) == den, 'integer source after full clearing')
    check(den % 16 ** final['h'] == 0, 'full binary terminal divisibility')
    for i in range(final['h'] + 1):
        check(
            dot(beta, gamma[i : i + K + 1]) == 1, 'all normalized transported sources'
        )
        value = sum(
            (F(c[j] * a ** odds[j] * X[i + j], a ** odds[i + j]) for j in range(K + 1))
        )
        check(value == F(den, 16**i), 'all literal transported sources')
    summary = {
        'm': m,
        'multiplier': a,
        'H': H,
        'K': K,
        'first_infeasible_height': next(
            (r['h'] for r in all_states if not r['feasible']), None
        ),
        'initial_squared_cost': str(1 / d0),
        'final_squared_cost': str(final['squared_cost']),
        'initial_log2_norm': log2(1 / d0) / 2,
        'final_log2_norm': log2(final['squared_cost']) / 2,
        'reserve_fraction': str(final['source_reserve'] / d0),
        'reserve_fraction_float': float(final['source_reserve'] / d0),
        'actual_source': den,
        'source_bits': den.bit_length(),
        'source_quotient': den // 16 ** final['h'],
        'integer_vector': c,
        'endpoint': X[final['h'] + K],
        'projection_has_both_signs': any(
            (min(r['beta']) < 0 < max(r['beta']) for r in live)
        ),
        'records': [
            {k: str(v) if isinstance(v, F) else v for k, v in r.items() if k != 'beta'}
            for r in all_states
        ],
    }
    return (summary, all_states)


def main():
    cases = [
        (1, 3, 2, 4),
        (27, 3, 6, 8),
        (31, 3, 6, 8),
        (63728127, 3, 12, 20),
        (63728127, 3, 20, 28),
        (-5, 3, 8, 8),
        (-17, 3, 12, 12),
        (7, 5, 8, 12),
        (2**255 - 1, 3, 8, 12),
    ]
    outputs = []
    for case in cases:
        summary, ignored = states(*case)
        if case[0] in (1, -5, -17):
            check(
                summary['first_infeasible_height'] == {1: 1, -5: 3, -17: 11}[case[0]],
                'repeated-state source infeasibility control',
            )
        if case[0] == 27:
            check(
                F(summary['final_squared_cost'])
                > 2 * F(summary['initial_squared_cost']),
                'Bessel cannot fund all paid energy with the initial source cost',
            )
        outputs.append(summary)
        pass
    narrow, narrow_states = states(63728127, 3, 10, 18)
    wide, wide_states = states(63728127, 3, 11, 24)
    a = narrow_states[10]['beta'] + [F(0)] * 6
    b = wide_states[10]['beta']
    c = wide_states[11]['beta']
    weights = [(j + 1) ** 2 for j in range(25)]
    width_delta = [x - y for x, y in zip(a, b)]
    row_delta = [x - y for x, y in zip(c, b)]
    omega2 = inner(width_delta, width_delta, weights)
    eta2 = inner(row_delta, row_delta, weights)
    Ea = narrow_states[10]['squared_cost']
    Eb = wide_states[10]['squared_cost']
    Ec = wide_states[11]['squared_cost']
    check(omega2 == Ea - Eb, 'full width release')
    check(eta2 == Ec - Eb, 'new-row energy at full width')
    check(Ec == Ea - omega2 + eta2, 'combined width and row identity')
    change = {
        'm': 63728127,
        'h': 10,
        'old_K': 18,
        'new_K': 24,
        'old_energy': str(Ea),
        'width_release': str(omega2),
        'new_row_energy': str(eta2),
        'new_energy': str(Ec),
        'width_release_over_new_row_energy': str(omega2 / eta2),
    }
    pass
    return {'cases': outputs, 'width_change': change}
