"""Independent direct checks of the common inventory's original core split."""
from util.require import require
from math import isqrt
from pathlib import Path
import json
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
EPS = 1 << 44

def B(x, h):
    n = x
    t = A = C = 0
    while A <= h:
        z = 3 * n + 1
        v = (z & -z).bit_length() - 1
        n = z >> v
        C = 3 * C + (1 << A)
        A += v
        t += 1
        require((1 << A) * n == 3 ** t * x + C, 'core_checks.py:16 (1 << A) * n == 3 ** t * x + C')
    return (n, t, A, C)
rows = []
for row in json.loads((OUT / 'common_intervals.json').read_text()):
    h = row['h']
    P = row['scale_bits']
    lo = hi = 0
    xs = []
    for x in range((1 << h) + 1, 1 << h + 1, 2):
        n = x
        k = 0
        for _ in range(h):
            k += n & 1
            n = (3 * n + 1) // 2 if n & 1 else n // 2
        if not (100 * k < 99 * h and (EPS + 1) * 3 ** (k + 1) > 1 << h + 45):
            continue
        y, t, A, C = B(x, h)
        if 3 ** t * (EPS + 1) < (1 << A) * EPS:
            continue
        H0 = (3 ** t * x).bit_length() - 1 - A
        if H0 < h:
            continue
        z, u, D, E = B(y, H0)
        if 3 ** (t + u) * (EPS + 1) ** 2 < (1 << A + D) * EPS ** 2:
            continue
        r = isqrt((3 ** (t + u) << 2 * P) // (1 << A + D))
        lo += r
        hi += r + 1
        xs.append(x)
    require(str(lo) == row['core_Q_lo_scaled'] and str(hi) == row['core_Q_hi_scaled'], "core_checks.py:35 str(lo) == row['core_Q_lo_scaled'] and str(hi) == row['core_Q_hi_scaled']")
    require(row['core_high_residual_budget_passes'], "core_checks.py:36 row['core_high_residual_budget_passes']")
    r = {'h': h, 'exact_core_originals': xs, 'native_core_enclosures_match': True, 'core_Q_approx': lo / (1 << P), 'core_L_approx': int(row['core_projection_lo_scaled']) / (1 << P), 'core_R_approx': int(row['core_high_residual_lo_scaled']) / (1 << P), 'core_HIGH_budget_test': True}
    rows.append(r)
    print(r, flush=True)
(OUT / 'core_checks.json').write_text(json.dumps(rows, indent=2) + '\n')
print('PASS original core split', flush=True)
