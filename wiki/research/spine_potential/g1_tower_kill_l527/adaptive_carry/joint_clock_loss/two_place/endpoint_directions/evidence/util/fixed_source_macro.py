"""Repair the macro test's changing-source charge using generalized source-one paths.

These are compatible prefixes of the retained finite path, with independently
chosen one-edge extensions. They are not one infinite path or actual H1 words.
"""
from checks import require
from fractions import Fraction as F
import json
import math
from endpoint_centers import JOINT, LOCAL, H, build, lg, price
from endpoint_repairs import convergents
data = json.loads((JOINT / 'separated_loss/pointwise_paths/evidence/assets/slow_clock_path.json').read_text())
edges = [tuple((int(e[k]) for k in ['D', 'K', 'C'])) for e in data['sequence']]
M = int(data['source'])
ms, ns, ss, us, ts = build(M, edges)
rows = []
for j in [8, 16, 32, 64, 128]:
    N, S, m = (ns[j], ss[j], ms[j])
    options = []
    for denominator in [4, 8, 16, 32]:
        K = max(4, N // denominator)
        modulus = 1 << K
        limit = max(2, N + K - S + 12)
        for D in range(2, limit + 1):
            C = -pow(3, D, modulus) * m % modulus
            if not C or C % 3 == 0 or C.bit_length() > 951 * K // 1000:
                continue
            mn = (3 ** D * m + C) // modulus
            if mn % 2 == 0 or mn * (1 << N + K) > M * 3 ** (N + K) * (1 << 20):
                continue
            require(C ** 1000 <= 1 << 951 * K, 'fixed_source_macro: C ** 1000 <= 1 << 951 * K')
            separation = math.log2(3) * D - lg(C)
            options.append((separation, D, K, C, mn))
    if not options:
        rows.append(dict(j=j, N=N, S=S, no_extension=True))
        print('no extension', j, N, flush=True)
        continue
    separation, D, K, C, mn = max(options)
    future = F((1 << N + K) * mn, 3 ** (S + D))
    require(future == us[j] + F((1 << N) * C, 3 ** (S + D)), 'fixed_source_macro: future == us[j] + F((1 << N) * C, 3 ** (S + D))')
    count = 0
    best = None
    for q0 in convergents(future - M):
        if H(q0) >= 1 << N:
            continue
        r = price(M, m, N, S, q0, F(0))
        if r is None:
            continue
        count += 1
        if best is None or int(r['paid']) < int(best['paid']):
            best = r
            best['q0_num'] = str(q0.numerator)
            best['q0_den'] = str(q0.denominator)
    require(best is not None, 'fixed_source_macro: best is not None')
    if separation >= N / 50:
        require(3 ** (50 * D) >= C ** 50 * (1 << N), 'fixed_source_macro: 3 ** (50 * D) >= C ** 50 * (1 << N)')
    rows.append(dict(j=j, N=N, S=S, M=M, m=str(m), D=D, K=K, C=str(C), mnext=str(mn), candidates=len(options), separation=separation, separation_per_clock=separation / N, convergents=count, best=best))
    print('source-one macro', j, 'N', N, 'D K', D, K, 'gap/N', separation / N, 'best J/N', best['J'] / N, 'center height/N', best['h0'] / N, flush=True)
(LOCAL / 'fixed_source_macro.json').write_text(json.dumps(rows, indent=2) + '\n')
