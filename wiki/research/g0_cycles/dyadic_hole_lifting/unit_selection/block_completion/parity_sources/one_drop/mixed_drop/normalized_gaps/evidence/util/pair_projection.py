"""Test exact original-member projection of the retained endpoint residuals."""
from support import require, OUTPUT
from collections import defaultdict, Counter
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
from literal_sources import states, word
from local_aliases import basis, canonical

def strip(n):
    n = abs(n)
    for p in (2, 3):
        while n and n % p == 0:
            n //= p
    return n

def norm(x):
    return F(strip(x.numerator), strip(x.denominator))

def run():
    root = OUTPUT
    data = json.loads((root / 'block_response.json').read_text())['planar_cylinder']
    ea = json.loads((root / 'closing_polynomial.json').read_text())['all_endpoint_residuals']
    w = word(data['types'], data['permutations'], 2, data['closing'])
    xs, K, E, D = states(w)
    mu, off = basis(w)
    targets = {-F(e['C0']) / F(e['P0']) for e in ea}
    candidates = defaultdict(list)
    counts = Counter()
    for kind, forms in (('pair', ({a: 1, b: -1} for a, b in combinations(range(80), 2))), ('canonical', (canonical(xs, ii) for ii in combinations(range(32), 3)))):
        for cs in forms:
            p = sum((c * mu[i] for i, c in cs.items()))
            c = sum((c * off[i] for i, c in cs.items()))
            counts[kind] += 1
            if p and -c / p in targets:
                candidates[-c / p].append((kind, cs, p, c))
    out = []
    for e in ea:
        p, c = (F(e['P0']), F(e['C0']))
        phi = -c / p
        hits = []
        for kind, cs, a, b in candidates[phi]:
            scalar = p / a
            require(c == scalar * b, 'pair_projection: c == scalar * b')
            if norm(scalar) >= 1:
                actual = sum((cc * xs[i] for i, cc in cs.items()))
                require(p * xs[0] + c == scalar * actual, 'pair_projection: p * xs[0] + c == scalar * actual')
                hits.append({'kind': kind, 'member': cs, 'scalar': str(scalar), 'scalar_norm': str(norm(scalar))})
        hits.sort(key=lambda h: (h['kind'] != 'pair', max(h['member']), len(str(h))))
        out.append({**e, 'shift': str(phi), 'projection': hits[0] if hits else None, 'projection_count': len(hits)})
    result = {'members_tested': dict(counts), 'residuals': len(out), 'paid': sum((e['projection'] is not None for e in out)), 'pair_paid': sum((e['projection'] is not None and e['projection']['kind'] == 'pair' for e in out)), 'records': out}
    (root / 'pair_projection.json').write_text(json.dumps(result, indent=2) + '\n')
    print({k: v for k, v in result.items() if k != 'records'})
    for e in out[:6]:
        print({k: e[k] for k in ('P0', 'C0', 'shift', 'projection')})
if __name__ == '__main__':
    run()
