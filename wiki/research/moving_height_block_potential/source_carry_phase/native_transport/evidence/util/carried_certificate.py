"""Exact full-carry capacities for the simultaneous supplier-split rule.
All roots use integer Newton iteration with exact endpoint inequalities.
All original carries and native second bits are replayed, without resetting x.
"""
from pathlib import Path
from fractions import Fraction as F
import sys, json, subprocess, math
import numpy as np
from common import OUT, lam, need, a, mul, weight, iroot
from graph import edges
ROOT_SCALE = 1 << 32
OUT_SCALE = 1 << 20

def root32(n, d):
    need(n > 0 and d > 0, 'positive root argument')
    target = n << 32 * 32
    z = iroot(target // d, 32)
    need(z ** 32 * d <= target < (z + 1) ** 32 * d, 'rational 32nd root enclosure')
    return (z, z + 1)

def moment(P, Q, K, bins):
    tr = (P, Q, K)
    if tr not in bins:
        lo, hi = mul(a, weight(*tr))
        bins[tr] = (lo.numerator * ROOT_SCALE // lo.denominator, (hi.numerator * ROOT_SCALE + hi.denominator - 1) // hi.denominator)
    return bins[tr]

def carried(M, cc, tt, aa):
    rl, rh = root32(cc, 3 ** tt)
    zl, zh = root32(1 << aa, 3 ** tt)
    lo = M[0] * (rl + 6000 * zl)
    hi = M[1] * (rh + 6000 * zh)
    den = ROOT_SCALE ** 2 // OUT_SCALE
    return (lo // den, (hi + den - 1) // den)

def run(h):
    path = OUT / f'carried_native_h{h}.tsv'
    subprocess.run([str(OUT / 'native_transport'), str(h), '1', str(path)], check=True)
    x, word, y, k, t, A, H, C, suffix = np.loadtxt(path, dtype=np.int64, ndmin=2).T
    graph = edges(word, h, 'all_swap')
    n = len(x)
    bins = {}
    cc = [3 * int(C[i]) + (1 << int(A[i])) for i in range(n)]
    tt = [int(ti) + 1 for ti in t]
    aa = [int(ai) + 1 for ai in A]
    z = [(3 * int(yi) + 1) // 2 for yi in y]
    w = [0] * n
    prev = [carried(moment(int(t[i]), int(A[i]), int(H[i]), bins), cc[i], tt[i], aa[i]) for i in range(n)]
    inp = OUT / f'carried_flow_h{h}.txt'
    res = OUT / f'carried_flow_h{h}.json'
    errors = []
    with inp.open('w') as f:
        f.write(f'{n} {int(H.max())} {sum((len(l) for l, r in graph))}\n')
        f.write(' '.join(map(str, x)) + '\n')
        for l, rr in graph:
            xor = word[l] ^ word[rr]
            for u, v, zz in zip(l, rr, xor):
                zz = int(zz)
                f.write(f'{u} {v} {int(zz == 3 * (zz & -zz))}\n')
        for r in range(1, int(H.max()) + 1):
            ds = []
            types = []
            err = 0
            for i in range(n):
                if r > H[i]:
                    ds.append(0)
                    types.append(0)
                    continue
                P = int(t[i]) + w[i]
                Q = int(A[i]) + r - 1
                K = int(H[i]) - r + 1
                types.append(P + (Q << 8) + (K << 16))
                b = int(suffix[i]) >> r - 1 & 1
                need(b == z[i] & 1, 'actual native second bit')
                if b:
                    cc[i] = 3 * cc[i] + (1 << aa[i])
                    tt[i] += 1
                    w[i] += 1
                aa[i] += 1
                z[i] = (3 * z[i] + 1) // 2 if b else z[i] // 2
                need(z[i] << aa[i] == 3 ** tt[i] * int(x[i]) + cc[i], 'original full carry at every reveal')
                cur = carried(moment(P + b, Q + 1, K - 1, bins), cc[i], tt[i], aa[i])
                lo = cur[0] - prev[i][1]
                hi = cur[1] - prev[i][0]
                need(b == 1 and lo > 0 or (b == 0 and hi < 0), 'certified carried increment sign')
                ds.append(hi)
                err += hi - lo
                prev[i] = cur
            errors.append(err)
            f.write(' '.join(map(str, ds)) + '\n')
            f.write(' '.join(map(str, types)) + '\n')
            print(f'carry capacities h={h} r={r}', flush=True)
    subprocess.run([str(OUT / 'flow_certificate'), str(inp), str(res), '1'], check=True)
    rows = json.loads(res.read_text())
    allow = 18002 * F(1 << h - 1) * lam[0] ** (2 * h)
    allow_hi = 18002 * F(1 << h - 1) * lam[1] ** (2 * h)
    split = [sum((z['split'][j] for z in rows)) for j in range(4)]
    opt = sum((z['optimal_residual'] for z in rows))
    error = sum(errors)
    need(F(split[0], OUT_SCALE) < F(1, 20) * allow, 'one carried simultaneous pass fits below 1/20 allowance at h20')
    out = {'h': h, 'N': n, 'families': [int(np.sum(t == k)), int(np.sum(t == k + 1))], 'scale': OUT_SCALE, 'root_scale': ROOT_SCALE, 'rounding_error_upper_units': error, 'optimal_ratio_interval': [float(F(max(0, opt - error), OUT_SCALE) / allow_hi), float(F(opt, OUT_SCALE) / allow)], 'split_upper_units': split, 'split_ratio_upper': [float(F(z, OUT_SCALE) / allow) for z in split], 'standing': 'exact finite full-carry certificate with original source retained'}
    (OUT / f'carried_summary_h{h}.json').write_text(json.dumps(out, indent=2))
    print(json.dumps(out), flush=True)
if __name__ == '__main__':
    for arg in sys.argv[1:]:
        run(int(arg))
