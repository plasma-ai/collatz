from local_checks import OUT, require
"""Full-gcd terminal-block removal and freshly chosen source centers.

Finite integer controls; no infinite H1 realization is inferred.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys
HERE = OUT
from phase_tests import anchors, edge, H, lg, price, val
from placed_bursts import run
from common import cfs, outside
from common import build

def control(x0, h, label):
    x = x0
    xs, bits = ([x], [])
    for _ in range(20000):
        if x == 1:
            break
        b = x % 2
        bits.append(b)
        x = (3 * x + 1) // 2 if b else x // 2
        xs.append(x)
    aa = anchors(xs, bits, h)
    es = []
    for left, right in zip(aa, aa[1:]):
        t = edge(bits, left, right)
        if t is None or min(t['D'], t['K']) < 2:
            break
        if t['C'] ** 1000 > 1 << 951 * t['K']:
            break
        es.append(t)
        if len(es) == 32:
            break
    require(aa and len(es) >= 2, 'press_terminal:39: aa and len(es) >= 2')
    require(aa[0]['pos'] == 0, "press_terminal:40: aa[0]['pos'] == 0")
    M, z = (aa[0]['m'], aa[0]['z'])
    triples = [(t['D'], t['K'], t['C']) for t in es]
    ms, ns, ss, us = build(M, triples)
    counts = dict(candidates=0, exact_degeneracies=0, formula_checks=0, valuation_exceptions=0, one_percent_savings=0)
    best = None
    endpoints = sorted({min(4, len(es)), min(8, len(es)), len(es)})
    for j in endpoints:
        for e in range(1, j):
            B, L = (0, 0)
            for D, K, C in triples[e:j]:
                B = 3 ** D * B + (C << L)
                L += K
            qj = F(-B, 1 << L)
            require(qj.denominator == 1 << L, 'press_terminal:55: qj.denominator == 1 << L')
            require((ms[j] + qj) * (1 << L) == 3 ** (ss[j] - ss[e]) * ms[e], 'press_terminal:56: (ms[j] + qj) * (1 << L) == 3 ** (ss[j] - ss[e]) * ms[e]')
            centers = {F(-1, 3 ** z), F(0)}
            centers.update(cfs(us[e] - M))
            for q0 in centers:
                result = price(M, ms[j], ns[j], ss[j], q0, qj)
                if result is None:
                    require(M + q0 == us[e], 'press_terminal:62: M + q0 == us[e]')
                    counts['exact_degeneracies'] += 1
                    continue
                counts['candidates'] += 1
                W, Q, g = result
                b, u = (q0.denominator, q0.numerator)
                alpha = b * M + u
                require(alpha > 0, 'press_terminal:69: alpha > 0')
                v, w = (val(alpha, 2), val(b, 3))
                if ns[e] > v and ss[e] + val(alpha, 3) > w:
                    d = math.gcd(outside(alpha), ms[e])
                    rr = b * (ms[e] << ns[e]) - 3 ** ss[e] * alpha
                    divisor = (1 << v) * 3 ** w * d
                    require(rr % divisor == 0, 'press_terminal:75: rr % divisor == 0')
                    require(Q == rr // divisor and math.gcd(abs(Q), 6) == 1, 'press_terminal:76: Q == rr // divisor and math.gcd(abs(Q), 6) == 1')
                    error = abs(1 - F(alpha, b) / us[e])
                    require(W >= (1 << ns[j]) * ms[e] * error, 'press_terminal:78: W >= (1 << ns[j]) * ms[e] * error')
                    counts['formula_checks'] += 1
                else:
                    counts['valuation_exceptions'] += 1
                    if ns[e] <= v:
                        require(W >= 1 << ns[j], 'press_terminal:83: W >= 1 << ns[j]')
                    else:
                        require(b % 3 ** ss[e] == 0, 'press_terminal:85: b % 3 ** ss[e] == 0')
                        require(W >= (M + 1) * 3 ** ss[e] * (1 << L), 'press_terminal:86: W >= (M + 1) * 3 ** ss[e] * (1 << L)')
                cheap = W ** 100 < 1 << 99 * ns[j]
                counts['one_percent_savings'] += int(cheap)
                ratio = lg(W) / ns[j]
                if best is None or ratio < best['J_over_N']:
                    best = dict(j=j, cut=e, N=ns[j], source_center=str(q0), endpoint_center=str(qj), W=str(W), Q=str(Q), J_over_N=ratio, finite_saving=cheap)
    return dict(label=label, original_x=str(x0), M=str(M), original_phase=z, edges=triples, counts=counts, best=best, scope='Finite complete prefix of one unchanged ordinary integer; no cofinal inference')

def refresh(row):
    """Test both moving centers; endpoint is not restricted to toll removal."""
    M = int(row['M'])
    ms, ns, ss, us = build(M, row['edges'])
    j = len(row['edges'])
    source_centers = {F(-1, 3 ** row['original_phase']), F(0)}
    cuts = sorted({1, j // 2, j - 1})
    for e in cuts:
        source_centers.update(cfs(us[e] - M))
    checks = zeros = bad_signs = cheap = 0
    best = None
    for q0 in source_centers:
        zero = F(3 ** ss[j] * (M + q0), 1 << ns[j]) - ms[j]
        for qj in cfs(zero):
            result = price(M, ms[j], ns[j], ss[j], q0, qj)
            if result is None:
                if M + q0 <= 0 or ms[j] + qj <= 0:
                    bad_signs += 1
                else:
                    require(qj == zero, 'press_terminal:118: qj == zero')
                    zeros += 1
                continue
            W, Q, g = result
            checks += 1
            cheap += int(W ** 100 < 1 << 99 * ns[j])
            if best is None or W < int(best['W']):
                best = dict(N=ns[j], source_center=str(q0), endpoint_center=str(qj), W=str(W), Q=str(Q), full_gcd=str(g), J_over_N=lg(W) / ns[j], finite_saving=W ** 100 < 1 << 99 * ns[j])
    return dict(label=row['label'], selected_cuts=cuts, source_centers=len(source_centers), candidates=checks, zero_residuals=zeros, invalid_signs=bad_signs, one_percent_savings=cheap, best=best, scope='All ordinary convergents at the stated cuts; not all rational centers')

def main():
    sys.set_int_max_str_digits(1000000)
    rows = [control((1 << 25) - 1, 2, 'fixed_source_33554431')]
    for K in (6, 8):
        r = run(K)
        z, G = (r['D'] - 1, r['G'])
        M = ((1 << G) * ((1 << z) - 1) + 1) // 81
        rows.append(control((M << 4) - 1, 4, 'placed_burst_K' + str(K)))
    (HERE / 'press_terminal.json').write_text(json.dumps(rows, indent=2) + '\n')
    refreshed = [refresh(row) for row in rows]
    (HERE / 'press_refresh.json').write_text(json.dumps(refreshed, indent=2) + '\n')
    for row in rows:
        print(row['label'], 'edges', len(row['edges']), row['counts'], {k: v for k, v in row['best'].items() if k not in ('endpoint_center', 'W', 'Q')}, flush=True)
    for row in refreshed:
        print('refresh', row['label'], row['candidates'], row['one_percent_savings'], row['best']['J_over_N'], flush=True)
if __name__ == '__main__':
    main()
