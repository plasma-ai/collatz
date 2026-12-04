"""First test of finite periodic-center inverse contraction; exact and bounded."""
from fractions import Fraction
from pathlib import Path
import json

def require(condition, detail):
    if not condition:
        raise RuntimeError(detail)
OUTDIR = Path(__file__).resolve().parents[1] / 'output'
OUTDIR.mkdir(exist_ok=True)
ASSETS = Path(__file__).resolve().parents[1] / 'assets'

def search(r, depth_cap=16):
    q = r.denominator
    layer = {(r.numerator, 0): ()}
    sizes = []
    for depth in range(1, depth_cap + 1):
        nxt = {}
        for (x, total), path in layer.items():
            max_a = (3 ** depth_cap - 1).bit_length() - 1 - total - (depth_cap - depth)
            for a in range(1, max_a + 1):
                b = (1 << a) * x - q
                if b % 3:
                    continue
                z = b // 3
                if z % 3 == 0:
                    continue
                word = path + (a,)
                if 1 << total + a < 3 ** depth:
                    require(total + a == sum(word), 'total + a == sum(word)')
                    return {'depth': depth, 'valuations': word, 'multiplier': str(Fraction(1 << sum(word), 3 ** depth)), 'end': str(Fraction(z, q)), 'layer_sizes': sizes}
                if 1 << total + a + depth_cap - depth >= 3 ** depth_cap:
                    continue
                key = (z, total + a)
                if key not in nxt:
                    nxt[key] = word
        layer = nxt
        sizes.append(len(layer))
    return {'unresolved_depth': depth_cap, 'layer_sizes': sizes}
centers = sorted({Fraction(-a, (1 << p) - 1) for p in range(1, 7) for a in range(1, 1 << p) if Fraction(-a, (1 << p) - 1).denominator % 3 and Fraction(-a, (1 << p) - 1).numerator % 3})
results = [{'center': str(r), **search(r)} for r in centers]
out = {'scope': 'Centers of binary periods at most six in [-1,0), 3-adic units; all positive valuations and depth at most sixteen. No all-period theorem.', 'results': results}
(OUTDIR / 'rational_centers.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps({'count': len(results), 'resolved': sum(('depth' in r for r in results)), 'unresolved': [r['center'] for r in results if 'depth' not in r], 'max_depth': max((r.get('depth', 0) for r in results), default=0)}, indent=2))


expected = json.loads((ASSETS / 'center_results.json').read_text())
observed = [{k: v for k, v in row.items() if k != 'layer_sizes'} for row in results]
require(json.loads(json.dumps(observed)) == expected, 'exact 28-center bounded census')
require(len(results) == 28 and sum('depth' in r for r in results) == 12, 'census scope')
for row in results:
    if 'depth' not in row:
        continue
    x = Fraction(row['center'])
    for a in row['valuations']:
        x = (2 ** a * x - 1) / 3
        require(x.denominator % 3 and x.numerator % 3, 'all center unit guards')
    require(str(x) == row['end'], 'replayed center endpoint')
    require(2 ** sum(row['valuations']) < 3 ** row['depth'], 'replayed strict contraction')
