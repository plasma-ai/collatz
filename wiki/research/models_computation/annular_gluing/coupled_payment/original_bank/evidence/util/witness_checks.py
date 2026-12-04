"""Verify retained comparison witnesses, not the searches that found them."""
import json
import os
import random
import runpy
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ['COMPARISON_OUTPUT'])
ASSETS = HERE.parent / 'assets'
native = runpy.run_path(str(HERE / 'native.py'))
need = native['need']
P, Q, R = 243, 128, 115


def check_row(b, eps, y, d, K):
    need(0 <= d < K <= len(eps), 'comparison window domain')
    need(len(b) == d + 1 and all(isinstance(v, int) for v in b), 'integer coefficient row')
    need(all(native['conv'](b, eps, k) == 0 for k in range(d + 1, K)), 'annihilated window')
    H = sum(map(abs, b))
    need(H > 0, 'nonzero comparison')
    U = sum(v * Q**j * P**(d-j) for j, v in enumerate(b))
    V = sum(native['conv'](b, eps, j) * Q**j * P**(d-j) for j in range(d+1))
    D = P*y*U + R*V
    need(D % Q**K == 0, 'native dividend divisibility')
    return H, U, V, D


def main():
    minima = json.loads(native['MINIMA'].read_text())
    checked = sum(native['part1'](r['delta_word'], r['least_y']) for r in minima)
    rng = random.Random(395)
    for _ in range(24):
        N = rng.randrange(8, 49)
        word = ''.join(str(rng.randrange(2)) for _ in range(N))
        checked += native['part1'](word, native['native_source'](word))
    need(checked == 850, '850 carried-sequence identities')
    mixed = native['mixed_fixtures']()
    delayed = native['p10_fixture']()
    profiles = json.loads((ASSETS / 'future_rows.json').read_text())
    need(len(profiles) == len(minima) + 1, 'profile domain')
    future_count = 0
    for i, row in enumerate(profiles):
        y = row['y']
        if i < len(minima):
            need(y == minima[i]['least_y'] and row['N'] == len(minima[i]['delta_word']), 'minimizer witness identity')
        else:
            m = 14038596381612258492094717403681371
            n = native['odd_orbit'](m)[5]['n']
            need(y == 115*((n+5)//36)-9, 'one 18-block original after its first block')
        eps = native['legal_length'](y, row['legal'] + 1)
        need(len(eps) >= row['legal'], 'actual legal profile')
        native['path'](y, eps)
        for rec in row['attained'] + ([row['best']] if row['best'] else []):
            d, K, b = rec['d'], rec['K'], rec['b']
            need(K < len(eps), 'actual next digit for future failure')
            H, U, V, D = check_row(b, eps, y, d, K)
            c = native['conv'](b, eps, K)
            need(c % Q != 0 and H == rec['H'] and c == rec['cK'], 'future certificate coefficient')
            need(native['v2'](D) == 7*K + native['v2'](c), 'exact future valuation')
            lower = F(Q**K * 2**native['v2'](c), P**(d+1)*H)
            need(lower == F(rec['lower']) and lower <= y+1, 'exact future price')
            future_count += 1
    word = json.loads((ASSETS / 'height_four.json').read_text())
    eps, y = list(map(int, word['word'])), word['source']
    native['path'](y, eps)
    rows = json.loads((ASSETS / 'saturated_rows.json').read_text())
    d, K = rows['d'], rows['K']
    rec = rows['future']
    H, U, V, D = check_row(rec['b'], eps, y, d, K)
    c = native['conv'](rec['b'], eps, K)
    need(H == 106 == rec['H'] and c == rec['cK'] and c % Q != 0, 'saturated-kernel future witness')
    need(native['v2'](D) == 7*K + native['v2'](c), 'repaired future valuation')
    pair = [check_row(b, eps, y, d, len(eps)) for b in rows['pair']['b']]
    need([r[0] for r in pair] == [156, 147], 'retained pair heights')
    need(pair[0][1]*pair[1][2] != pair[1][1]*pair[0][2], 'independent evaluated pair')
    need(all(F(Q**len(eps), P**(d+1)*r[0]) <= y+1 for r in pair if r[3]), 'pair source price')
    u = F(Q, P)
    need(40*P**40*u**400/(1-u) < 1 and F(21,20)*P**2*u**41 < 1, 'parameterized finite-prefix guard from p=20')
    result = dict(carried_rows=checked, future_rows=future_count,
                  mixed=mixed, delayed=delayed, saturated_pair_heights=[r[0] for r in pair])
    (OUT / 'witness_checks.json').write_text(json.dumps(result, indent=2) + '\n')
    print('carried rows', checked, 'future rows', future_count)


if __name__ == '__main__':
    main()
