"""Solver-free replay of exact degree-two first-test certificates."""
import json, sys
from pathlib import Path
from collections import Counter
from functools import lru_cache
from itertools import product
D = Path(__file__).resolve().parents[1] / 'assets'
OUT = D.parent / 'output'
OUT.mkdir(exist_ok=True)
ROOT = Path(__file__).resolve().parents[6]
rows = json.loads((ROOT / 'wiki/theory/models_computation/L10953_correlated_joint_bank_certificates/evidence/assets/joint_rows.json').read_text())

def S(n):
    x = 3 * n + 1
    return x // (x & -x)
sys.path.insert(0, str(ROOT / 'wiki/theory/models_computation/L10953_correlated_joint_bank_certificates/evidence/util'))
from replay import literal_rows
literal_rows(rows)
if len(rows) != 1294:
    raise ValueError('unchanged 1294-row subject')
for r in rows:
    x = r['source']
    if not (x > 1 and x % 2 and x % 3):
        raise ValueError('Exact obligation failed: x > 1 and x % 2 and x % 3')
    for _ in range(r['margin']):
        if not (x > 1 and x % 2 and x % 3):
            raise ValueError('Exact obligation failed: x > 1 and x % 2 and x % 3')
        x = S(x)
    if not x == r['target']:
        raise ValueError("Exact obligation failed: x == r['target']")

@lru_cache(None)
def body(n):
    patterns = [''.join(x) for k in range(1, 4) for x in product('01', repeat=k)]
    if n == 1:
        return (0,) * 211
    w = bin(n)[2:][::-1]
    positions = [[i for i in range(len(w)) if w.startswith(p, i)] for p in patterns]
    return (1,) + tuple(map(len, positions)) + tuple((sum((i < j for i in p for j in q)) for p in positions for q in positions))

def gate(n, mode):
    q = (n % 3, n % 8, n.bit_count() % 2)
    return q if mode == 'local' else q + (n >> max(0, n.bit_length() - 3), n.bit_length() % 2)
summary = []
patterns = [''.join(x) for k in range(1, 4) for x in product('01', repeat=k)]
base_features = [['constant']] + [['count', p] for p in patterns] + [['ordered', p, q] for p in patterns for q in patterns]
for file in ['marked_pairs.json', 'marked_products.json', 'guarded_local.json', 'guarded_ends.json']:
    data = json.loads((D / file).read_text())
    expected_features = base_features
    if file == 'marked_products.json':
        expected_features = base_features + [['image_product', p, q] for p in base_features[:15] for q in base_features[:15]]
    if data.get('features', data.get('base_features')) != expected_features:
        raise ValueError('complete ordered feature definitions')
    cert = data.get('result', data)['dual']
    ids = cert['support']
    wt = list(map(int, cert['weights']))
    if len(ids) != len(wt) or len(set(ids)) != len(ids) or any(i < 0 or i >= len(rows) for i in ids):
        raise ValueError('dual index coverage')
    if not all((w >= 0 for w in wt)):
        raise ValueError('Exact obligation failed: all((w >= 0 for w in wt))')
    ep = Counter()
    mass = 0
    for i, w in zip(ids, wt):
        r = rows[i]
        ep[r['source']] += w
        ep[r['target']] -= w
        mass += w * r['margin']
    if not mass > 0:
        raise ValueError('Exact obligation failed: mass > 0')
    if file.startswith('guarded'):
        gates = [tuple(g) for g in data['gates']]
        gi = {g: i for i, g in enumerate(gates)}
        expected = {gate(n, data['mode']) for r in rows for n in (r['source'], r['target'])}
        if len(gi) != len(gates) or set(gates) != expected:
            raise ValueError('gate coverage')
        prices = [0] * (211 * len(gates))
        for n, w in ep.items():
            j = gi[gate(n, data['mode'])] * 211
            for k, v in enumerate(body(n)):
                prices[j + k] += w * v
    else:
        prices = [0] * len(data['features'])
        for n, w in ep.items():
            vals = body(n)
            if file == 'marked_products.json':
                vals += tuple((a * b for a in body(n)[:15] for b in body(S(n))[:15]))
            for j, v in enumerate(vals):
                prices[j] += w * v
    if not (str(max(prices)) == cert['maximum_price'] and max(prices) <= 0):
        raise ValueError("Exact obligation failed: str(max(prices)) == cert['maximum_price'] and max(prices) <= 0")
    if not sum((p == 0 for p in prices)) == cert['zero_prices']:
        raise ValueError("Exact obligation failed: sum((p == 0 for p in prices)) == cert['zero_prices']")
    recorded = cert.get('margin_mass', cert.get('mass'))
    if not str(mass) == recorded:
        raise ValueError('Exact obligation failed: str(mass) == recorded')
    summary.append({'file': file, 'support': len(ids), 'columns': len(prices), 'max_price': max(prices), 'zero_prices': sum((p == 0 for p in prices)), 'margin_mass': str(mass)})
print(json.dumps(summary, indent=2))
(OUT / 'replay_result.json').write_text(json.dumps(summary, indent=2) + '\n')
