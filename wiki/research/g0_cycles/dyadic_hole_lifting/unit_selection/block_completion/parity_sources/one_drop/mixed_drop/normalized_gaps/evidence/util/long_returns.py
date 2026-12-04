"""First test of the shared virtual root / long-return classification.

The suffix consists of ones, making every virtual upper return have the same
fixed point. Collision keys are the two ratios of higher Q coefficients,
before asking whether actual units also match.
"""
from support import require, OUTPUT
from collections import defaultdict, Counter
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
from literal_sources import word, states
from block_response import lg
from synchronization import make_data, check_one
from local_aliases import canonical, normalized

def run():
    data = make_data(116)
    data['types'][34:] = [1] * 42
    data['closing'] = 28 + 2 * sum(data['types'])
    w = word(data['types'], data['permutations'], 2, data['closing'])
    xs, K, E, D = states(w)
    k = w[-1]
    v = {K - 1: F(1, 3)}
    a = {K - 1: F(-1, 3)}
    for i in range(K - 2, 135, -1):
        v[i] = 2 ** w[i] * v[i + 1] / 3
        a[i] = (2 ** w[i] * a[i + 1] - 1) / 3
    lows = defaultdict(list)
    for i in range(24):
        lows[lg(xs[i])].append(i)
    groups = defaultdict(list)
    tested = 0
    for b, c in combinations(range(136, K), 2):
        hb, hc = (lg(xs[b]), lg(xs[c]))
        if hb == hc:
            continue
        dv = v[c] - v[b]
        root = (a[c] - a[b]) / dv
        require(root == 2, 'long_returns: root == 2')
        for h in lows:
            key = (root, F(2) ** h * (F(2) ** (-hc) * v[b] - F(2) ** (-hb) * v[c]) / dv)
            groups[key].append((h, b, c))
            tested += 1
    collisions = 0
    matched_lengths = 0
    mixed = []
    long_groups = []
    for gg in groups.values():
        if len(gg) > 1:
            collisions += len(gg) * (len(gg) - 1) // 2
        lengths = {c - b for _, b, c in gg}
        if max(lengths) >= 128:
            require(len(lengths) == 1, 'long_returns: len(lengths) == 1')
            if len(gg) > 1:
                long_groups.append(gg)
                matched_lengths += len(gg) * (len(gg) - 1) // 2
        elif len(lengths) > 1:
            mixed.append(sorted(lengths))
    examples = []
    for gg in long_groups:
        for (h, b, c), (hh, bb, cc) in combinations(gg, 2):
            for low in lows[h]:
                for low2 in lows[hh]:
                    cc1 = canonical(xs, (low, b, c))
                    cc2 = canonical(xs, (low2, bb, cc))
                    n1 = normalized(xs, cc1, D)
                    n2 = normalized(xs, cc2, D)
                    if n1 is None or n2 is None or n1[0] == n2[0]:
                        continue
                    forms = [[[i, str(u * cf)] for i, cf in sorted(cs.items())] for cs, u in ((cc1, n1[1]), (cc2, n2[1]))]
                    check = check_one({'forms': forms}, w, xs)
                    if check['status'] == 'synchronized':
                        examples.append(check)
                        break
                if examples:
                    break
            if examples:
                break
        if examples:
            break
    result = {'data': data, 'upper_coeff_ratio_recipes': tested, 'ratio_collisions': collisions, 'long_ratio_collisions': matched_lengths, 'long_length_mismatches': 0, 'short_mixed_length_groups': len(mixed), 'short_examples': mixed[:8], 'synchronized_long_example': examples}
    p = OUTPUT / 'long_returns.json'
    p.write_text(json.dumps(result, indent=2) + '\n')
    print({k: v for k, v in result.items() if k != 'data'})
if __name__ == '__main__':
    run()
