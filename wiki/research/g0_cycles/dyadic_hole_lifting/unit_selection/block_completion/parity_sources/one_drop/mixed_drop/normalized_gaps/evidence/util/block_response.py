"""Exact tests of the response and planar-strip proposal; scratch, not evidence.

The constructed residual is a zero-sum Z[1/6] form, NOT claimed to be an
actual difference of normalized canonical forms. Its purpose is to test the
inference from planar separation to one strip probability.
"""
from support import require, OUTPUT
from fractions import Fraction as F
from itertools import product
from math import prod
import json
import random
from pathlib import Path
from literal_sources import PERMS, cB, states, word

def lg(x):
    x = abs(x)
    if not x:
        return None
    n = x.numerator.bit_length() - x.denominator.bit_length()
    return n if x >= F(2) ** n else n - 1

def unit_den(x):
    d = x.denominator
    for p in (2, 3):
        while d % p == 0:
            d //= p
    return d == 1

def cylinder():
    M, ell, E, K = (76, 2, 485, 306)
    rng = random.Random(2476)
    types = [rng.randrange(2) for _ in range(M)]
    perms = [rng.randrange(4) for _ in range(M)]
    p, u = (4, 160)
    types[p // 4] = types[u // 4] = 0
    perms[p // 4] = next((j for j, w in enumerate(PERMS) if cB(w) == 65))
    perms[u // 4] = next((j for j, w in enumerate(PERMS) if cB(w) == 89))
    k = E - 6 * M - (ell - 1) + 2 * sum(types)
    w = word(types, perms, ell, k)
    xs, _, _, D = states(w)
    rho = F(3 ** K, 2 ** E)
    cum = [0]
    for e in w:
        cum.append(cum[-1] + e)
    mu = lambda i: F(3 ** i, 2 ** cum[i])
    labels = [p, p + 4, u, u + 4]
    mult = F(81, 64)
    wrap_constant = xs[p] - rho * mu(p) / mu(u) * xs[u]
    require(unit_den(wrap_constant), 'block_response: unit_den(wrap_constant)')
    sl, su = (17 * mu(u) / mu(p), -17 * rho)
    const = 1 - sl * wrap_constant
    bd = 64 * (mu(u) / mu(p) - rho)
    b = (64 * const - 89 * bd) / F(65 - 89)
    d = bd - b
    coefficients = [sl - mult * b, b, su - mult * d, d]
    require(all((unit_den(c) for c in coefficients)), 'block_response: all((unit_den(c) for c in coefficients))')
    require(sum(coefficients) == 0, 'block_response: sum(coefficients) == 0')
    lam = sum((c * mu(i) for c, i in zip(coefficients, labels)))
    require(lam == 17 * mu(u) * (1 - rho), 'block_response: lam == 17 * mu(u) * (1 - rho)')
    Z = lambda x: sum((c * x[i] for c, i in zip(coefficients, labels)))
    require(Z(xs) == 1, 'block_response: Z(xs) == 1')
    responses = []
    n_by_gap = [0] * 5
    planar_loud = []
    for j in range(M):
        if types[j] or j in (p // 4, u // 4):
            continue
        q = 4 * j
        nu = F(2 ** cum[q], 3 ** (q + 4))
        lower = sum((c * mu(i) for c, i in zip(coefficients, labels) if i <= q))
        dp = nu * lam * rho / (1 - rho)
        dc = nu * (lam - lower)
        dz = nu * (lam / (1 - rho) - lower)
        require(dp + dc == dz, 'block_response: dp + dc == dz')
        gap = sum((i <= q for i in labels))
        n_by_gap[gap] += abs(dz) >= F(28, 25)
        if p + 4 <= q < u:
            require(dz == 0, 'block_response: dz == 0')
            if abs(dp) >= 2:
                planar_loud.append(j)
        responses.append((j, str(dp), str(dc), str(dz)))
    selected = planar_loud[::4]
    require(len(selected) >= 3, 'block_response: len(selected) >= 3')
    selected = selected[:3]
    Ps, Zs, heights = (set(), set(), set())
    for choices in product(range(4), repeat=len(selected)):
        pp = perms.copy()
        for j, choice in zip(selected, choices):
            pp[j] = choice
        xx, *_ = states(word(types, pp, ell, k))
        zz = Z(xx)
        ppval = lam * xx[0]
        ccval = zz - ppval
        require(zz == 1 and ppval + ccval == 1, 'block_response: zz == 1 and ppval + ccval == 1')
        Ps.add(ppval)
        Zs.add(zz)
        heights.add(tuple((lg(xx[i]) for i in labels)))
    weight_residual = sum((c * F(2) ** (-lg(xs[i])) for c, i in zip(coefficients, labels)))
    ordered_p = sorted(Ps)
    minimum_p_separation = min((b - a for a, b in zip(ordered_p, ordered_p[1:])))
    require(minimum_p_separation > 4, 'block_response: minimum_p_separation > 4')
    return {'K': K, 'E': E, 'types': types, 'permutations': perms, 'closing': k, 'labels': labels, 'coefficients': [str(c) for c in coefficients], 'Z': '1', 'usable_Z_per_gap': n_by_gap, 'loud_planar_middle_blocks': len(planar_loud), 'selected': selected, 'completions': 4 ** len(selected), 'distinct_P': len(Ps), 'distinct_Z': len(Zs), 'minimum_P_separation_log2': lg(minimum_p_separation), 'fixed_label_height_patterns': len(heights), 'canonical_weight_annihilation': weight_residual == 0, 'response_samples': responses[:3], 'standing': 'refutes planar-strip inference; not a canonical-gap counterexample'}

def endpoint_slope_counterexample():
    wtypes = [0] * 10
    vals = []
    for j in range(4):
        pp = [0] * 10
        pp[0] = j
        xx, *_ = states(word(wtypes, pp, 1, 6))
        vals.append((cB(PERMS[j]), xx[1]))
    slopes = [(y - v) / (x - u) for (u, v), (x, y) in zip(vals, vals[1:])]
    require(len(set(slopes)) > 1, 'block_response: len(set(slopes)) > 1')
    return {'block_constants': [v[0] for v in vals], 'values': [str(v[1]) for v in vals], 'successive_slopes': [str(s) for s in slopes]}

def delta_counterexample():
    M = 5
    delta = F(179, 17) * (1 - F(64, 81) ** M)
    require(delta > 6, 'block_response: delta > 6')
    return {'blocks': M, 'permutation': [3, 1, 1, 1], 'normalized_offset': str(delta), 'floor_log2': lg(delta), 'correct_uniform_boundary_bound': '179/17'}

def controls():
    out = []
    for q, c, start in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)]:
        x = start
        seen = []
        while x not in seen:
            seen.append(x)
            y = q * x + c
            require(y > 0, 'block_response: y > 0')
            while y % 2 == 0:
                y //= 2
            x = y
        require(x == start, 'block_response: x == start')
        out.append({'q': q, 'c': c, 'cycle': seen})
    return out
if __name__ == '__main__':
    result = {'planar_cylinder': cylinder(), 'row_affinity_counterexample': endpoint_slope_counterexample(), 'offset_counterexample': delta_counterexample(), 'native_controls': controls()}
    dest = OUTPUT / 'block_response.json'
    dest.write_text(json.dumps(result, indent=2) + '\n')
    c = result['planar_cylinder']
    print({k: c[k] for k in ('K', 'E', 'closing', 'labels', 'usable_Z_per_gap', 'loud_planar_middle_blocks', 'selected', 'completions', 'distinct_P', 'distinct_Z', 'fixed_label_height_patterns', 'canonical_weight_annihilation')})
    print('Endpoint affinity and delta<=6 each refuted exactly.')
    print(result['native_controls'])
    print(dest)
