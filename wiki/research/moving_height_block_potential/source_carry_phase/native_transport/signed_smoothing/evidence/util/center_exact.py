"""Exact outward capacities and center smoothing; no all-height estimate."""
from pathlib import Path
from fractions import Fraction as F
from math import comb
import os, sys, json
import numpy as np
from shared import OUT, need
from common import capacities, SCALE, lam, raw_block
from local_transport import native
from carried_certificate import moment, carried, OUT_SCALE

def run(h, rounds=4):
    size = 1 << h - 1
    sources = [z for x in range((1 << h) + 1, 1 << h + 1, 2) if (z := native(x, h))]
    R = max((z['H'] for z in sources))
    arr = np.zeros((size, 2 * R), dtype=np.int64)
    counts = np.array([u.bit_count() for u in range(size)])
    degrees = counts * (h - 1 - counts)
    p_err = y_err = 0
    bins = {}
    families = [0, 0]
    for z in sources:
        x = z['x']
        t = z['t']
        A = z['A']
        H = z['H']
        u = z['word'] >> 1
        families[t - z['k']] += 1
        y, tt, aa, last = raw_block(x, h, 3, 1)
        need((tt, aa) == (t, A), 'exact obligation: (tt, aa) == (t, A)')
        C = (y << A) - 3 ** t * x
        cc = 3 * C + (1 << A)
        TT = t + 1
        AA = A + 1
        v = (3 * y + 1) // 2
        prev = carried(moment(t, A, H, bins), cc, TT, AA)
        for r in range(1, H + 1):
            b = z['bits'][r - 1]
            w = z['w'][r - 1]
            need(b == v & 1, 'exact obligation: b == v & 1')
            P, Q, K = (t + w, A + r - 1, H - r + 1)
            low, high = capacities(P, Q, K)
            arr[u, r - 1] = high if b else -low
            p_err += high - low
            if b:
                cc = 3 * cc + (1 << AA)
                TT += 1
            AA += 1
            v = (3 * v + 1) // 2 if b else v // 2
            need(v << AA == 3 ** TT * x + cc, 'exact obligation: v << AA == 3 ** TT * x + cc')
            cur = carried(moment(P + b, Q + 1, K - 1, bins), cc, TT, AA)
            lo, hi = (cur[0] - prev[1], cur[1] - prev[0])
            need(lo > 0 if b else hi < 0, 'exact obligation: lo > 0 if b else hi < 0')
            arr[u, R + r - 1] = hi
            y_err += hi - lo
            prev = cur
    indices = np.arange(size, dtype=np.int64)
    pairs = []
    for i in range(h - 1):
        for j in range(i + 1, h - 1):
            left = indices[indices >> i & 1 == 0]
            left = left[left >> j & 1 == 1]
            right = left ^ 1 << i ^ 1 << j
            pairs.append((left, right))
    scales = (SCALE, OUT_SCALE)
    allows = (F(1 << h - 2) * lam[0] ** (2 * h), 18002 * F(1 << h - 1) * lam[0] ** (2 * h))
    original = np.array(arr, copy=True)
    rows = []
    for step in range(rounds + 1):
        costs = []
        for mode in range(2):
            total = F(0)
            for k in range(h):
                group = arr[counts == k, mode * R:(mode + 1) * R]
                d = k * (h - 1 - k)
                den = (d or 1) ** step
                num = sum((int(v) for v in group.ravel() if v > 0))
                total += F(num, den * scales[mode])
                for r in range(R):
                    need(sum(map(int, group[:, r])) == sum(map(int, original[counts == k, mode * R + r])) * den, 'exact obligation: sum(map(int, group[:, r])) == sum(map(int, original[counts == k, mode * R + r])) * den')
            costs.append(total)
        if rows:
            need(all((costs[a] <= F(rows[-1]['costs'][a]) for a in range(2))), "exact obligation: all((costs[a] <= F(rows[-1]['costs'][a]) for a in range(2)))")
        if step:
            need(all((costs[a] < allows[a] for a in range(2))), 'exact obligation: all((costs[a] < allows[a] for a in range(2)))')
        row = dict(step=step, costs=[str(c) for c in costs], ratios_upper=[float(costs[a] / allows[a]) for a in range(2)])
        rows.append(row)
        print('h', h, 'step', step, 'certified upper ratios', row['ratios_upper'], flush=True)
        if step == rounds:
            break
        need(int(np.max(np.abs(arr))) * int(max(degrees)) < 2 ** 63, 'exact obligation: int(np.max(np.abs(arr))) * int(max(degrees)) < 2 ** 63')
        nxt = np.zeros_like(arr)
        for l, r in pairs:
            nxt[l] += arr[r]
            nxt[r] += arr[l]
        nxt[degrees == 0] = arr[degrees == 0]
        arr = nxt
    report = dict(h=h, N=len(sources), families=families, Rmax=R, scales=scales, capacity_error_units=[p_err, y_err], rows=rows, standing='Exact finite outward certificate for both original-source modes. No unbounded estimate.')
    (OUT / f'center_exact_h{h}.json').write_text(json.dumps(report, indent=2))
if __name__ == '__main__':
    for h in map(int, sys.argv[1:] or ['12']):
        run(h)
