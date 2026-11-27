"""Exact finite arithmetic controls; no asymptotic upper estimate. Invoked by the owning evidence/main.py, with all checks active under -O."""

import json
from fractions import Fraction as F
from math import lcm
from energy_tests import HERE, check, literal_data, states


def main():
    output = []
    for m, H, K in [
        (27, 6, 6),
        (27, 7, 7),
        (31, 6, 6),
        (63728127, 40, 48),
        (63728127, 46, 46),
    ]:
        case, records = states(m, 3, H, K)
        X, O, lam, gamma, hs = literal_data(m, 3, H + K + 1)
        cur, power, den, first_dip = (m, 1, 1, None)
        for step in range(1, 4 * (H + K) + 1):
            odd = cur % 2
            if odd:
                power *= 3
            den *= 2
            cur = (3 * cur + 1) // 2 if odd else cur // 2
            if power < den and first_dip is None:
                first_dip = step
        sigma = first_dip
        if sigma is None:
            for step in range(4 * (H + K) + 1, 10001):
                odd = cur % 2
                if odd:
                    power *= 3
                den *= 2
                cur = (3 * cur + 1) // 2 if odd else cur // 2
                if power < den:
                    sigma = step
                    break
        check(
            sigma == {27: 59, 31: 56, 63728127: 376}[m],
            'first scalar-step coefficient dip control',
        )
        ratios = []
        for row in records[1:]:
            if not row['feasible']:
                continue
            h = row['h'] - 1
            carry = sum((hs[h + j] / (j + 1) ** 2 for j in range(K + 1)))
            paid = row['energy']
            check(
                carry > 0 or paid == 0, 'nonzero energy has nonzero literal carry row'
            )
            ratios.append(
                {
                    'old_h': h,
                    'paid': str(paid),
                    'carry': str(carry),
                    'ratio': str(paid / carry) if carry else '0',
                    'violates_one': paid > carry,
                    'zero_same_block': hs[h] == 0 and paid > 0,
                }
            )
        worst = max(ratios, key=lambda r: F(r['ratio']))
        witnesses = []
        selected = {r['old_h'] for r in ratios if r['zero_same_block']}
        if worst['violates_one']:
            selected.add(worst['old_h'])
        for old_h in sorted(selected):
            pair = {}
            for label, at in [('before', old_h), ('after', old_h + 1)]:
                beta = records[at]['beta']
                coefficients = [b / l for b, l in zip(beta, lam)]
                source = lcm(*(v.denominator for v in coefficients))
                vector = [int(v * source) for v in coefficients]
                check(
                    sum((c * x for c, x in zip(vector, X))) == source,
                    'counterexample actual source',
                )
                check(source % 16**at == 0, 'counterexample full terminal divisibility')
                pair[label] = {'height': at, 'source': source, 'vector': vector}
            witnesses.append({'old_h': old_h, **pair})
        result = {
            'm': m,
            'H': H,
            'K': K,
            'paid_terminal_step': 4 * (H + K),
            'first_dip_within_paid_record': first_dip,
            'all_paid_states_live': first_dip is None,
            'sigma': sigma,
            'largest_ratio': worst,
            'source': case['actual_source'],
            'source_bits': case['source_bits'],
            'vector': case['integer_vector'],
            'records': ratios,
            'counterexample_witnesses': witnesses,
        }
        output.append(result)
        pass
    return {'cases': output}
