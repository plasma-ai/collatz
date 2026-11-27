"""Exact positive partition controls; finite histories only, no asymptotic inference.

Output is disposable; constructors retain one source per history. Enumerate every binary
partition on short complete windows and a stated periodic family on long ones.
Retain the actual source and compute both valuations and the full final gcd.
"""
from local_checks import require, OUT
from pathlib import Path
import importlib.util
import json
import math
from fractions import Fraction as F
import words as ex

def histories():
    rows = []
    for name, ds in [('ramp', list(range(8, 42))), ('burst', [4, 6, 10, 16, 24, 6, 8, 12, 13])]:
        w = [b for d in ds for b in [1] * d + [0, 1, 0]]
        x = ex.realizer(w)
        xs,bits=ex.word(x,400000)
        require(bits[:len(w)]==w, 'prescribed parity prefix')
        rows.append((name, x, ex.stretches(x, 4, upto=len(w))))
    for K, D, G in [(6, 126, 181), (8, 238, 353)]:
        M = ((1 << G) * ((1 << D - 1) - 1) + 1) // 81
        require(81 * M == (1 << G) * ((1 << D - 1) - 1) + 1, 'partitions.py:25')
        x = 16 * M - 1
        rows.append((f'phase4_K{K}', x, ex.stretches(x, 4)))
    x = (1 << 25) - 1
    rows.append(('fixed_2pow25_minus1', x, ex.stretches(x, 4)))
    a, b = (3 ** 4, 2 ** 5)
    I, J, T = (a * a + b * b, a + b, a * a + a * b + b * b)
    congr = [((b ** 3 - T) * pow(a ** 3, -1, 2 * b ** 3), 2 * b ** 3), (-b * pow(a * a, -1, I), I), (1, T), ((b - 1) * pow(a, -1, J), J), (1, 3)]
    M, mod = (0, 1)
    for r, n in congr:
        M += mod * ((r - M) * pow(mod, -1, n) % n)
        mod *= n
    x = 16 * M - 1
    E = ex.stretches(x, 4, upto=20)
    require(len(E) == 3 and all(((e['D'], e['K'], e['C']) == (4, 5, 1) for e in E)), 'partitions.py:42')
    rows.append(('interleaving_L1460_theta4', x, E))
    return rows

def partition_price(terms, X, L, mask):
    Y1 = sum((t for i, t in enumerate(terms[1:]) if mask >> i & 1))
    Y0 = X - Y1
    require(Y0 > 0 and Y1 > 0, 'partitions.py:51')
    g = math.gcd(Y0, Y1)
    z0, z1 = (Y0 // g, Y1 // g)
    binary = ex.v(g, 2)
    outside = ex.out(z0) * ex.out(z1)
    require(math.gcd(z0, z1) == 1, 'partitions.py:56')
    H = max(z0, z1)
    defect = L - binary - ex.lg(outside)
    raw = binary + ex.lg(ex.out(Y0) * ex.out(Y1))
    require(abs(L - raw + 2 * ex.lg(ex.out(g)) - defect) < 1e-08, 'partitions.py:61')
    m = X >> L
    require(ex.out(g) == math.gcd(m, ex.out(Y1)), 'partitions.py:63')
    require(ex.v(Y0, 2) == binary, 'partitions.py:67')
    budget_integer = (1 << binary) * outside
    require(budget_integer * m * 3 ** ex.v(Y0, 3) >= terms[0], 'partitions.py:69')
    if not mask >> len(terms) - 2 & 1:
        require(ex.v(Y0, 3) == 0, 'partitions.py:71')
        require(budget_integer * m >= terms[0], 'partitions.py:72')
    first = (mask & -mask).bit_length() - 1
    last_bank = max((i for i in range(len(terms) - 1) if not mask >> i & 1), default=-1)
    uncovered = ex.v(terms[first], 3) - ex.v(terms[first + 1], 3) if first > last_bank else 0
    raw_budget_integer = (1 << binary) * ex.out(Y0) * ex.out(Y1)
    require(raw_budget_integer * 3 ** uncovered >= terms[0], 'partitions.py:77')
    return dict(mask=mask, defect=defect, log_height=ex.lg(H), v2_g=binary, out_g=str(ex.out(g)), source_group_v3=ex.v(Y0, 3), raw_outside_product_bits=raw - binary, primitive_outside_product=str(outside), primitive_height=str(H), Y0=str(Y0), Y1=str(Y1))

def partition_test(E, e, f):
    ms, N, S = ex.hist(E)
    L, T = (N[f] - N[e], S[f] - S[e])
    terms = [3 ** T * ms[e]] + [3 ** (S[f] - S[i + 1]) * (1 << N[i] - N[e]) * E[i]['C'] for i in range(e, f)]
    X = ms[f] << L
    require(sum(terms) == X, 'partitions.py:92')
    r = f - e
    if r <= 16:
        masks = range(1, 1 << r)
        scope = 'every binary partition'
    else:
        masks = set()
        for p in range(1, 9):
            for pat in range(1, 1 << p):
                masks.add(sum((1 << i for i in range(r) if pat >> i % p & 1)))
        for t in range(r):
            masks.add((1 << r) - 1 ^ (1 << t) - 1)
        scope = 'periodic masks with period <=8, plus every terminal interval'
    best = None
    best_score = None
    count = 0
    for mask in masks:
        row = partition_price(terms, X, L, mask)
        count += 1
        score = row['defect'] - 0.01 * row['log_height']
        if best is None or row['defect'] > best['defect']:
            best = row
        if best_score is None or score > best_score[0]:
            best_score = (score, row)
    E1 = E[f - 1]['K'] - ex.lg(E[f - 1]['C']) - ex.lg(ms[e])
    return dict(window=[e, f], L=L, source=str(ms[e]), source_bits=ex.lg(ms[e]), scope=scope, partitions=count, best_defect=best, best_eps01_score=best_score[0], best_eps01_mask=best_score[1]['mask'], E1_one_block_bound=E1)

def balanced_test(E):
    ms, N, S = ex.hist(E)
    eps = 0.049 / (4 * math.log2(3))
    rows = []
    for e in range(len(E)):
        if ms[e] > 1024:
            continue
        minimum = None
        for f in range(e + 1, len(E) + 1):
            i = f - 1
            q = F((1 << E[i]['K']) * ms[i + 1], E[i]['C'])
            if minimum is None or q < minimum:
                minimum = q
            L, T, B = ex.block(ms, N, S, e, f)
            require(F((f - e) * (1 << L) * ms[f], B) >= minimum, 'partitions.py:138')
            restart_M = 3 ** E[e]['w'] * ms[e]
            g = math.gcd(ms[e], ms[f])
            require(math.gcd(B, ms[e]) == g, 'partitions.py:141')
            minlog = ex.lg(minimum.numerator) - ex.lg(minimum.denominator)
            balance = minlog - ex.lg(ms[f]) - math.log2(f - e)
            costs = math.log2(3) * eps * (L + E[e]['d']) + (1 + eps) * ex.lg(restart_M + 1) + ex.lg(g)
            rows.append(dict(window=[e, f], L=L, balance=balance, cost_without_Ceps=costs, margin_without_Ceps=balance - costs, source=str(ms[e]), restart_M=str(restart_M), g=str(g), d=E[e]['d']))
    return dict(windows=len(rows), positive_without_Ceps=sum((r['margin_without_Ceps'] > 0 for r in rows)), best=sorted(rows, key=lambda r: r['margin_without_Ceps'], reverse=True)[:8])

def separated_forms(E):
    ms, N, S = ex.hist(E)
    j = len(E)
    cuts = sorted(set([0, j // 3, 2 * j // 3, j]))
    if len(cuts) != 4:
        return None
    f = j
    terms = [3 ** S[f] * ms[0]]
    for l, r in zip(cuts, cuts[1:]):
        L, T, B = ex.block(ms, N, S, l, r)
        terms.append((1 << N[l]) * 3 ** (S[f] - S[r]) * B)
    require(sum(terms) == ms[f] << N[f], 'partitions.py:163')
    vals = [ex.v(t, 3) for t in terms]
    require(all((vals[k] > vals[k + 1] for k in range(len(vals) - 1))), 'partitions.py:165')
    g = math.gcd(*terms)
    h = ex.lg(max(terms) // g)
    min_gap = min((vals[k] - vals[k + 1] for k in range(len(vals) - 1)))
    return dict(cuts=cuts, primitive_gcd=str(g), primitive_point=[str(t // g) for t in terms], ternary_valuations=vals, min_ternary_gap=min_gap, primitive_height_bits=h, separation_over_height=min_gap * math.log2(3) / h, forms='coordinate hyperplanes and sum; primitive coefficients 0,1')

def moving_pair(E):
    ms, N, S = ex.hist(E)
    M, m, K, D = (ms[0], ms[-1], N[-1], S[-1])
    q0 = F(-1, 3 ** E[0]['zeta'])
    qf = F(-E[-1]['C'], 1 << E[-1]['K'])
    den = math.lcm(q0.denominator, qf.denominator)
    coeff = (int(den * (M + q0)), -int(den * qf), -den)
    cg = math.gcd(*coeff)
    require(cg == 1, 'partitions.py:186')
    point = (3 ** D, 1 << K, (1 << K) * m)
    require(math.gcd(*point) == 1, 'partitions.py:188')
    Fval = sum((c * x for c, x in zip(coeff, point)))
    require(Fval != 0, 'partitions.py:190')
    main = 3 ** D * int(den * (M + q0))
    g = math.gcd(main, Fval)
    Q = abs(Fval // g)
    W = (M + 1) * ex.H(q0) * ex.H(qf) * ex.out(Q)
    require(W == ex.price(M, m, K, D, q0, qf), 'partitions.py:195')
    return dict(q0=str(q0), qf=str(qf), primitive_point=[str(x) for x in point], primitive_form=[str(c) for c in coeff], form_height=str(max(map(abs, coeff))), point_height=str(max(point)), form_height_bits=ex.lg(max(map(abs, coeff))), point_height_bits=ex.lg(max(point)), source_center_height=str(ex.H(q0)), endpoint_center_height=str(ex.H(qf)), full_gcd=str(g), Q=str(Q), W=str(W), logW_over_K=ex.lg(W) / K)

def main():
    output = []
    for name, x, E in histories():
        j = len(E)
        windows = {(0, j)}
        if j > 16:
            windows.add((j - 16, j))
        if name.startswith('phase4'):
            windows.update({(0, 2), (1, j)})
        parts = [partition_test(E, e, f) for e, f in sorted(windows)]
        ms, N, S = ex.hist(E)
        ratios = []
        for i, z in enumerate(E):
            g = math.gcd(ms[i], ms[i + 1])
            require(z['C'] % g == 0, 'partitions.py:215')
            ratios.append(ex.lg(max(ms[i], ms[i + 1]) // g))
        output.append(dict(name=name, source_x=str(x), edges=E, partitions=parts, balance=balanced_test(E), forms=separated_forms(E), moving_pair=moving_pair(E), bank_ratio_height_bits=ratios))
        print(name, 'edges', j, 'N', N[-1], flush=True)
        for row in parts:
            print(' ', row['window'], row['partitions'], 'best defect', round(row['best_defect']['defect'], 4), 'E1', round(row['E1_one_block_bound'], 4), 'score', round(row['best_eps01_score'], 4), flush=True)
        print(' balance best', output[-1]['balance']['best'][:1], flush=True)
    (OUT / 'partitions.json').write_text(json.dumps(output, indent=2) + '\n')
if __name__ == '__main__':
    main()
