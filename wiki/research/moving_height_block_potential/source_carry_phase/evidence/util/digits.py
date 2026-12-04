'Mixed-radix first test and exact source-extension recursion.'
from pathlib import Path
from require import require
OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(exist_ok=True)

from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
from spectral import source_data
from reference_checks import native_block, step

def mu(h, sign=1):
    ans = {}
    for s in range(1, 1 << h, 2):
        n, k = (s, 0)
        for i in range(h):
            k += n & 1
            n = step(n, 3, sign)
        ans.setdefault(k, Counter())[n] += 1
    return ans

def even(r, k):
    return (r + (r & 1) * 3 ** k) // 2

def odd(r, k, sign):
    return (3 * (r + (1 - (r & 1)) * 3 ** k) + sign) // 2

def f2(h, k, r):
    P = 3 ** k
    z = P + r
    e = z & 1
    m = 3 * z + 1 if e else z
    v = (m & -m).bit_length() - 1
    y = m >> v
    if y * P < (1 << h) * z:
        return F(0)
    _, u, D, _, _ = native_block(y)
    return F(3 ** (k + e + u), 1 << h + v + D)
checks = []
failures = []
for sign in (1, -1):
    for h in range(1, 11):
        a = mu(h, sign)
        b = mu(h + 1, sign)
        pred = {}
        for k, counts in a.items():
            for r, n in counts.items():
                pred.setdefault(k, Counter())[even(r, k)] += n
                pred.setdefault(k + 1, Counter())[odd(r, k, sign)] += n
        require(pred == b, 'pred == b')
        checks.append([h, sign])
        if sign == 1 and h >= 3:
            for k, counts in a.items():
                vals = []
                for r in counts:
                    old = f2(h, k, r)
                    if old:
                        vals.append((r, str(f2(h + 1, k, even(r, k)) / old)))
                if len(set((z[1] for z in vals))) > 1:
                    failures.append({'h': h, 'k': k, 'unequal_even_branch_ratios': vals[:12]})
out = {'extension_checks': checks, 'scalar_closure_failures': failures[:5], 'digits': []}
h, k = (20, 13)
x, r, ks = source_data(h, 1)
rr = r[ks == k]
P = 3 ** k
N = len(rr)
hist = np.bincount(rr, minlength=P).astype(float)
pos = np.arange(P, dtype=np.int64)
cid = pos * 16 // P * 27 + pos % 27
mass = np.bincount(cid, weights=hist, minlength=16 * 27)
sizes = np.bincount(cid, minlength=16 * 27)
ref = mass[cid] / sizes[cid]
for m in (4, 6, 8, 10, 12, 14, 16, 18, 20):
    M = 1 << m
    raw = np.bincount(rr % M, minlength=M).astype(float)
    corr = np.bincount(pos % M, weights=ref, minlength=M)
    a = np.abs(np.fft.fft(raw)) / N
    b = np.abs(np.fft.fft(raw - corr)) / N
    ia = 1 + 2 * int(np.argmax(a[1::2]))
    ib = 1 + 2 * int(np.argmax(b[1::2]))
    out['digits'].append({'h': h, 'k': k, 'm': m, 'raw_max_primitive': float(a[ia]), 'raw_frequency': ia, 'matched_residual_max_primitive': float(b[ib]), 'residual_frequency': ib, 'sqrt_inverse': N ** (-0.5)})
(OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(out, indent=2))
print('PASS exact extension recurrence; scalar phase-free closure fails')
print(out['scalar_closure_failures'][:1])
print(out['digits'])

require([f2(7,5,even(r,5))/f2(6,5,r) for r in (107,152,182)] == [0,3,0], 'exact scalar closure failure')
