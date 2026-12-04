"""Test literal upper-word synchronization and binary forced lower transport."""
from support import require, OUTPUT
from fractions import Fraction as F
from math import gcd
from functools import reduce
from pathlib import Path
from collections import Counter
import json
import random
from literal_sources import states, word
from closing_polynomial import run as wrap_run
from pair_projection import norm

def primitive(form):
    pairs = [(int(i), F(c)) for i, c in form]
    den = 1
    for _, c in pairs:
        den = den * c.denominator // gcd(den, c.denominator)
    gg = reduce(gcd, [int(c * den) for _, c in pairs])
    return ([(i, int(c * den) // gg) for i, c in pairs], F(gg, den))

def check_one(e, w, xs):
    f1, u1 = primitive(e['forms'][0])
    f2, u2 = primitive(e['forms'][1])
    K = len(w)
    if sum((i < K // 2 for i, _ in f1)) != 1 or sum((i < K // 2 for i, _ in f2)) != 1:
        return {'status': 'other_cluster_type'}
    if f2[1][0] < f1[1][0]:
        f1, f2, u1, u2 = (f2, f1, u2, u1)
    if [c for _, c in f1] != [c for _, c in f2]:
        return {'status': 'different_primitive_coefficients'}
    a, b, c = [i for i, _ in f1]
    aa, bb, cc = [i for i, _ in f2]
    r = bb - b
    if r < 0 or cc - c != r or w[b:bb] != w[c:cc]:
        return {'status': 'different_upper_words'}
    upper = w[b:bb]
    E = sum(upper)
    P = F(3 ** r, 2 ** E)
    if u2 / u1 != 1 / P:
        return {'status': 'different_unit_ratio'}
    ga = f1[0][1]
    if ga % 2 == 0:
        return {'status': 'even_lower_coefficient'}
    require(w[a:a + r] == upper, 'synchronization: w[a:a + r] == upper')
    eta = u1 * ga / P
    z = sum((u1 * cf * xs[i] for i, cf in f1)) - sum((u2 * cf * xs[i] for i, cf in f2))
    require(z == eta * (xs[a + r] - xs[aa]), 'synchronization: z == eta * (xs[a + r] - xs[aa])')
    require(norm(eta) >= 1, 'synchronization: norm(eta) >= 1')
    return {'status': 'synchronized', 'labels1': [a, b, c], 'labels2': [aa, bb, cc], 'word': upper, 'projected_pair': [a + r, aa], 'scalar': str(eta), 'scalar_norm': str(norm(eta))}

def make_data(seed):
    rng = random.Random(seed)
    types = [rng.randrange(2) for _ in range(76)]
    perms = [rng.randrange(4) for _ in range(76)]
    return {'types': types, 'permutations': perms, 'closing': 28 + 2 * sum(types)}

def run():
    root = OUTPUT
    retained = json.loads((root / 'block_response.json').read_text())['planar_cylinder']
    results = []
    cases = [('retained', retained, 12)] + [(str(s), make_data(s), 16) for s in range(6)]
    for s in range(3):
        data = make_data(100 + s)
        data['types'][-8:] = [1] * 8
        data['closing'] = 28 + 2 * sum(data['types'])
        cases.append((f'ones_suffix_{s}', data, 24))
    for label, data, radius in cases:
        wr = wrap_run(data, radius)
        w = word(data['types'], data['permutations'], 2, data['closing'])
        xs, _, _, _ = states(w)
        checked = [check_one(e, w, xs) for e in wr['all_endpoint_residuals']]
        stats = dict(Counter((c['status'] for c in checked)))
        record = {'label': label, 'radius': radius, 'data': data, 'stats': stats, 'residuals': wr['all_endpoint_residuals'], 'checks': checked}
        results.append(record)
        print(label, stats, flush=True)
    (root / 'synchronization.json').write_text(json.dumps(results, indent=2) + '\n')
if __name__ == '__main__':
    run()
