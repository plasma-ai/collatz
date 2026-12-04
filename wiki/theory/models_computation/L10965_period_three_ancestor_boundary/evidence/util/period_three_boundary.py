"""Complete finite monoids protecting periodic cores; ordinary-source boundary test."""
from collections import Counter
from itertools import product
from pathlib import Path
from fractions import Fraction
import json

def require(condition, detail):
    if not condition:
        raise RuntimeError(detail)
OUTDIR = Path(__file__).resolve().parents[1] / 'output'
OUTDIR.mkdir(exist_ok=True)
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
patterns = [tuple(w) for p in range(1, 4) for w in product((0, 1), repeat=p)]
gens = [[], []]
base = 0
for w in patterns:
    p = len(w)
    for d in (0, 1):
        gens[d].extend((base + ((i + 1) % (2 * p) if d == w[i % p] else 0) for i in range(2 * p)))
    base += 2 * p
require(base == 68, 'base == 68')
b = 12
products = []
for word in range(1 << b):
    t = tuple(range(base))
    for i in range(b):
        g = gens[word >> i & 1]
        t = tuple((g[q] for q in t))
    products.append(t)
counts = Counter(products)
rigid = [counts[t] == 1 for t in products]
for w in patterns:
    word = sum((w[i % len(w)] << i for i in range(b)))
    require(rigid[word], 'rigid[word]')

def ancestors(n, depth):
    layer = {(n, ())}
    for _ in range(depth):
        nxt = set()
        for x, path in layer:
            for a in range(1, 5):
                num = (1 << a) * x - 1
                if num % 3 == 0 and num // 3 % 3:
                    y = num // 3
                    require(y > 1 and y % 2 and (3 * y + 1 == (1 << a) * x), 'y > 1 and y % 2 and (3 * y + 1 == (1 << a) * x)')
                    nxt.add((y, path + (a,)))
        layer = nxt
    return sorted(layer)
data = []
for R in (18, 20, 22):
    for scale in (90, 180, 360, 720):
        m = scale + -(scale + R // 2) % 3
        n = (3 ** R * (1 << m) - 1) // 7
        require(7 * n == 3 ** R * (1 << m) - 1, '7 * n == 3 ** R * (1 << m) - 1')
        require(n % 2 and n % 3 and (n > 2 * 9 ** 16), 'n % 2 and n % 3 and (n > 2 * 9 ** 16)')
        require((7 * n + 1) % 3 ** 17 == 0, '(7 * n + 1) % 3 ** 17 == 0')
        samples = []
        for x, path in ancestors(n, 4):
            N = (x.bit_length() - 2) // b
            editable = sum((not rigid[x >> 1 + b * i & (1 << b) - 1] for i in range(N)))
            samples.append({'path': path, 'ancestor': x, 'editable_blocks': editable, 'blocks': N, 'density': str(Fraction(editable, N))})
        data.append({'R': R, 'm': m, 'source': n, 'samples': samples})
result = {'scope': 'Depth-four paths with valuations at most four for the density experiment; the separate rational_centers.py exhausts all contracting paths through depth sixteen.', 'components': len(patterns), 'states': base, 'block_width': b, 'rigid_blocks': sum(rigid), 'rigid_words': [w for w, yes in enumerate(rigid) if yes], 'ordinary_sources': data}
(OUTDIR / 'period_three_boundary.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'states': base, 'rigid_blocks': sum(rigid), 'samples': [{'R': r['R'], 'm': r['m'], 'paths': len(r['samples']), 'max_editable_blocks': max((s['editable_blocks'] for s in r['samples'])), 'max_density': str(max((Fraction(s['density']) for s in r['samples'])))} for r in data]}, indent=2))


require(sum(rigid) == 148, 'complete width-twelve rigidity enumeration')
require(len(data) == 12 and all(len(r['samples']) == 3 for r in data), 'twelve sources and all bounded-valuation paths')
last = [r for r in data if r['m'] >= 720]
require([str(max(Fraction(s['density']) for s in r['samples'])) for r in last] == ['1/31', '1/21', '1/21'], 'long-sample density values')
