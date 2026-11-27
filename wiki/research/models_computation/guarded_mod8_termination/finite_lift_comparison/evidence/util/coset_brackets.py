"""Complete joint bracket test for every attained fixed-denominator coset."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
from additional_walls import pool
from joint_bracket import run, R
HERE = Path(__file__).resolve().parents[1] / 'output'

def make_actual_tail(b, D, period):
    carry, pre = (-b, 0)
    if not carry % D != 0:
        raise ValueError('Failed mathematical obligation: carry % D != 0')
    while not -D < carry < 0:
        carry = (carry - (carry & 1) * D) // 2
        pre += 1
    start = carry
    data = bytearray(period)
    for i in range(period):
        bit = carry & 1
        data[period - 1 - i] = bit
        carry = (carry - bit * D) // 2
    if not carry == start:
        raise ValueError('Failed mathematical obligation: carry == start')
    raw = bytes(data)
    if not (raw + raw[:4]).find(bytes((1, 0, 0, 1, 0))) >= 0:
        raise ValueError('Failed mathematical obligation: (raw + raw[:4]).find(bytes((1, 0, 0, 1, 0))) >= 0')
    return (np.frombuffer(data, dtype=np.uint8), pre)

def single_margins(record):
    a = np.array(record['1to2_counts']).reshape(6, 3, 3, 6, 2, 3)
    b = np.array(record['2to1_counts']).reshape(6, 3, 3, 6, 2, 3)
    ma = np.zeros((6, 3, 3, 2, 3), dtype=np.int64)
    mb = np.zeros_like(ma)
    for s, (l1, l2) in enumerate(R):
        ma[:, :, l2] += a[:, :, :, s].sum(axis=1)
        mb[:, :, l1] += b[:, :, :, s].sum(axis=2)
    lo, hi, m, total = (F(record['log_lower']), F(record['log_upper']), record['parity_length'], record['joint_period'])
    summary = []
    for typ, counts in ((1, mb), (2, ma)):
        low = []
        high = []
        ratios = []
        for g, q, l, b, x in np.ndindex(counts.shape):
            rate = (F(4, 7), F(2, 7), F(1, 7))[l] * (F(2, 7), F(1, 7), F(1, 14))[x] / 18 if typ == 1 else (F(2, 5), F(2, 5), F(1, 5))[l] * (F(2, 5), F(2, 5), F(1, 5))[x] / 36
            freq = F(int(counts[g, q, l, b, x]), total)
            low.append(lo * rate - m * freq)
            high.append(hi * rate - m * freq)
            ratios.append(freq / rate)
        summary.append({'type': typ, 'negative': sum((x < 0 for x in high)), 'positive': sum((x > 0 for x in low)), 'minimum_lower': str(min(low)), 'maximum_frequency_over_rate': str(max(ratios))})
    return summary

def main():
    families = json.loads((HERE / 'numerator_cosets_out.json').read_text())
    records = []
    summaries = []
    for family in families:
        results = []
        A, B = (family['A'], family['B'])
        k, m, D = (family['ones'], family['parity_length'], family['denominator'])
        for ci, coset in enumerate(family['cosets']):
            period = coset['period']
            if not period <= 10 ** 7:
                raise ValueError('Failed mathematical obligation: period <= 10 ** 7')
            b = coset['representative']['offset']
            r = run(None, period, tail_data=make_actual_tail(b, D, period), parameters=(k, m))
            r.update({'A': A, 'B': B, 'coset': ci, 'denominator': D, 'offset': b, 'parity_word': coset['representative']['word']})
            check = {name: pool(r, name) for name in ('1to2', '2to1')}
            singles = single_margins(r)
            passed = all((x['proved_positive'] == x['cells'] for x in check.values())) and all((x['positive'] == 324 for x in singles))
            certified_fail = any((x['proved_negative'] > 0 for x in check.values())) or any((x['negative'] > 0 for x in singles))
            if not (passed or certified_fail):
                raise ValueError('Failed mathematical obligation: passed or certified_fail')
            row = {'coset': ci, 'passed': passed, 'certified_fail': certified_fail, 'checks': check, 'singles': singles, 'joint_period': r['joint_period'], 'phase_twists': r['phase_twists'], 'ordinary_order': r['ordinary_order']}
            results.append(row)
            records.append(r)
            print(f"A={A} B={B} coset={ci} pass={passed} negatives={check['1to2']['proved_negative']},{check['2to1']['proved_negative']}", flush=True)
        summary = {'A': A, 'B': B, 'denominator': D, 'cosets': len(results), 'passed': sum((x['passed'] for x in results)), 'allowed_ratio_lower': results[0]['checks']['1to2']['allowed_ratio_lower'], 'allowed_ratio_upper': results[0]['checks']['1to2']['allowed_ratio_upper'], 'best_worst_ratio': {}, 'worst_worst_ratio': {}, 'per_coset': results}
        for name in ('1to2', '2to1'):
            ratios = [F(x['checks'][name]['max_frequency_over_rate']) for x in results]
            summary['best_worst_ratio'][name] = str(min(ratios))
            summary['worst_worst_ratio'][name] = str(max(ratios))
        summaries.append(summary)
        print('SUMMARY', json.dumps({k: v for k, v in summary.items() if k != 'per_coset'}), flush=True)
    (HERE / 'coset_brackets_out.json').write_text(json.dumps(summaries, indent=2) + '\n')
    (HERE / 'coset_bracket_counts.json').write_text(json.dumps(records, separators=(',', ':')) + '\n')
if __name__ == '__main__':
    main()
