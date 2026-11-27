"""Native forcing/sign/multiplier checks for the new phase polynomial."""
import json
from pathlib import Path
from paths import OUTPUT, EVIDENCE, require
from pairs import source, core
from defect_intervals import resultant
HERE = OUTPUT

def main():
    out = []
    a, k, mu, c = (7, 3, 5, 1)
    word = [1, 3, 3]
    n, bits, d = source(word, mu, c)
    require(d == 3 and [n[0] // d, n[1] // d, n[4] // d] == [17, 43, 27], 'd == 3 and [n[0] // d, n[1] // d, n[4] // d] == [17, 43, 27]')
    B = 0
    defect = []
    for t, e in enumerate(word):
        depth = a * t // k - B
        require(depth in (0, 1), 'depth in (0, 1)')
        if depth:
            defect.append(a * t % k)
        B += e
    require(defect == [1], 'defect == [1]')
    N = resultant(k, {0: 1, 1: -1, 2: 1})
    require(N == 9 and core(N, (2, 5))[0] / d == 3, 'N == 9 and core(N, (2, 5))[0] / d == 3')
    out.append({'native': '5x+1 through 17', 'word': word, 'A': a, 'K': k, 'defect_interval': [1, 1], 'polynomial': [1, -1, 1], 'raw_norm': N, 'D': d, 'native_2_5_norm': 3, 'wrong_2_3_normalization_would_be_subunit': True})
    for mu, c in [(3, -1), (3, 1)]:
        n, bits, d = source([1, 2], mu, c)
        require(all((y % d == 0 for y in n)), 'all((y % d == 0 for y in n))')
        require(d == 1, 'd == 1')
        out.append({'native': f'3x{c:+d}', 'word': [1, 2], 'signed_D': -1, 'native_labels': [y // d for y in n], 'balanced_norm_floor': 1})
    filtered = json.loads((HERE / 'boundary_filters.json').read_text())
    for r in filtered:
        n, bits, d = source(r['word'])
        from math import gcd
        q = d // gcd(d, n[0])
        N = int(r['raw_norm'])
        numerator = q ** r['K'] * core(N)[0]
        require(numerator % d == 0 and numerator // d >= 1, 'numerator % d == 0 and numerator // d >= 1')
        r['literal_q_clearing_degree'] = r['K']
        r['literal_q_clearing_norm_floor'] = True
        passing = [t for t in r['filters'] if t['norm_bound_below_D']]
        print('filter-summary', r['A'], r['K'], 'qbits', q.bit_length(), 'pass', passing, flush=True)
    (HERE / 'boundary_filters.json').write_text(json.dumps(filtered, indent=2))
    (HERE / 'native_controls.json').write_text(json.dumps(out, indent=2))
if __name__ == '__main__':
    main()
