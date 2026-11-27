"""Complete fixed-endpoint four-index covers; original source retained.

For each J, examine every I={0,a,b,J}, 0<a<b<J. Select by the exact
primitive divisor/height ratio, with nonvanishing certified on the entire
positive source congruence class. No cut restarts the source.
"""
from checks import OUT, ROOT, require
from pathlib import Path
from itertools import combinations
from fractions import Fraction as F
import json, math
from normalized_hankel import det, interpolate, value, uniform_valuation, shifted, schedules, v2int
from sparse_positive import arrays, matrix

def candidate(data, idx):
    A, B, ss, V = data
    n = len(idx)
    aa = matrix(A, ss, idx)
    bb = matrix(B, ss, idx)
    vals = [det([[aa[i][j] * x + bb[i][j] for j in range(n)] for i in range(n)]) for x in range(n + 1)]
    raw = interpolate(vals)
    g = math.gcd(*raw)
    if not g:
        return (None, 'identically zero')
    P = [p // g for p in raw]
    while len(P) > 1 and P[-1] == 0:
        P.pop()
    e = len(P) - 1
    if not e:
        return (None, 'constant')
    end = 2 * idx[-1]
    K = V[end] + 1
    mod = 1 << K
    r = ((1 << V[end]) - B[end]) * pow(A[end], -1, mod) % mod
    pp = shifted(P, r)
    signs = {1 if p > 0 else -1 for p in pp if p}
    if pp[0] == 0 or len(signs) != 1:
        return (None, 'nonvanishing not certified')
    nu, _ = uniform_valuation(P, r, K)
    H = sum(map(abs, P))
    require(1 << nu <= H * r ** e, 'adaptive_indices: 1 << nu <= H * r ** e')
    ratio = F(1 << nu, H)
    return ({'indices': idx[:], 'degree': e, 'v2_fixed_divisor': nu, 'height': str(H), 'margin_per_degree': round((nu - math.log2(H)) / e, 6), 'least_source': str(r), 'source_modulus_bits': K, 'coefficients': [str(p) for p in P], 'ratio': ratio}, 'ok')

def cover(runs, J):
    data = arrays(runs[:2 * J + 2])
    best = None
    counts = {}
    for a, b in combinations(range(1, J), 2):
        row, status = candidate(data, [0, a, b, J])
        counts[status] = counts.get(status, 0) + 1
        if row is None:
            continue
        if best is None or row['ratio'] ** best['degree'] > best['ratio'] ** row['degree']:
            best = row
    if best:
        best.pop('ratio')
    return {'J': J, 'examined': math.comb(J - 1, 2), 'status_counts': counts, 'best': best}

def main():
    out = {}
    sch = schedules(T=600)
    for name in ('AP slope 1', 'random incr {0,1,2}', 'random incr {0,2}', 'slow sqrt'):
        out[name] = []
        for J in (8, 12, 16, 24, 32):
            row = cover(sch[name], J)
            out[name].append(row)
            print(name, J, row['examined'], row['best']['indices'], row['best']['margin_per_degree'], flush=True)
            (OUT / 'adaptive_indices.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
