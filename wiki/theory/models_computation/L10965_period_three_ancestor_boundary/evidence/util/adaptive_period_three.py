"""Small exact optimization for the period-three growing-boundary family."""
import json
from pathlib import Path
from fractions import Fraction

def require(condition, detail):
    if not condition:
        raise RuntimeError(detail)
OUTDIR = Path(__file__).resolve().parents[1] / 'output'
OUTDIR.mkdir(exist_ok=True)
ASSETS = Path(__file__).resolve().parents[1] / 'assets'

def least_path(n, depth):
    best = 4 * depth + 1
    witness = None
    seen = {}
    visited = 0
    powers = [3 ** j for j in range(depth + 2)]

    def visit(x, used, cost, path):
        nonlocal best, witness, visited
        left = depth - used
        if cost + left >= best:
            return
        if left == 0:
            best, witness = (cost, path)
            return
        key = (used, x % powers[left + 1])
        if seen.get(key, best) <= cost:
            return
        seen[key] = cost
        visited += 1
        a = 1 if x % 3 == 2 else 2
        while cost + a + left - 1 < best:
            y = ((1 << a) * x - 1) // 3
            if y % 3:
                require(y > 1 and 3 * y + 1 == (1 << a) * x, 'y > 1 and 3 * y + 1 == (1 << a) * x')
                visit(y, used + 1, cost + a, path + (a,))
            a += 2
    visit(n, 0, 0, ())
    require(witness is not None, 'witness is not None')
    x = n
    for a in witness:
        x = ((1 << a) * x - 1) // 3
        require(x % 3 and x > 1, 'x % 3 and x > 1')
    require(sum(witness) == best, 'sum(witness) == best')
    return {'depth': depth, 'total_valuation': best, 'path': witness, 'ancestor': x, 'length_overhead': x.bit_length() - n.bit_length(), 'visited': visited}
rows = []
boundary = json.loads((OUTDIR / 'period_three_boundary.json').read_text())
rigid = set(boundary['rigid_words'])
b = boundary['block_width']
for R in range(2, 17, 2):
    m = 120 + -(120 + R // 2) % 3
    n = (3 ** R * (1 << m) - 1) // 7
    require(7 * n == 3 ** R * (1 << m) - 1 and n % 3 and n % 2, '7 * n == 3 ** R * (1 << m) - 1 and n % 3 and n % 2')
    row = {'R': R, 'm': m, 'source': n, **least_path(n, R + 4)}
    x = row['ancestor']
    blocks = (x.bit_length() - 2) // b
    editable = sum((x >> 1 + b * i & (1 << b) - 1 not in rigid for i in range(blocks)))
    row['editable_density'] = str(Fraction(editable, blocks))
    require(editable > 0, 'editable > 0')
    rows.append(row)
    print(json.dumps({k: v for k, v in row.items() if k not in ('source', 'ancestor')}), flush=True)
(OUTDIR / 'adaptive_period_three.json').write_text(json.dumps({'scope': 'Eight exact finite source optimizations; no uniform overhead theorem', 'rows': rows}, indent=2) + '\n')


expected = json.loads((ASSETS / 'adaptive_witnesses.json').read_text())
observed = [{k: v for k, v in row.items() if k != 'visited'} for row in rows]
# Normalize tuple paths to the JSON list representation.
require(json.loads(json.dumps(observed)) == expected, 'eight exact minima and ordinary witnesses')
require([r['total_valuation'] for r in rows] == [12, 18, 20, 25, 30, 30, 34, 39], 'minimum total valuations')
