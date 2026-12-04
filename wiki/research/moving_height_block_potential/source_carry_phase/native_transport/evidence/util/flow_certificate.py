"""Fresh native enumeration and rational-outward capacity certificates.
Uses uint64 flow, checks a matching mincut, and records simultaneous splits.
"""
from pathlib import Path
from fractions import Fraction as F
import sys, json, subprocess
import numpy as np
from common import OUT, capacities, SCALE, lam, need
from graph import edges

def run(h):
    path = OUT / f'native_h{h}.tsv'
    subprocess.run([str(OUT / 'native_transport'), str(h), '1', str(path)], check=True)
    x, word, y, k, t, A, H, C, suffix = np.loadtxt(path, dtype=np.int64, ndmin=2).T
    graph = edges(word, h, 'all_swap')
    count = np.zeros(len(x), dtype=np.int64)
    bins = {}
    inp = OUT / f'flow_h{h}.txt'
    res = OUT / f'flow_h{h}.json'
    rounding_error = 0
    with inp.open('w') as f:
        f.write(f'{len(x)} {int(H.max())} {sum((len(l) for l, r in graph))}\n')
        f.write(' '.join(map(str, x)) + '\n')
        for l, rr in graph:
            xor = word[l] ^ word[rr]
            for u, v, z in zip(l, rr, xor):
                z = int(z)
                low = z & -z
                adj = z == 3 * low
                f.write(f'{u} {v} {int(adj)}\n')
        for r in range(1, int(H.max()) + 1):
            live = H >= r
            b = suffix >> r - 1 & 1
            P = t + count
            Q = A + r - 1
            K = H - r + 1
            tp = P + (Q << 8) + (K << 16)
            d = np.zeros(len(x), dtype=np.int64)
            for key in np.unique(tp[live]):
                key = int(key)
                tr = (key & 255, key >> 8 & 255, key >> 16 & 255)
                if tr not in bins:
                    bins[tr] = capacities(*tr)
                lo, hi = bins[tr]
                mask = live & (tp == key)
                d[mask] = np.where(b[mask] == 1, hi, -lo)
                rounding_error += int(mask.sum()) * (hi - lo)
            count += np.where(live, b, 0)
            f.write(' '.join(map(str, d)) + '\n')
            f.write(' '.join(map(str, tp)) + '\n')
    subprocess.run([str(OUT / 'flow_certificate'), str(inp), str(res)], check=True)
    rows = json.loads(res.read_text())
    allow = F(1 << h - 2) * lam[0] ** (2 * h)
    allow_hi = F(1 << h - 2) * lam[1] ** (2 * h)
    report = {}
    for mode, label in enumerate(('all_swap', 'adjacent', 'equal_type')):
        rr = [z for z in rows if z['mode'] == mode]
        optimum = sum((z['optimal_residual'] for z in rr))
        isolated = sum((z['isolated'] for z in rr))
        split = [sum((z['split'][j] for z in rr)) for j in range(4)]
        ratio = lambda z: float(F(z, SCALE) / allow)
        lower = lambda z: float(F(max(0, z - rounding_error), SCALE) / allow_hi)
        report[label] = {'optimal_upper_units': optimum, 'isolated_upper_units': isolated, 'optimal_ratio_upper': ratio(optimum), 'isolated_ratio_upper': ratio(isolated), 'optimal_ratio_lower': lower(optimum), 'isolated_ratio_lower': lower(isolated), 'split_upper_units': split, 'split_ratio_upper': [ratio(z) for z in split]}
        if label == 'equal_type':
            need(F(isolated - rounding_error, SCALE) > allow_hi, 'true isolated equal-type deficit exceeds the allowance')
        if label == 'adjacent' and h == 16:
            need(F(optimum - rounding_error, SCALE) > allow_hi, 'true optimal adjacent deficit at h16 exceeds the allowance')
        if label == 'all_swap':
            need(F(split[0], SCALE) < F(41, 100) * allow, 'one simultaneous pass fits below 0.41 allowance')
    out = {'h': h, 'N': len(x), 'families': [int(np.sum(t == k)), int(np.sum(t == k + 1))], 'scale': SCALE, 'rounding_error_upper_units': rounding_error, 'modes': report, 'standing': 'exact finite rational-outward flow and mincut intervals; no all-height claim'}
    (OUT / f'flow_summary_h{h}.json').write_text(json.dumps(out, indent=2))
    print(json.dumps(out), flush=True)
if __name__ == '__main__':
    for arg in sys.argv[1:]:
        run(int(arg))
