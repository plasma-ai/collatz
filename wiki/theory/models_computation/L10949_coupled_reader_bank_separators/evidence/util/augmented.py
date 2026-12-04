"""Exact author evidence; failures raise under optimized Python too."""

from pathlib import Path
import sys
REPO = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
BANK = REPO / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence' / 'assets'
sys.path.insert(0, str(REPO / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence' / 'util'))
D = Path(__file__).resolve().parents[1] / 'assets'
O = Path(__file__).resolve().parents[1] / 'output'
O.mkdir(exist_ok=True)

import json, math, sys
from pathlib import Path
import guarded as base
product = base.product_check()
record = json.loads(base.INPUT.read_text())[0]
sources, targets, live, counts, pruning = base.input_check(record)
cert = json.loads((D / 'augmented_dual.json').read_text())
weights = {}
for r, w in zip(cert['rows'], cert['weights']):
    w = int(w)
    base.require(r in live and r not in weights and (w > 0), 'positive unique retained weight')
    weights[r] = w
base.require(math.gcd(*weights.values()) == 1, 'primitive integer weights')
ew = {}
for i, w in weights.items():
    ew[sources[i]] = ew.get(sources[i], 0) + w
    ew[targets[i]] = ew.get(targets[i], 0) - w
ends = [(n, w) for n, w in ew.items() if w]
residual = [0] * 16392
for n, w in ends:
    off = 8196 * int(n % 128 == 127)
    for j, f in enumerate(base.local_bank(n)):
        residual[off + j] += w * f
base.require(max(residual) <= 0, 'original bank columns nonpositive')
print('PASS original 16392 columns: max', max(residual), 'negative', sum((x < 0 for x in residual)), 'zero', sum((x == 0 for x in residual)), flush=True)

def readout(n, j):
    ch, rest = divmod(j, 2 * 729 * 729)
    out, pair = divmod(rest, 729 * 729)
    codes = divmod(pair, 729)
    if int(n % 128 == 127) != ch:
        return 0
    maps = [[code // 3 ** h % 3 for h in range(6)] for code in codes]
    x, y = (1, 0)
    tail = n // 128
    while tail > 0:
        tail, bit = divmod(tail, 2)
        a, b, c, d, e, f = maps[bit]
        x, y = (a * x + b * y + e, c * x + d * y + f)
    return x if out == 0 else y
worst = None
zero = 0
for j in cert['added']:
    base.require(0 <= j < 4 * 729 * 729, 'column index range')
    s = sum((w * readout(n, j) for n, w in ends))
    base.require(s <= 0, f'added column {j} nonpositive')
    zero += s == 0
print('PASS', len(cert['added']), 'added coefficient-{0,1,2} columns nonpositive;', zero, 'zero', flush=True)
print(json.dumps({'decision': 'INFEASIBLE', 'core_rows': len(live), 'support': len(weights), 'endpoints': len(ends), 'weight_digits': max((len(str(w)) for w in weights.values())), 'support_by_prefix': {B: sum((sources[i] % 16384 == B for i in weights)) for B, R, C, t in base.PREFIXES}, 'product': product}))

base.require(len(cert['added'])==len(set(cert['added']))==5524,'exact augmented feature list')
base.require(len(weights)==294 and sum(x<0 for x in residual)==10509,'exact augmented scope')
