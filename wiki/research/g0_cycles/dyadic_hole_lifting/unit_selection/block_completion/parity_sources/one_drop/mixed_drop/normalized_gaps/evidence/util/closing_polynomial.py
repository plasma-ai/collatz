"""First test of full closing-polynomial reduction for actual norm gaps."""
from support import require, OUTPUT
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from functools import reduce
from collections import Counter, defaultdict
from pathlib import Path
import random
import json
from literal_sources import states, word
from block_response import lg
from local_aliases import basis, normalized, canonical

def trim(p):
    p = list(p)
    while p and (not p[-1]):
        p.pop()
    return p

def add(p, q):
    return trim([(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(max(len(p), len(q)))])

def mul(p, q):
    if not p or not q:
        return []
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return trim(out)

def ev(p, Q):
    out = F(0)
    for c in reversed(p):
        out = out * Q + c
    return out

def run(data, radius=12):
    w = word(data['types'], data['permutations'], 2, data['closing'])
    xs, K, E, D = states(w)
    k = w[-1]
    Q = 2 ** k
    mu, off = basis(w)
    labels = list(range(radius)) + list(range(K - radius, K))
    H = max((lg(xs[i]) for i in labels))
    maps = {i: ([mu[i]], [off[i]]) for i in range(radius)}
    vv, aa = (F(1, 3), F(-1, 3))
    maps[K - 1] = ([0, vv], [aa])
    for i in range(K - 2, K - radius - 1, -1):
        vv = 2 ** w[i] * vv / 3
        aa = (2 ** w[i] * aa - 1) / 3
        maps[i] = ([0, vv], [aa])
    forms = []
    bits = []
    for inds in combinations(labels, 3):
        ws = [[0, F(2) ** (H - lg(xs[i]) - k)] if i < radius else [F(2) ** (H - lg(xs[i]))] for i in inds]
        cs = [add(ws[1], [-c for c in ws[2]]), add(ws[2], [-c for c in ws[0]]), add(ws[0], [-c for c in ws[1]])]
        actual = [ev(c, Q) for c in cs]
        if sum((c != 0 for c in actual)) < 3:
            cc = canonical(xs, inds)
            cs = [[F(cc.get(i, 0))] for i in inds]
        else:
            while all((not c or c[0] == 0 for c in cs)):
                cs = [trim(c[1:]) for c in cs]
            actual = [ev(c, Q) for c in cs]
            den = 1
            for c in actual:
                den = den * c.denominator // gcd(den, c.denominator)
            gg = reduce(gcd, [int(c * den) for c in actual])
            cs = [[F(a) * den / gg for a in c] for c in cs]
        coeff = {i: int(ev(c, Q)) for i, c in zip(inds, cs) if ev(c, Q)}
        require(all((ev(c, Q).denominator == 1 for c in cs)), 'closing_polynomial: all((ev(c, Q).denominator == 1 for c in cs))')
        norm = normalized(xs, coeff, D)
        if norm is None:
            continue
        value, unit, s, t = norm
        P = []
        C = []
        for i, c in zip(inds, cs):
            P = add(P, mul([unit * a for a in c], maps[i][0]))
            C = add(C, mul([unit * a for a in c], maps[i][1]))
        require(ev(P, Q) * xs[0] + ev(C, Q) == value, 'closing_polynomial: ev(P, Q) * xs[0] + ev(C, Q) == value')
        require(len(P) <= 3 and len(C) <= 2, 'closing_polynomial: len(P) <= 3 and len(C) <= 2')
        forms.append((P, C, value, tuple(sorted(((i, unit * c) for i, c in coeff.items())))))
        for c in P + C:
            bits.append(max(abs(c.numerator).bit_length(), c.denominator.bit_length()))
    rng = random.Random(2476)
    counts = Counter()
    checked = 0
    nonzero_constants = 0
    for _ in range(2000):
        (p1, c1, v1, _), (p2, c2, v2, _) = rng.sample(forms, 2)
        p = add(p1, [-x for x in p2])
        c = add(c1, [-x for x in c2])
        z = v1 - v2
        require(ev(p, Q) * xs[0] + ev(c, Q) == z, 'closing_polynomial: ev(p, Q) * xs[0] + ev(c, Q) == z')
        require(len(p) <= 3 and len(c) <= 2, 'closing_polynomial: len(p) <= 3 and len(c) <= 2')
        counts[f'P_degree_{len(p) - 1}_C_degree_{len(c) - 1}'] += 1
        if not p:
            require(z.denominator == 1 and z.numerator % 2 == 0, 'closing_polynomial: z.denominator == 1 and z.numerator % 2 == 0')
            nonzero_constants += z != 0
        checked += 1
    buckets = defaultdict(dict)
    for P, C, V, G in forms:
        key = (tuple(P[1:]), tuple(C[1:]))
        buckets[key][G] = (P, C, V, G)
    local_nonzero = high_nonzero = equal = 0
    examples = []
    all_endpoint_residuals = []
    for group in buckets.values():
        for a, b in combinations(group.values(), 2):
            if a[2] == b[2]:
                equal += 1
                continue
            gamma = dict(a[3])
            for i, c in b[3]:
                gamma[i] = gamma.get(i, F(0)) - c
            high = [i for i, c in gamma.items() if c and i >= K - radius]
            if high:
                high_nonzero += 1
                all_endpoint_residuals.append({'forms': [[[i, str(c)] for i, c in a[3]], [[i, str(c)] for i, c in b[3]]], 'P0': str((a[0][0] if a[0] else 0) - (b[0][0] if b[0] else 0)), 'C0': str((a[1][0] if a[1] else 0) - (b[1][0] if b[1] else 0)), 'gap_log2': lg(a[2] - b[2])})
                if len(examples) < 4:
                    examples.append({'forms': [[[i, str(c)] for i, c in a[3]], [[i, str(c)] for i, c in b[3]]], 'P0': str((a[0][0] if a[0] else 0) - (b[0][0] if b[0] else 0)), 'C0': str((a[1][0] if a[1] else 0) - (b[1][0] if b[1] else 0)), 'gap_log2': lg(a[2] - b[2])})
            else:
                local_nonzero += 1
    return {'K': K, 'k': k, 'endpoint_radius': radius, 'original_forms': len(forms), 'actual_gap_identities': checked, 'degree_counts': dict(counts), 'max_coefficient_height_bits': max(bits), 'nonzero_constant_gaps': nonzero_constants, 'degree_zero_exhaustion': {'equal': equal, 'nonzero_low_only': local_nonzero, 'nonzero_high_survives': high_nonzero, 'examples': examples}, 'all_endpoint_residuals': all_endpoint_residuals, 'standing': 'Exact polynomial identities; no asymptotic gap bound inferred.'}
if __name__ == '__main__':
    p = OUTPUT
    data = json.loads((p / 'block_response.json').read_text())['planar_cylinder']
    result = run(data)
    (p / 'closing_polynomial.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
