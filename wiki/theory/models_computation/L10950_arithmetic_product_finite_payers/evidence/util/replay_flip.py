"""Exact author evidence; failures raise under optimized Python too."""

from pathlib import Path
import sys
REPO = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
BANK = REPO / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence' / 'assets'
sys.path.insert(0, str(REPO / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence' / 'util'))
D = Path(__file__).resolve().parents[1] / 'assets'
O = Path(__file__).resolve().parents[1] / 'output'
O.mkdir(exist_ok=True)

from pathlib import Path
from fractions import Fraction as Q
import json, sys, math
import guarded as base
rec = json.loads(base.INPUT.read_text())[0]
src, tgt, live, counts, pruning = base.input_check(rec)
cert = json.loads((D / 'flip_exact.json').read_text())
features = cert['names']
coeff = [Q(c) for c in cert['coefficients']]
base.require(len(features) == len(coeff) == 66 and all((c >= 0 for c in coeff)), 'nonnegative 66-feature certificate')
den = math.lcm(*(c.denominator for c in coeff))
weights = [int(c * den) for c in coeff]
base.require([str(w) for w in weights] == cert['integer_coefficients'], 'exact integer clearing')

def value(n, nm):
    if nm[0] == 'F1':
        return base.scalar(n, nm[1])
    base.require(nm[0] == 'L', 'original and LSB coefficient-two columns only')
    j = nm[1]
    base.require(0 <= j < 4 * 729 * 729, 'index range')
    ch, rest = divmod(j, 2 * 729 * 729)
    out, pair = divmod(rest, 729 * 729)
    m0, m1 = divmod(pair, 729)
    if ch != int(n % 128 == 127):
        return 0
    maps = [[code // 3 ** h % 3 for h in range(6)] for code in (m0, m1)]
    x, y = (1, 0)
    u = n // 128
    while u:
        u, b = divmod(u, 2)
        a, bb, c, d, e, f = maps[b]
        x, y = (a * x + bb * y + e, c * x + d * y + f)
    return (x, y)[out]

def pay(n):
    return sum((w * value(n, nm) for w, nm in zip(weights, features)))

def clock(n):
    s = 1 if n % 128 == 1 else -1
    m = (n - s) // 128
    return (m & -m).bit_length() - 1
vals = {i: pay(src[i]) - pay(tgt[i]) for i in live}
flips = [i for i in live if src[i] % 128 != tgt[i] % 128]
base.require(flips == cert['flip_rows'] and len(flips) == 168, 'same original flip rows')
base.require(min((vals[i] for i in flips)) >= 1, 'natural unit drop on every flip row')
base.require(sum((v > 0 for v in vals.values())) == cert['all_core_positive'] == 228, 'full-core scope')
for kind, index, cmp in [('clock_lower', 88, 1), ('clock_upper', 57, -1)]:
    w = cert[kind]
    base.require(w['row'] == index and w['source'] == src[index] and (w['target'] == tgt[index]), 'counterexample row')
    raw = Q(vals[index], den)
    dc = clock(src[index]) - clock(tgt[index])
    bound = -raw / dc
    base.require(raw == Q(w['feature_drop']) and dc == w['clock_drop'] and (bound == Q(w['bound'])), 'exact counterexample bound')
base.require(Q(cert['clock_lower']['bound']) > Q(cert['clock_upper']['bound']) >= 0, 'strict incompatible clock interval')
return_data = json.loads((BANK / 'return_data.json').read_text())
for p in return_data['paths']:
    n = p['source']
    for _ in range(p['return_length']):
        n = base.literal(n)
    base.require(n == p['target'], 'whole ordinary return path')
ret = {'core_returns': return_data['paths'][:99], 'literal_two_flip_families': return_data['paths'][99:]}
summary = {}
for key in ['core_returns', 'literal_two_flip_families']:
    ds = [pay(r['source']) - pay(r['target']) for r in ret[key]]
    bad = [i for i, d in enumerate(ds) if d <= 0]
    summary[key] = {'positive': sum((d > 0 for d in ds)), 'total': len(ds), 'first_failure': None if not bad else {**ret[key][bad[0]], 'drop': str(Q(ds[bad[0]], den))}}
json.dump(summary, open(O / 'return_payer_test.json', 'w'), indent=2)
print('PASS: exact natural payer on all 168 retained flips, 228/331 full-core positive, and exact incompatible clock bounds')
for k, v in summary.items():
    print(k, v['positive'], '/', v['total'])
