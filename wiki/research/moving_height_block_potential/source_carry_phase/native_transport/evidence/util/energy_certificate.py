"""Exact edge-overlap upper certificate and sign-free compression countertest.
Uses integer square-root inequalities and rational-outward native capacities.
"""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import sys, json
from common import OUT, capacities, SCALE, lam, need

def run(h):
    f = (OUT / f'flow_h{h}.txt').open()
    n, depths, e = map(int, f.readline().split())
    xs = list(map(int, f.readline().split()))
    pairs = [tuple(map(int, f.readline().split())) for _ in range(e)]
    memo = {}
    rows = []
    global_Ilo = global_Slo = global_affhi = 0
    total_upper = F(0)
    for r in range(1, depths + 1):
        d = list(map(int, f.readline().split()))
        tp = list(map(int, f.readline().split()))
        lo = [0] * n
        hi = [0] * n
        for u in range(n):
            if not d[u]:
                continue
            key = tp[u]
            if key not in memo:
                memo[key] = capacities(key & 255, key >> 8 & 255, key >> 16 & 255)
            lo[u], hi[u] = memo[key]
            need(d[u] == (hi[u] if d[u] > 0 else -lo[u]), 'd[u] == (hi[u] if d[u] > 0 else -lo[u])')
        arcs = []
        al = [0] * n
        ah = [0] * n
        bl = [0] * n
        bh = [0] * n
        for u, v, _ in pairs:
            if d[u] < 0 and d[v] > 0:
                u, v = (v, u)
            if d[u] > 0 and d[v] < 0:
                arcs.append((u, v))
                al[u] += lo[v]
                ah[u] += hi[v]
                bl[v] += lo[u]
                bh[v] += hi[u]
        A = sum((hi[u] for u in range(n) if d[u] > 0 and al[u]))
        B = sum((lo[v] for v in range(n) if d[v] < 0 and bh[v]))
        Ihi = sum((hi[u] for u in range(n) if d[u] > 0 and (not al[u])))
        Slo = sum((lo[u] for u in range(n) if d[u] > 0 and al[u] or (d[u] < 0 and bh[u])))
        Ilo = sum((lo[u] for u in range(n) if d[u] > 0 and (not al[u])))
        afflo = affhi = 0
        for u, v in arcs:
            root = isqrt(al[u] * bh[v])
            need(root > 0, 'root > 0')
            afflo += hi[u] * lo[v] // (root + 1)
            root = isqrt(al[u] * bl[v])
            need(root > 0, 'root > 0')
            affhi += (hi[u] * hi[v] + root - 1) // root
        rad = (A + B) ** 2 - 4 * afflo ** 2
        need(rad >= 0, 'rad >= 0')
        bound = F(2 * Ihi + A - B + isqrt(rad) + 1, 2)
        need(bound >= 0, 'bound >= 0')
        total_upper += bound
        global_Ilo += Ilo
        global_Slo += Slo
        global_affhi += affhi
        rows.append({'r': r, 'bound_upper_units': str(bound), 'affinity_lower_units': afflo, 'true_affinity_upper_units': affhi})
    rad = global_Slo ** 2 - 4 * global_affhi ** 2
    unsigned_lower = global_Ilo + isqrt(max(0, rad))
    allow = F(1 << h - 2) * lam[0] ** (2 * h)
    allow_hi = F(1 << h - 2) * lam[1] ** (2 * h)
    need(total_upper / SCALE < allow, 'signed edge Hellinger upper certificate fits')
    need(F(unsigned_lower, SCALE) > allow_hi, 'sign-free global energy compression exceeds allowance on actual capacities')
    out = {'h': h, 'signed_Hellinger_upper_units': str(total_upper), 'signed_Hellinger_ratio_upper': float(total_upper / SCALE / allow), 'true_sign_free_global_lower_units': unsigned_lower, 'true_sign_free_global_ratio_lower': float(F(unsigned_lower, SCALE) / allow_hi), 'rows': rows, 'standing': 'exact finite edge certificate and exact failure of sign-free scalar compression'}
    (OUT / f'energy_certificate_h{h}.json').write_text(json.dumps(out, indent=2))
    print(json.dumps({k: v for k, v in out.items() if k != 'rows'}), flush=True)
for arg in sys.argv[1:]:
    run(int(arg))
