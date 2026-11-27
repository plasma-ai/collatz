"""Actual sources and signed/five controls for the normalized repair."""
from checks import OUT, ROOT, require
from pathlib import Path
import json, math
from normalized_hankel import test, value, v2int

def run_word(seed, base, toll, count):
    x = seed
    runs = []
    banks = []
    values = []
    for j in range(count):
        y = (base - 2) * x + toll
        require(y > 0, 'controls: y > 0')
        d = v2int(y)
        runs.append(d)
        banks.append(y >> d)
        values.append(x)
        for k in range(d):
            require(x % 2, 'controls: x % 2')
            x = (base * x + toll) // 2
        require(x % 2 == 0, 'controls: x % 2 == 0')
        x //= 2
    for j in range(count - 1):
        require((1 << runs[j + 1] + 1) * banks[j + 1] == base ** runs[j] * banks[j] + toll, 'controls: (1 << runs[j + 1] + 1) * banks[j + 1] == base ** runs[j] * banks[j] + toll')
    return (runs, banks, values)

def main():
    out = {'actual': [], 'formal_regular': [], 'endpoint_audit': []}
    for seed, base, toll in ((7, 3, 1), (5, 3, -1), (1, 5, 1)):
        runs, banks, values = run_word(seed, base, toll, 30)
        for n in (2, 3, 4, 6):
            row = {'seed': seed, 'base': base, 'toll': toll, 'n': n, 'depths': runs[:2 * n], 'source_bank': banks[0], **test(runs, n, base=base, toll=toll)}
            if not row.get('identically_zero'):
                P = list(map(int, row['coefficients']))
                z = value(P, banks[0])
                require((banks[0] - int(row['least_source'])) % (1 << row['source_modulus_bits']) == 0, "controls: (banks[0] - int(row['least_source'])) % (1 << row['source_modulus_bits']) == 0")
                row['evaluates_to_zero'] = z == 0
                if z:
                    require(v2int(z) >= row['v2_fixed_divisor'], "controls: v2int(z) >= row['v2_fixed_divisor']")
                    H = sum(map(abs, P))
                    deg = row['degree']
                    require(1 << row['v2_fixed_divisor'] <= H * banks[0] ** deg, "controls: 1 << row['v2_fixed_divisor'] <= H * banks[0] ** deg")
                if seed == 5 and base == 3:
                    require(z == 0, 'controls: z == 0')
            print('actual', seed, base, toll, n, row.get('margin_per_degree'), row.get('evaluates_to_zero'), flush=True)
            out['actual'].append(row)
    for base in (3, 5):
        row = {'base': base, **test([3 + j for j in range(30)], 12, base=base)}
        print('regular', base, row['margin_per_degree'], flush=True)
        out['formal_regular'].append(row)
    for filename in ('normalized_hankel.json', 'defect_test.json'):
        data = json.loads((OUT / filename).read_text())
        rows = data if isinstance(data, list) else data['bounded_defects'] + [r[k] for r in data['single_defects'] for k in ('base', 'single_defect')]
        zero_count = 0
        for row in rows:
            if row.get('identically_zero'):
                continue
            z = value(list(map(int, row['coefficients'])), int(row['least_source']))
            if z == 0:
                zero_count += 1
        require(zero_count == 0, 'controls: zero_count == 0')
        out['endpoint_audit'].append({'file': filename, 'rows': len(rows), 'zeros': zero_count})
    (OUT / 'controls.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
