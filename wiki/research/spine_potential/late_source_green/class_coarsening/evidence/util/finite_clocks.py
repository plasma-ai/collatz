"""Finite-clock falsification of original/repaired class coarsening.

Diagnostic floats only. Exact integer paths, residue masks and endpoints.
All nonempty M classes are included for the stated source bands. This does
not prove the universal supplier. All horizons retain the cycle future.
"""
import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent.parent/'output'
HERE.mkdir(exist_ok=True)
a = 2.0 ** -.25
b = 1.5 ** .25
r = a / 2
starts = np.arange(512, 2049, dtype=np.int64)
levels = range(1, 13)
LIM = 270000
ys = np.arange(1, LIM + 1, dtype=np.int64)
cur = ys.copy()
weight = np.ones(LIM)
H = np.zeros(LIM)
odd = ys % 2 == 1

def ceildiv(x, d):
    return -((-x) // d)

params = []
for M in levels:
    c3, c2 = 3 ** M, 2 ** M
    residue = (c3 * (1 if M % 2 else 3) - 1) // 2
    lo = ceildiv(c3 * (starts + 1) - c2, 2 * c2)
    hi = ceildiv(c3 * (2 * starts + 1) - c2, 2 * c2)
    lo2 = ceildiv(c3 * starts - c2, 2 * c2)
    hi2 = ceildiv(c3 * starts, c2)
    hi_img2 = ceildiv(2 * c3 * starts - c2, 2 * c2)
    params.append((M, c3, residue, lo, hi, lo2, hi2, hi_img2))

worst = {kind: {'sum': 0} for kind in ('original', 'enlarged')}
samples = []
decompositions = []
for clock in range(1, 401):
    H += weight
    po = np.concatenate(([0.], np.cumsum(np.where(odd, H, 0.))))
    co = np.concatenate(([0], np.cumsum(odd)))
    totals = {kind: np.zeros(starts.size) for kind in worst}
    components = {kind: [] for kind in worst}
    for M, c3, residue, lo, hi, lo2, hi2, hi_img2 in params:
        mask = ys % (2 * c3) == residue
        pc = np.concatenate(([0.], np.cumsum(np.where(mask, H, 0.))))
        num = pc[hi - 1] - pc[lo - 1]
        den = (po[hi - 1] - po[lo - 1]) / (co[hi - 1] - co[lo - 1])
        rho = num / (starts / 2. ** (M + 2) * den)
        term = (b / 2) ** M * rho
        totals['original'] += term
        components['original'].append(term)
        num2 = pc[hi_img2 - 1] - pc[lo2 - 1]
        den2 = po[hi2 - 1] - po[lo2 - 1]
        xi = c3 * num2 / den2
        term2 = (b / 2) ** M * (1 + (2 / 3) ** M / starts) * xi
        totals['enlarged'] += term2
        components['enlarged'].append(term2)
    for kind, total in totals.items():
        j = int(np.argmax(total))
        if total[j] > worst[kind]['sum']:
            worst[kind] = {'sum': float(total[j]), 'clock': clock,
                           'start': int(starts[j]),
                           'terms': [float(c[j]) for c in components[kind]]}
    if clock in (1, 10, 20, 40, 80, 160, 400):
        row = {'clock': clock, 'max_original': float(totals['original'].max()),
               'max_enlarged': float(totals['enlarged'].max())}
        samples.append(row)
        print(row, flush=True)
    if clock in (20, 80, 400):
        for N in (615, 1024, 2048):
            j = N - 512
            result = {'N': N, 'clock': clock, 'S': 0., 'active_baseline': 0.,
                      'capped_deviation': 0., 'heavy_deviation': 0.,
                      'heavy_positive_upper': 0.}
            for M, c3, residue, lo, hi, lo2, hi2, hi_img2 in params:
                pool = odd & (ys >= lo2[j]) & (ys < hi2[j])
                selected = (ys % (2*c3) == residue) & (ys >= lo2[j]) & (ys < hi_img2[j])
                if not selected.any(): continue
                den = H[pool].sum()
                cap = 5 * H[pool].mean()
                hw = np.maximum(H-cap, 0)
                cw = np.minimum(H, cap)
                w = (b/2)**M * (1+(2/3)**M/N)
                result['S'] += w*c3*H[selected].sum()/den
                result['active_baseline'] += w
                result['capped_deviation'] += w*(c3*cw[selected].sum()-cw[pool].sum())/den
                result['heavy_deviation'] += w*(c3*hw[selected].sum()-hw[pool].sum())/den
                result['heavy_positive_upper'] += w*(c3-1)*hw[selected].sum()/den
            if abs(result['S']-result['active_baseline']-result['capped_deviation']-result['heavy_deviation']) >= 1e-10: raise ArithmeticError('floating decomposition failed')
            decompositions.append(result)
    if int(cur.max()) >= (2 ** 63 - 2) // 3: raise ArithmeticError('integer path overflow')
    parity = cur % 2 == 1
    weight *= np.where(parity, b, a)
    cur = np.where(parity, (3 * cur + 1) // 2, cur // 2)

data = {'threshold_original': (1 - r) / r,
        'threshold_enlarged': 1 / (r * (1 + 1 / 512)) - 1,
        'M_max': 12, 'start_min': 512, 'start_max': 2048,
        'clock_max': 400, 'worst': worst, 'samples': samples,
        'capped_decompositions': decompositions}
(HERE / 'finite_clocks.json').write_text(json.dumps(data, indent=2) + '\n')
print(json.dumps(data, indent=2))
