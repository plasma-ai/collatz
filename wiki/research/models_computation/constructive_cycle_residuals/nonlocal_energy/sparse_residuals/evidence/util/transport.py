"""Exact finite evidence for block transport and mixed-defect failures.

Reconstructs the complete retained source, enumerates all 289 ordered block
edge pairs, separates exact zeros, and checks native controls and small shadows.
No assertion of a universal residual supplier follows from these finite checks.
"""
import json
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
from checks import require
from core import source
ROOT = Path(__file__).resolve().parents[2]

def norm(x, p=3):
    x = abs(Q(x))
    if not x:
        return Q(0)
    n, d = (x.numerator, x.denominator)
    for prime in (2, p):
        while n % prime == 0:
            n //= prime
        while d % prime == 0:
            d //= prime
    return Q(n, d)

def analyze(w, p=3, c=1):
    D, nums, labs = source(w, p, c)
    K = len(w)
    xs = [Q(n, D) for n in nums[:K]]
    starts = [i for i in range(K) if w[i - 1] > 1]
    blocks = []
    for i in starts:
        k = 1
        while w[(i + k - 1) % K] == 1:
            k += 1
        ell = w[(i + k - 1) % K] - 1
        blocks.append((i, k, ell))
    qs = [Q(nums[labs.index('q' + str(i))], D) for i in starts]
    maps = []
    for s, (i, k, ell) in enumerate(blocks):
        kn = blocks[(s + 1) % len(blocks)][1]
        a = ell + kn
        lam = Q(p ** k, 2 ** a)
        b = Q(c * (2 ** ell - 1), 2 ** a)
        require(qs[(s + 1) % len(qs)] == lam * qs[s] + b, 'qs[(s + 1) % len(qs)] == lam * qs[s] + b')
        F = b / (1 - lam)
        z = qs[s] - F
        require(norm(qs[(s + 1) % len(qs)] - qs[s], p) == abs(p ** k - 2 ** a) * norm(z, p), 'norm(qs[(s + 1) % len(qs)] - qs[s], p) == abs(p ** k - 2 ** a) * norm(z, p)')
        maps.append((lam, b, F))
    mixed = []
    for s in range(len(qs)):
        t = (s + 1) % len(qs)
        u = (s + 2) % len(qs)
        l, b, F = maps[s]
        ll, bb, FF = maps[t]
        z = qs[s] - F
        require(qs[t] - FF == l * z + F - FF, 'qs[t] - FF == l * z + F - FF')
        require(qs[u] - qs[t] == (ll - 1) * (l * z + F - FF), 'qs[u] - qs[t] == (ll - 1) * (l * z + F - FF)')
        R = qs[u] - (1 + ll) * qs[t] + ll * qs[s]
        require(R == (ll - l) * qs[s] + bb - b, 'R == (ll - l) * qs[s] + bb - b')
        mixed.append(dict(start=blocks[s][0], value=str(R), norm=str(norm(R, p))))
    pairs = [norm(a - b, p) for a, b in combinations([Q(n, D) for n in nums], 2) if a != b]
    equal_edges = []
    for s in range(len(qs)):
        t = (s + 1) % len(qs)
        if blocks[s][1:] == blocks[t][1:]:
            equal_edges.append(dict(start=blocks[s][0], type=blocks[s][1:], norm=str(norm(qs[t] - qs[s], p)), zero=qs[t] == qs[s]))
    return (dict(K=K, D=D, blocks=blocks, maps=[[str(v) for v in m] for m in maps], equal_edges=equal_edges, min_pair=str(min(pairs)) if pairs else None, mixed=mixed), (D, nums, labs))

def defects(w, p=3, c=1):
    row, (D, nums, labs) = analyze(w, p, c)
    starts = [b[0] for b in row['blocks']]
    qs = [Q(nums[labs.index('q' + str(i))], D) for i in starts]
    best = None
    vector = None
    exact_zeros = 0
    counts = 0
    for t, (_, k, ell) in enumerate(row['blocks']):
        a = ell + row['blocks'][(t + 1) % len(qs)][1]
        for s in range(len(qs)):
            coeff = {}
            for i, v in (((t + 1) % len(qs), 2 ** a), (t, -2 ** a), ((s + 1) % len(qs), -p ** k), (s, p ** k)):
                coeff[i] = coeff.get(i, 0) + v
            coeff = {i: v for i, v in coeff.items() if v}
            require(sum(coeff.values()) == 0, 'sum(coeff.values()) == 0')
            y = sum((v * qs[i] for i, v in coeff.items()))
            require(y == 2 ** a * (qs[(t + 1) % len(qs)] - qs[t] - Q(p ** k, 2 ** a) * (qs[(s + 1) % len(qs)] - qs[s])), 'y == 2 ** a * (qs[(t + 1) % len(qs)] - qs[t] - Q(p ** k, 2 ** a) * (qs[(s + 1) % len(qs)] - qs[s]))')
            if not y:
                exact_zeros += 1
                continue
            value = norm(y, p)
            if value < 1:
                counts += 1
            if best is None or value < best:
                best = value
                vector = {'terms': [(v, 'q' + str(starts[i])) for i, v in coeff.items()], 's': s, 't': t, 'mass': sum((abs(v) for v in coeff.values())), 'height': max((abs(v) for v in coeff.values())), 'support': len(coeff), 'full_numerator': sum((v * nums[labs.index('q' + str(starts[i]))] for i, v in coeff.items())), 'D': D, 'norm': str(value)}
    return dict(best=vector, successes=counts, exact_zeros=exact_zeros, total=len(qs) ** 2)

def run():
    word = json.loads((ROOT / 'evidence/assets/local_word.json').read_text())[0]['word']
    local, data = analyze(word)
    D, nums, labs = data
    N = nums[13] + nums[18] - nums[34]
    require(N == -3 ** 9 * 3226238371242083, 'N == -3 ** 9 * 3226238371242083')
    require(norm(Q(N, D)) < 1, 'norm(Q(N, D)) < 1')
    local['triple'] = {'numerator': N, 'norm': str(norm(Q(N, D))), 'indices': [13, 18, 34]}
    converted = []
    for idx, coef in ((13, 1), (18, 1), (34, -1)):
        start, k, ell = next(((i, k, e) for i, k, e in local['blocks'] if (idx - i) % len(word) < k))
        j = (idx - start) % len(word)
        converted.append((coef * 3 ** j * 2 ** (k - j), start))
    local['triple_quotient_form'] = {'terms': converted, 'constant': -1}
    require(sum((coef * Q(nums[labs.index('q' + str(i))], D) for coef, i in converted)) - 1 == Q(N, D), "sum((coef * Q(nums[labs.index('q' + str(i))], D) for coef, i in converted)) - 1 == Q(N, D)")
    controls = []
    for p, c, w in ((3, -1, [1, 2]), (3, -1, [1, 1, 1, 2, 1, 1, 4]), (5, 1, [1, 1, 5]), (5, 1, [1, 3, 3]), (3, 1, [2]), (3, 1, [2, 2, 2])):
        row, (d, ns, ls) = analyze(w, p, c)
        require(all((n % d == 0 for n in ns)), 'all((n % d == 0 for n in ns))')
        require(all((Q(m['norm']) >= 1 or m['value'] == '0' for m in row['mixed'])), "all((Q(m['norm']) >= 1 or m['value'] == '0' for m in row['mixed']))")
        controls.append(dict(p=p, c=c, word=w, **row))
    calibrations = [analyze(w)[0] for w in ([1, 2, 2], [1, 1, 3])]
    shadows = []
    for n, t in ((6, 2), (10, 3), (20, 4)):
        w = [1, 2] * n
        w[-1] += t
        row, (d, ns, ls) = analyze(w)
        qs = [Q(ns[ls.index('q' + str(2 * j))], d) for j in range(n)]
        lam = Q(9, 8)
        Z = qs[0] + 1
        for j in range(n):
            require(qs[j] == lam ** j * Z - 1, 'qs[j] == lam ** j * Z - 1')
        diffs = qs[:]
        for order in (1, 2, 3):
            diffs = [b - a for a, b in zip(diffs, diffs[1:])]
            for v in diffs:
                require(norm(v) == norm(Z), 'norm(v) == norm(Z)')
        shadows.append(dict(n=n, t=t, D=d, Z=str(Z), pair_norm=str(norm(qs[1] - qs[0]))))
    rows = {'local': defects(word), 'calibrations': [defects(w) for w in ([1, 2, 2], [1, 1, 3])], 'shadows': [defects([1, 2] * (n - 1) + [1, 2 + t]) for n, t in ((6, 2), (10, 3), (20, 4))]}
    controls = []
    for p, c, w in ((3, -1, [1, 2]), (3, -1, [1, 1, 1, 2, 1, 1, 4]), (5, 1, [1, 1, 5]), (5, 1, [1, 3, 3]), (3, 1, [2]), (3, 1, [2, 2, 2])):
        result = defects(w, p, c)
        require(result['successes'] == 0, "result['successes'] == 0")
        controls.append(dict(p=p, c=c, word=w, **result))
    require(local['min_pair'] == str(Q(472105548546000443, 420491770248316829)), 'full-source pair minimum')
    require([e['start'] for e in local['equal_edges']] == [33, 34, 39], 'identical-block edges')
    require([Q(e['norm']) for e in local['equal_edges']] == [Q(2133279637947830293, 22131145802542991)] * 2 + [Q(189225718501805545, 22131145802542991)], 'run norms')
    require(all((m['value'] == '0' or Q(m['norm']) >= 1 for m in local['mixed'])), 'all adjacent defects fail')
    require(rows['local']['total'] == 289 and rows['local']['exact_zeros'] == 1 and (rows['local']['successes'] == 0), '289 mixed defects with one exact zero and no success')
    require(rows['local']['best']['norm'] == '1', 'mixed-defect minimum exactly one')
    require(rows['local']['best']['full_numerator'] == 2 * D, 'boundary witness numerator is 2D')
    require(rows['local']['best']['mass'] == 86 and rows['local']['best']['height'] == 43 and (rows['local']['best']['support'] == 3), 'boundary witness cost')
    require(all((r['successes'] == 0 for r in rows['calibrations'])), 'mixed family fails both calibrations')
    require([r['successes'] for r in rows['shadows']] == [28, 73, 342], 'exact shadow success counts')
    require([r['exact_zeros'] for r in rows['shadows']] == [4, 8, 18], 'exact shadow zero counts')
    require(len(controls) == 6 and all((r['successes'] == 0 for r in controls)), 'four native controls and two terminal words')
    D, nums, labs = source(word)
    y = Q(nums[13] + nums[18] - nums[34], D)
    q13 = Q(nums[labs.index('q13')], D)
    q16 = Q(nums[labs.index('q16')], D)
    q34 = Q(nums[labs.index('q34')], D)
    require(y == 8 * q13 + 18 * q16 - 2 * q34 - 1, 'odd witness in block coordinates')
    require(8 * y == 307 * q13 - 16 * q34 + 1, 'odd witness after adjacent transport')
    require(norm(y) == Q(169802019539057, 22131145802542991), 'exact nonlocal odd norm')
    require(norm(Q(2)) == 1 and norm(Q(3)) == 1 and (norm(Q(5)) == 5), 'product norm has no triangle inequality')
    print('Block transport: exact identities, 289 mixed defects, controls and three small shadows checked.')
