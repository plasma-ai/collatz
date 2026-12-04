"""Diagnostic Feynman--Kac particle calculation for a defined independent law.

No native integer assertion. At log2 endpoint h+eta+s, draw t-1~Bin(H,1/2)
and o~Geom(1/2) on nonnegative integers, H=floor(h+eta+s), then
s'=s+t log2(3)-H-1-o. Kill if s'<0. Keep eta from the original source.
Importance proposal changes only binomial p to 1/log2(3). Resampling keeps
the original eta and cumulative surplus together. All numbers are floats.
"""
import json
import math
import sys
from pathlib import Path
import numpy as np
L = math.log2(3)
P = 1 / L
THETA = math.log2(P / (1 - P))
CU = math.log2(2 * (1 - P))
CV = THETA / L
RATE = CU + CV

def sample(h, size, rounds, seed):
    rng = np.random.default_rng(seed)
    eta = np.log2(1 + rng.random(size))
    s = np.zeros(size)
    logz = 0.0
    out = []
    for j in range(1, rounds + 1):
        H = np.floor(h + eta + s).astype(np.int64)
        k = rng.binomial(H, P)
        o = rng.geometric(0.5, size) - 1
        sn = s + (k + 1) * L - H - 1 - o
        logw = -CU * H - THETA * k
        live = sn >= 0
        center = float(np.max(logw[live]))
        w = np.where(live, np.exp2(logw - center), 0)
        sw = float(w.sum())
        logz += math.log2(sw / size) + center
        mean_half = float(np.sum(w * np.exp2(sn / 2)) / sw)
        ess = sw * sw / float(np.sum(w * w))
        out.append({'j': j, 'log2_probability': logz, 'log2_expected_N': h - 1 + logz, 'log2_expected_W': h - 1 + logz + math.log2(mean_half), 'ess': ess})
        cdf = np.cumsum(w / sw)
        cdf[-1] = 1
        indexes = np.searchsorted(cdf, (rng.random() + np.arange(size)) / size)
        eta, s = (eta[indexes], sn[indexes])
    return out

def run():
    size, reps = map(int, sys.argv[1:3])
    heights = list(map(int, sys.argv[3].split(',')))
    result = {'model_only': True, 'size': size, 'reps': reps, 'I': RATE, 'p': P, 'rows': []}
    for h in heights:
        runs = [sample(h, size, 32, 290010 + h * 100 + r) for r in range(reps)]
        row = {'h': h, 'runs': runs}
        result['rows'].append(row)
        for j in (1, 2, 8, 13, 14, 15, 16, 20, 21, 32):
            a = np.array([r[j - 1]['log2_expected_N'] for r in runs])
            print(h, j, 'log2 model E[N]', round(float(a.mean()), 4), 'rep sd', round(float(a.std()), 4), flush=True)
    Path(sys.argv[4]).write_text(json.dumps(result, indent=2))
if __name__ == '__main__':
    run()
