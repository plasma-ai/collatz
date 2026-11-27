"""Exact author evidence: transport."""
from util.common import require, output_folder

"""Exact checks for the fixed-original minimum and its new branch terms.

Author checks use exact integers and explicit infinity. The written proofs,
rather than this finite grid, supply the universal conclusions.
"""
from fractions import Fraction
from pathlib import Path
import json
from util.minima import F, G, INF, chain, replay, v3, rank
OUT = output_folder('transport')
CHECKS = 0

def check(condition, message):
    global CHECKS
    CHECKS += 1
    require(condition, message)

def T(x, a=3, c=1):
    return (a * x + c) // 2 if x % 2 else x // 2

def B(x):
    return min((y + 1 for y in chain(x) if y % 2), default=INF)

def one(x):
    q = chain(x)[-1]
    s = v3(2 * q + 1)
    alt = 2 ** s * ((2 * q + 1) // 3 ** s) if s else INF
    return min(B(x), alt)

def affine_inverse(c, slope, word):
    """Return exact affine states, checking every guard for every integer j."""
    states = [(c, slope)]
    for letter in word:
        if letter == 'E':
            c *= 2
            slope *= 2
        else:
            check((2 * c - 1) % 3 == 0 and 2 * slope % 3 == 0, ('uniform O guard', c, slope))
            c, slope = ((2 * c - 1) // 3, 2 * slope // 3)
        check(c > 0 and slope >= 0, ('uniform positivity', c, slope))
        states.append((c, slope))
    return states

def cycle(start, a, c):
    seen = {}
    path = []
    x = start
    while x not in seen:
        check(len(path) < 200, 'control cycle cap')
        seen[x] = len(path)
        path.append(x)
        x = T(x, a, c)
    return {'tail': path[:seen[x]], 'cycle': path[seen[x]:]}

def single_E_block_heads(z, R):
    """All odd heads <R-1 from O^j E^e O^k, e>=1, at any clocks.

    Reverse the word from each of the finitely many candidate odd heads.
    Its initial O-run is finite, and its following E-run strictly falls.
    This is complete without bounding e or k in advance.
    """
    targets = set(chain(z))
    hits = []
    for h in range(1, R - 1, 2):
        y = h
        k = 0
        while y % 2:
            y = T(y)
            k += 1
        e = 0
        while y % 2 == 0:
            y //= 2
            e += 1
            if y in targets:
                hits.append({'h': h, 'j': chain(z).index(y), 'e': e, 'k': k})
    return hits

def main():
    result = {'one_step_grid': 0, 'transport_grid': 0}
    for x in range(1, 301):
        check(F(1, x)[0] == one(x), ('F1', x))
        result['one_step_grid'] += 1
        for d in range(7):
            y = T(x)
            if x % 2:
                rhs = F(d, x)[0]
                if d:
                    rhs = min(rhs, F(d - 1, 3 * x + 1)[0])
                check(F(d, y)[0] == rhs, ('odd transport', x, d))
                if d >= 2:
                    check(F(d - 1, 3 * x + 1)[0] == F(d - 2, 6 * x + 2)[0], ('odd branch two E', x, d))
            else:
                rhs = min(F(d, x)[0], y + 1 if y % 2 else INF)
                if y % 3 == 2:
                    rhs = min(rhs, F(d + 1, (x - 1) // 3)[0])
                check(F(d + 1, y)[0] == rhs, ('even transport', x, d))
            result['transport_grid'] += 1
        if x % 50 == 0:
            F.cache_clear()
    word = 'EEOEOOOOEOOO'
    states = affine_inverse(167, 39366, word)
    check(states[-1] == (103, 24576), 'family affine head')
    n0, ns = (111, 26244)
    h0, hs = states[-1]
    check(n0 % 3 == ns % 3 == 0, 'greedy enters multiples of three')
    check(n0 % 4 == 3 and ns % 4 == 0, 'first forward rank remains R')
    check((n0 + 1) % 3 != 0 and ns % 3 == 0, 'original canonical')
    check((h0 + 1) % 3 != 0 and hs % 3 == 0, 'head canonical')
    check(h0 < n0 and hs < ns, 'uniform strict payment')
    check((3 * n0 + 1) // 2 == 167 and 3 * ns // 2 == 39366, 'forward meeting')
    for j in (0, 1, 2, 7, 100, 10 ** 20):
        n = n0 + ns * j
        z = T(n)
        h = h0 + hs * j
        check(replay(z, word) == h, ('family replay', j))
        check(T(n) == z and rank(z) == n + 1, ('no forward payment', j))
        check(G(12, z)[0] == n + 1, ('greedy finite calibration', j))
    result['greedy_family'] = {'n': [n0, ns], 'z': [167, 39366], 'h': [h0, hs], 'inverse_word': word, 'e': word.count('E'), 'k': word.count('O'), 'affine_states': states, 'proof_of_all_budget_G': 'After the sole O, every E multiple of n is divisible by 3 and has no O edge.'}
    check(single_E_block_heads(167, 112) == [], 'no one-E-block payment at any clocks')
    result['single_E_block_at_167'] = {'R': 112, 'all_odd_heads_checked': 55, 'paying_heads': single_E_block_heads(167, 112), 'direct_O_tail_rank': 112, 'multiblock_word': word, 'multiblock_head': 103}
    x = 3
    D = 0
    plateau = []
    for t in range(5):
        vals = [F(D + b, x)[0] for b in range(9)]
        check(all((v == (4 if t < 4 else 2) for v in vals)), ('plateau', t, x))
        plateau.append({'t': t, 'z': x, 'D': D, 'F_values': vals})
        if x % 2 == 0:
            D += 1
        x = T(x)
    result['fixed_original_plateau'] = plateau
    result['native_controls'] = {}
    for a, c in ((3, -1), (5, 1)):
        paths = {str(n): cycle(n, a, c) for n in (1, 3, 5, 17)}
        low = set(paths['1']['tail'] + paths['1']['cycle'] + paths['3']['tail'] + paths['3']['cycle'])
        target = set(paths['5']['tail'] + paths['5']['cycle'])
        check(not low.intersection(target), ('native minimum plateau', a, c))
        result['native_controls'][f'{a},{c}'] = paths
    cross = []
    for j in (0, 1, 2, 100, 10 ** 20):
        u = 61 + 81 * j
        a = 3 * u
        z = a - 1
        w = 'EE' + 'O' * 5
        h = replay(z, w)
        check(h + 1 == 32 * (4 * u - 1) // 81, 'crossing exact head')
        check(h + 1 < 2 * u, 'crossing strict local payment')
        cross.append({'u': u, 'z': z, 'head': h, 'direct_rank': 2 * u})
    result['first_crossing_family'] = cross
    result['checks'] = CHECKS
    (OUT / 'transport.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
