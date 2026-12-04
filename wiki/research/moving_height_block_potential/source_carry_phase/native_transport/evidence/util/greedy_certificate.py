"""Exact integer-capacity native source-word transport certificate.

Fresh native input generation; p=33/32 capacities enclosed by rationals,
rounded outward at 2^32. Matches cancel only actual positive/negative
increments from the unchanged admitted population. No cached pass is read.
"""
from pathlib import Path
import json, sys, subprocess
from fractions import Fraction as F
import numpy as np
from common import OUT, capacities, SCALE, lam, need, raw_block, EPS
from graph import edges

def verify(h, sgn=1):
    path = OUT / f'exact_native_h{h}_s{sgn}.tsv'
    subprocess.run([str(OUT / 'native_transport'), str(h), str(sgn), str(path)], check=True)
    data = np.loadtxt(path, dtype=np.int64, ndmin=2)
    x, word, y, k, t, A, H, C, suffix = data.T
    need(len(np.unique(word)) == len(word), 'distinct native parity words')
    checks = sorted(set([0, len(x) - 1] + [j * len(x) // 97 for j in range(97)]))
    for j in checks:
        xx = int(x[j])
        hh = int(H[j])
        yy, tt, aa, last = raw_block(xx, h, 3, sgn)
        need((yy, tt, aa, tt - int(last == h)) == (int(y[j]), int(t[j]), int(A[j]), int(k[j])), 'Python first native boundary')
        need(int(C[j]) == sgn * ((yy << aa) - 3 ** tt * xx), 'Python full affine carry')
        n = xx
        ww = 0
        for r in range(h):
            b = n & 1
            ww |= b << r
            n = (3 * n + sgn) // 2 if b else n // 2
        need(ww == int(word[j]), 'Python full first word')
        n = (3 * yy + sgn) // 2
        ww = 0
        for r in range(hh):
            b = n & 1
            ww |= b << r
            n = (3 * n + sgn) // 2 if b else n // 2
        need(ww == int(suffix[j]), 'Python actual second word')
    graphs = {mode: edges(word, h, mode) for mode in ('swap', 'all_swap')}
    bins = {}
    count = np.zeros(len(x), dtype=np.int64)
    total = {m: 0 for m in graphs}
    rows = []
    total_native_lower = F(0)
    total_native_upper = F(0)
    worst_isolated = []
    for depth in range(1, int(H.max()) + 1):
        active = H >= depth
        bit = suffix >> depth - 1 & 1
        P = t + count
        Q = A + depth - 1
        K = H - depth + 1
        keys = P + (Q << 8) + (K << 16)
        lo = np.zeros(len(x), dtype=np.int64)
        hi = lo.copy()
        for key in np.unique(keys[active]):
            key = int(key)
            p = key & 255
            q = key >> 8 & 255
            kk = key >> 16 & 255
            triple = (p, q, kk)
            if triple not in bins:
                bins[triple] = capacities(*triple)
            mask = active & (keys == key)
            lo[mask], hi[mask] = bins[triple]
        count += np.where(active, bit, 0)
        demand = np.where(active & (bit == 1), hi, 0)
        supply = np.where(active & (bit == 0), lo, 0)
        need(int(demand.sum()) < 1 << 62 and int(supply.sum()) < 1 << 62, 'total capacity int64 bound')
        orig = demand - supply
        row = {'depth': depth, 'demand_upper_units': int(demand.sum()), 'supply_lower_units': int(supply.sum())}
        native_lo = int(np.where(active & (bit == 1), lo, 0).sum()) - int(np.where(active & (bit == 0), hi, 0).sum())
        native_hi = int(orig.sum())
        total_native_lower += F(max(0, native_lo), SCALE)
        total_native_upper += F(max(0, native_hi), SCALE)
        for mode, graph in graphs.items():
            rem = orig.copy()
            transport = 0
            covered = np.zeros(len(x), dtype=bool)
            for left, right in graph:
                opposite = (orig[left] > 0) & (orig[right] < 0) | (orig[left] < 0) & (orig[right] > 0)
                covered[left[opposite]] = True
                covered[right[opposite]] = True
                good = (rem[left] > 0) & (rem[right] < 0)
                ll = left[good]
                rr = right[good]
                flow = np.minimum(rem[ll], -rem[rr])
                transport += int(flow.sum())
                rem[ll] -= flow
                rem[rr] += flow
                good = (rem[left] < 0) & (rem[right] > 0)
                ll = left[good]
                rr = right[good]
                flow = np.minimum(-rem[ll], rem[rr])
                transport += int(flow.sum())
                rem[ll] += flow
                rem[rr] -= flow
            remaining = int(np.maximum(rem, 0).sum())
            negative_left = int(np.maximum(-rem, 0).sum())
            need(remaining + transport == row['demand_upper_units'], 'positive flow conservation')
            need(negative_left + transport == row['supply_lower_units'], 'negative flow conservation')
            need(remaining >= max(0, native_hi), 'flow dominates the signed sum')
            total[mode] += remaining
            row[mode] = {'transport_units': transport, 'remaining_upper_units': remaining, 'isolated_demand_upper_units': int(demand[(orig > 0) & ~covered].sum())}
            if mode == 'all_swap':
                candidates = np.flatnonzero((orig > 0) & ~covered)
                if len(candidates):
                    top = int(candidates[np.argmax(demand[candidates])])
                    worst_isolated.append({'x': int(x[top]), 'r': depth, 'word': int(word[top]), 'demand_upper_units': int(demand[top]), 'degree': sum((int(np.any(l == top)) + int(np.any(r == top)) for l, r in graph))})
        rows.append(row)
    base_lo = F(1 << h - 1) * lam[0] ** (2 * h) / 2
    base_hi = F(1 << h - 1) * lam[1] ** (2 * h) / 2
    ratios = {mode: F(v, SCALE) / base_lo for mode, v in total.items()}
    need(ratios['all_swap'] < F(3, 10), 'all-swap transport costs less than 3/10 of OH_p allowance at tested height')
    need(F(total['swap'], SCALE) > base_hi, 'the particular adjacent-swap integer certificate exceeds its allowance')
    out = {'h': h, 'sign': sgn, 'N': len(x), 'family_counts': [int(np.sum(t == k)), int(np.sum(t == k + 1))], 'scale': SCALE, 'capacities': len(bins), 'python_replay_count': len(checks), 'total_remaining_upper_units': total, 'ratio_upper': {m: float(v) for m, v in ratios.items()}, 'exact_ratio_upper': {m: str(v) for m, v in ratios.items()}, 'actual_debt_ratio': [float(total_native_lower / base_hi), float(total_native_upper / base_lo)], 'all_swap_isolated_examples': sorted(worst_isolated, key=lambda z: -z['demand_upper_units'])[:8], 'rows': rows, 'standing': 'exact finite author certificate, not an all-height transport theorem'}
    (OUT / f'exact_transport_h{h}_s{sgn}.json').write_text(json.dumps(out, indent=2))
    print(json.dumps({k: v for k, v in out.items() if k not in ['rows', 'exact_ratio_upper']}), flush=True)
if __name__ == '__main__':
    for arg in sys.argv[1:] or ['20', '22']:
        verify(int(arg))
