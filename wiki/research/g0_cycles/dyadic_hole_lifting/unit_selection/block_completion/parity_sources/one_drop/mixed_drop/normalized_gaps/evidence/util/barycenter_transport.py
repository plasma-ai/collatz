"""First test of the remaining two-lower / two-lower cancellation class.

Group by complete higher-coefficient ratios, then by actual normalized
leading coefficient. No substitute normalizers and no dropped constants.
"""
from support import require, OUTPUT
from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict, Counter
from pathlib import Path
import json
from literal_sources import word, states
from block_response import lg
from local_aliases import basis, canonical, normalized
from synchronization import make_data

def one(data, radius=32):
    w = word(data['types'], data['permutations'], 2, data['closing'])
    xs, K, E, D = states(w)
    Q = 2 ** w[-1]
    mu, off = basis(w)
    H = max(map(lg, xs))
    v, a = (F(1, 3), F(-1, 3))
    upper = {K - 1: (v, a)}
    for c in range(K - 2, K - radius - 1, -1):
        v, a = (2 ** w[c] * v / 3, (2 ** w[c] * a - 1) / 3)
        upper[c] = (v, a)
    groups = defaultdict(list)
    odd_intercepts = []
    for aa, bb in combinations(range(radius), 2):
        h0, h1 = (lg(xs[aa]), lg(xs[bb]))
        if h0 == h1:
            continue
        la, lb = (F(2) ** (H - h0 - w[-1]), F(2) ** (H - h1 - w[-1]))
        M = (la * mu[bb] - lb * mu[aa]) / (la - lb)
        B = (la * off[bb] - lb * off[aa]) / (la - lb)
        if B.numerator % 2 and B.denominator % 2:
            odd_intercepts.append([aa, bb, str(B)])
        for c, (vc, ac) in upper.items():
            key = (M / vc, (ac - B) / vc)
            groups[key].append((aa, bb, c))
    stats = Counter()
    examples = []
    diff_lengths = []
    for gg in groups.values():
        if len(gg) < 2:
            continue
        stats['ratio_groups'] += 1
        stats['ratio_comparisons'] += len(gg) * (len(gg) - 1) // 2
        lengths = {bb - aa for aa, bb, c in gg}
        if len(lengths) > 1:
            diff_lengths.append(gg)
        amps = defaultdict(list)
        for aa, bb, c in gg:
            cf = canonical(xs, (aa, bb, c))
            nn = normalized(xs, cf, D)
            if nn is None:
                continue
            val, u, s, t = nn
            leading = u * cf[c] * upper[c][0] / Q
            amps[leading].append((aa, bb, c, val, u))
        for cc in amps.values():
            for z1, z2 in combinations(cc, 2):
                if z1[3] == z2[3]:
                    stats['equal_actual_norm'] += 1
                else:
                    stats['nonzero_actual_EA'] += 1
                    examples.append([list(map(str, z1)), list(map(str, z2))])
    return {'data': data, 'radius': radius, 'ratio_recipes': sum(map(len, groups.values())), 'stats': dict(stats), 'different_lower_lengths': diff_lengths[:10], 'different_lower_length_groups': len(diff_lengths), 'odd_barycenter_intercepts': odd_intercepts, 'nonzero_examples': examples[:20]}

def run():
    out = []
    for case in range(4):
        data = make_data(400 + case)
        if case < 3:
            for start in (0, 68):
                data['types'][start:start + 8] = [int(case == 0)] * 8
                data['permutations'][start:start + 8] = [0 if case == 1 else 3] * 8
        data['closing'] = 28 + 2 * sum(data['types'])
        rr = one(data)
        out.append(rr)
        print(case, {k: v for k, v in rr.items() if k in ('stats', 'different_lower_length_groups', 'odd_barycenter_intercepts')}, flush=True)
    (OUTPUT / 'barycenter_transport.json').write_text(json.dumps(out, indent=2) + '\n')
if __name__ == '__main__':
    run()
