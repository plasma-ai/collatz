"""Exact alias, exterior-type and primitive-coefficient interface tests."""
from support import require, OUTPUT
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, comb
from functools import reduce
from pathlib import Path
import json
from literal_sources import states, word
from block_response import lg

def canonical(xs, inds):
    hs = {i: lg(xs[i]) for i in inds}
    H = max(hs.values())
    ws = {i: 2 ** (H - hs[i]) for i in inds}
    ii = sorted(inds, key=lambda i: ws[i] * xs[i])
    a, b, c = (ws[i] for i in ii)
    cs = [b - c, c - a, a - b]
    if not any(cs):
        cs = [1, -2, 1]
    div = reduce(gcd, cs)
    return {i: c // div for i, c in zip(ii, cs) if c}

def normalized(xs, coeff, D):
    T = sum((c * xs[i] for i, c in coeff.items()))
    if not T:
        return None
    n = T * D
    require(n.denominator == 1, 'local_aliases: n.denominator == 1')
    n = abs(n.numerator)
    s = t = 0
    while n % 2 == 0:
        n //= 2
        s += 1
    while n % 3 == 0:
        n //= 3
        t += 1
    unit = F(1 if T > 0 else -1, 2 ** s * 3 ** t)
    require(unit * T == F(n, D), 'local_aliases: unit * T == F(n, D)')
    return (unit * T, unit, s, t)

def basis(w):
    mu = [F(1)]
    off = [F(0)]
    for e in w[:-1]:
        mu.append(3 * mu[-1] / 2 ** e)
        off.append((3 * off[-1] + 1) / 2 ** e)
    return (mu, off)

def alias_check(data):
    w = word(data['types'], data['permutations'], 2, data['closing'])
    xs, _, _, D = states(w)
    mu, off = basis(w)
    groups = defaultdict(list)
    total = 0
    forms = [{a: 1, b: -1} for a, b in combinations(range(28), 2)]
    forms += [canonical(xs, inds) for inds in combinations(range(28), 3)]
    for coeff in forms:
        val = normalized(xs, coeff, D)
        if val is None:
            continue
        norm, unit, s, t = val
        slope = sum((unit * c * mu[i] for i, c in coeff.items()))
        const = sum((unit * c * off[i] for i, c in coeff.items()))
        require(norm == slope * xs[0] + const, 'local_aliases: norm == slope * xs[0] + const')
        groups[slope].append((norm, const))
        total += 1
    pairs = nonzero = zeros = 0
    for items in groups.values():
        for (n1, c1), (n2, c2) in zip(items, items[1:]):
            pairs += 1
            gap = n1 - n2
            require(gap == c1 - c2, 'local_aliases: gap == c1 - c2')
            require(gap.denominator == 1 and gap.numerator % 2 == 0, 'local_aliases: gap.denominator == 1 and gap.numerator % 2 == 0')
            zeros += gap == 0
            nonzero += gap != 0
    return dict(forms=total, equal_slope_checks=pairs, zero_gaps=zeros, nonzero_even_gaps=nonzero)

def type_test(data):
    types = data['types'].copy()
    perms = data['permutations'].copy()
    ext = [12, 19, 25, 31, 42, 49, 57, 65]
    labels1 = (4, 16, 304)
    labels2 = (4, 16, 305)
    counts = Counter()
    rows = []
    averages = F(0)
    for bits in product((0, 1), repeat=len(ext)):
        tt = types.copy()
        for p, b in zip(ext, bits):
            tt[p] = b
        k = 28 + 2 * sum(tt)
        counts[k] += 1
        averages += F(1, 4 ** sum((b == 0 for b in bits))) / 2 ** len(ext)
        w = word(tt, perms, 2, k)
        xs, _, _, D = states(w)
        mu, _ = basis(w)
        c1 = canonical(xs, labels1)
        c2 = canonical(xs, labels2)
        v1 = normalized(xs, c1, D)
        v2 = normalized(xs, c2, D)
        if v1 is None or v2 is None:
            continue
        coeff = {}
        for cc, unit, sign in ((c1, v1[1], 1), (c2, v2[1], -1)):
            for i, c in cc.items():
                coeff[i] = coeff.get(i, F(0)) + sign * unit * c
        sL = sum((c * mu[i] / mu[4] for i, c in coeff.items() if i < 100))
        sU = sum((c * mu[i] / mu[304] for i, c in coeff.items() if i > 100))
        if sL and sU:
            ratio = sU / sL
            ht = max(abs(ratio.numerator).bit_length(), ratio.denominator.bit_length())
            rows.append(dict(k=k, coeff_bits=max((abs(c).bit_length() for c in c1.values())), contents=[v1[2:], v2[2:]], ratio_height_bits=ht, heights=[lg(xs[i]) for i in sorted(set(labels1 + labels2))]))
    require(averages == F(5, 8) ** len(ext), 'local_aliases: averages == F(5, 8) ** len(ext)')
    kk = min(counts)
    require(counts == Counter({kk + 2 * j: comb(8, j) for j in range(9)}), 'local_aliases: counts == Counter({kk + 2 * j: comb(8, j) for j in range(9)})')
    return {'free_type_bits': ext, 'closing_counts': sorted(counts.items()), 'mean_decoder_mass': str(averages), 'representatives': [min(rows, key=lambda r: r['k']), max(rows, key=lambda r: r['k'])], 'ratio_height_range': [min((r['ratio_height_bits'] for r in rows)), max((r['ratio_height_bits'] for r in rows))], 'interpretation': 'Type entropy survives local conditioning; actual canonical coefficients vary with k.'}
if __name__ == '__main__':
    parent = OUTPUT
    data = json.loads((parent / 'block_response.json').read_text())['planar_cylinder']
    result = {'aliases': alias_check(data), 'exterior_types': type_test(data)}
    (parent / 'local_aliases.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
