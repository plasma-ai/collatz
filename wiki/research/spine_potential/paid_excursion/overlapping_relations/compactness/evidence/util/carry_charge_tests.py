"""Exact finite arithmetic controls; no asymptotic upper estimate. Invoked by the owning evidence/main.py, with all checks active under -O."""

import json
from fractions import Fraction as F
from math import log2
from energy_tests import HERE, check, literal_data


def scalar(fr):
    return str(fr)


def main(energy, width):
    outcomes = []
    for case in energy['cases']:
        m, a, H, K = (case['m'], case['multiplier'], case['H'], case['K'])
        X, O, lam, gamma, hs = literal_data(m, a, H + K + 1)
        rows = []
        for record in case['records']:
            if not record['feasible'] or record['h'] == 0:
                continue
            h = record['h'] - 1
            paid = F(record['energy'])
            literal = sum((hs[h + j] / (j + 1) ** 2 for j in range(K + 1)))
            check(
                literal > 0 or paid == 0,
                'positive paid row has positive complete carry mass',
            )
            rows.append(
                {
                    'h': h,
                    'full_K': K,
                    'paid': scalar(paid),
                    'current_carry': scalar(hs[h]),
                    'complete_carry': scalar(literal),
                    'ratio': scalar(paid / literal) if literal else None,
                    'current_carry_zero_with_positive_cost': not hs[h] and paid > 0,
                    'unit_complete_bound_fails': paid > literal,
                    'endpoint': X[h + K + 1],
                }
            )
        outcomes.append(
            {
                'schedule': 'fixed_width',
                'm': m,
                'multiplier': a,
                'H': H,
                'K': K,
                'records': rows,
            }
        )
    m = width['m']
    H, K = (width['heights'][1], max((r['full_K'] for r in width['records'])))
    X, O, lam, gamma, hs = literal_data(m, 3, H + K + 1)
    rows = []
    carry_total = F(0)
    for record in width['records']:
        h, k = (record['old_h'], record['full_K'])
        paid = max(F(0), F(record['net']))
        literal = sum((hs[h + j] / (j + 1) ** 2 for j in range(k + 1)))
        carry_total += literal
        check(literal > 0 or paid == 0, 'complete nonnegative charge')
        rows.append(
            {
                'h': h,
                'full_K': k,
                'paid': scalar(paid),
                'current_carry': scalar(hs[h]),
                'complete_carry': scalar(literal),
                'ratio': scalar(paid / literal) if literal else None,
                'current_carry_zero_with_positive_cost': not hs[h] and paid > 0,
                'unit_complete_bound_fails': paid > literal,
                'endpoint': X[h + k + 1],
            }
        )
    start = width['heights'][0]
    check(
        carry_total <= 2 * sum(hs[start:]),
        'complete overlapping carry is paid once with weight at most two',
    )
    outcomes.append(
        {
            'schedule': 'changing_width',
            'm': m,
            'multiplier': 3,
            'heights': width['heights'],
            'total_complete_carry': scalar(carry_total),
            'records': rows,
        }
    )
    for row in outcomes:
        values = [F(r['ratio']) for r in row['records'] if r['ratio'] is not None]
        pass
    return {'cases': outcomes}
