"""Exhaustive <=2 inserted-zero prefix banks at three FIXED integer sources."""
from pathlib import Path
REPO = next((p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()))
ASSETS = Path(__file__).resolve().parent.parent / 'assets'
OUTPUT = Path(__file__).resolve().parent.parent / 'output'
OUTPUT.mkdir(exist_ok=True)
import importlib.util
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('zero_insertion', HERE / 'zero_insertion.py')
zero = importlib.util.module_from_spec(spec)
spec.loader.exec_module(zero)
T, residue = (zero.exact.T, zero.exact.residue)

def banks(n, horizon):
    modulus = 1 << horizon + 2
    x, carry, odd = (n, 0, 0)
    word, values = ([], [])
    for t in range(horizon + 1):
        values.append(carry * pow(3 ** odd, -1, modulus) % modulus)
        if t < horizon:
            e = x % 2
            word.append(e)
            if e:
                carry = 3 * carry + (1 << t)
                odd += 1
            x = T(x)
    if not residue(tuple(word)) == n % (1 << horizon):
        raise RuntimeError('residue(tuple(word)) == n % (1 << horizon)')
    single, double = (set(), set())
    for a in range(horizon + 1):
        z = (2 * n + values[a]) % (modulus // 2)
        if 0 < z < n:
            single.add(z)
        for b in range(a, horizon + 1):
            z = (4 * n + values[a] + 2 * values[b]) % modulus
            if a % 31 == 0 and b % 37 == 0:
                expanded = tuple(word[:a] + [0] + word[a:b] + [0] + word[b:])
                if not z == residue(expanded):
                    raise RuntimeError('z == residue(expanded)')
            if 0 < z < n:
                double.add(z)
    for y in single | double:
        matched = zero.match(n, y, horizon, horizon - 1)
        if not matched['matched'] == horizon:
            raise RuntimeError("matched['matched'] == horizon")
        if not matched['extra'] <= 2:
            raise RuntimeError("matched['extra'] <= 2")
    return dict(horizon=horizon, single_count=len(single), double_count=len(double), total_count=len(single | double), least=min(single | double) if single | double else None, exact_bank=sorted(single | double))

def complete_envelopes(n, horizon):
    xs = [n]
    while True:
        k = len(xs) - 1
        if xs[-1] == 1:
            terminal = 3
            certificate = 'cycle_1_2'
            break
        if k >= horizon and (xs[-1] + 1) ** 3 <= 1 << 2 * (k - horizon):
            terminal = 0
            certificate = 'universal_tail_bound'
            break
        xs.append(T(xs[-1]))
        if not len(xs) < 50000:
            raise RuntimeError('len(xs) < 50000')
    depths = [(x + 1 & -(x + 1)).bit_length() - 1 for x in xs]
    envelopes = [0] * len(xs)
    envelopes[-1] = max(terminal, 3 * depths[-1])
    for t in range(len(xs) - 2, -1, -1):
        envelopes[t] = max(3 * depths[t], envelopes[t + 1] - 2)
    return (xs[:horizon + 1], depths[:horizon + 1], envelopes[:horizon + 1], certificate, len(xs) - 1)

def main():
    fixed = json.loads((ASSETS / 'zero_insertion.json').read_text())['results']
    result = []
    for case in fixed:
        n, initial = (case['original_source'], case['prescribed_input_length'])
        rows = []
        for offset in (0, 8, 16, 32):
            r = banks(n, initial + offset)
            rows.append(r)
            print(case['label'], 'fixed bits', n.bit_length(), 'horizon', r['horizon'], 'one', r['single_count'], 'two', r['double_count'], flush=True)
        for a, b in zip(rows, rows[1:]):
            if not set(b['exact_bank']) <= set(a['exact_bank']):
                raise RuntimeError("set(b['exact_bank']) <= set(a['exact_bank'])")
        xs, depths, envelopes, certificate, stop = complete_envelopes(n, initial + 64)
        empty = next((r['horizon'] for r in rows if not r['total_count']), None)
        good = []
        if empty is not None:
            for t in range(empty, len(xs)):
                if envelopes[t] == 3 * depths[t] and depths[t] <= 3 and (min(xs[:t + 1]) >= n):
                    good.append(dict(t=t, value=xs[t], depth=depths[t], envelope=envelopes[t], past_minimum=min(xs[:t + 1])))
        print('complete pd after bank extinction', case['label'], good[:1], flush=True)
        result.append(dict(label=case['label'], original_source=n, rows=rows, complete_envelope_certificate=certificate, check_stop=stop, paid_bank_extinction_with_past_floor_and_pd=good[:1]))
    (OUTPUT / 'zero_bank.json').write_text(json.dumps(result, indent=2) + '\n')
if __name__ == '__main__':
    main()
