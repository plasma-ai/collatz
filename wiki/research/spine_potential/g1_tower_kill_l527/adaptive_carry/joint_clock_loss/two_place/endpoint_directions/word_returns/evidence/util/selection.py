"""Partial-quotient selection with full prices on one unchanged source-one path.

Every prefix cut is tried. In the main valuation case we exhaust the two
coordinate axes (s>=0,w=0,z=0) and (s=0,w>=0,z=0); not the full 3D cover.
Every convergent on each tested cell is retained, with the source price,
endpoint height, and full primitive Q. Nothing asserts an infinite path.
"""
from paths import ROOT, OUT, ASSETS
from checks import require
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from endpoint_centers import JOINT, H, build, price, lg

def proper_convergents(num, den):
    n, d = (num, den)
    pm, p, qm, q = (0, 1, 1, 0)
    em, err = (-num, den)
    while d:
        a, rem = divmod(n, d)
        pn, qn, en = (a * p + pm, a * q + qm, a * err + em)
        if rem:
            anext = d // rem
            yield (pn, qn, en, anext)
        pm, p, qm, q, em, err = (p, pn, q, qn, err, en)
        n, d = (d, rem)

def search(M, es, j):
    ms, ns, ss, us, ts = build(M, es[:j])
    N, S = (ns[j], ss[j])
    threshold = 1 << 99 * N // 100
    count = cells = large_next = cheap = 0
    best = None
    best_before_alignment = None
    for e in range(j):
        L, T = (N - ns[e], S - ss[e])
        q0 = us[e] - M
        cost = (M + 1) * H(q0)
        if cost >= threshold:
            continue
        params = [(s, 0) for s in range(L)] + [(0, w) for w in range(1, T)]
        for s, w in params:
            if cost * (1 << s) >= threshold:
                continue
            A, B = (L - s, T - w)
            num, den = (3 ** B, 1 << A)
            cells += 1
            for b, r, Q, anext in proper_convergents(num, den):
                count += 1
                if not b or not Q or math.gcd(r, 6 * ms[e]) != 1 or (b % 3 == 0) or (s and b % 2 == 0):
                    continue
                require(F(1, anext + 2) < F(r * abs(Q), den) <= F(1, anext), 'F(1, anext + 2) < F(r * abs(Q), den) <= F(1, anext)')
                lower = F(cost * (1 << L), anext + 2)
                if lower >= threshold:
                    continue
                large_next += 1
                d = (1 << s) * r
                u = ms[e] * 3 ** w * b - ms[j] * d
                require(math.gcd(d, u) == 1, 'math.gcd(d, u) == 1')
                gamma = F(max(abs(u), d), d)
                W = cost * max(abs(u), d) * abs(Q)
                require(lower * gamma < W, 'lower * gamma < W')
                pre = cost * d * abs(Q)
                item = dict(e=e, s=s, w=w, b=str(b), r=str(r), Q=str(Q), a_next=anext, W=str(W), J_over_N=lg(W) / N, pre_alignment_over_N=lg(pre) / N, alignment_bits=lg(gamma))
                if best_before_alignment is None or pre < int(best_before_alignment['pre_W']):
                    best_before_alignment = {**item, 'pre_W': str(pre)}
                if best is None or W < int(best['W']):
                    rec = price(M, ms[j], N, S, q0, F(u, d))
                    require(int(rec['paid']) == W and int(rec['Q']) == Q, "int(rec['paid']) == W and int(rec['Q']) == Q")
                    best = item
                if W < threshold:
                    cheap += 1
    ans = dict(j=j, N=N, S=S, source=M, source_unchanged=True, cells=cells, convergents=count, next_quotient_threshold_passes=large_next, cheap=cheap, best=best, best_before_alignment=best_before_alignment, scope='all prefix cuts; s-axis and w-axis; z=0')
    print(json.dumps(ans), flush=True)
    return ans

def main():
    sys.set_int_max_str_digits(1000000)
    data = json.loads((JOINT / 'separated_loss/pointwise_paths/evidence/assets/slow_clock_path.json').read_text())
    M = int(data['source'])
    es = [tuple((int(e[k]) for k in ('D', 'K', 'C'))) for e in data['sequence']]
    ans = [search(M, es, j) for j in (8, 16, 32)]
    (OUT / 'selection.json').write_text(json.dumps(ans, indent=2) + '\n')
if __name__ == '__main__':
    main()
