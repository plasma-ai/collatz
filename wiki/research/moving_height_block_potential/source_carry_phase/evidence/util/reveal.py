'Native HIGH residual as reveal-depth signed increments (diagnostic floats).'
from pathlib import Path
from require import require
OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(exist_ok=True)

from collections import defaultdict
from functools import lru_cache
from math import comb, sqrt, fsum
from pathlib import Path
import json
import sys
EPS = 1 << 44

def raw_block(x, clock, sign=1):
    y, t, A, last = (x, 0, 0, 0)
    while A <= clock:
        m = 3 * y + sign
        a = (m & -m).bit_length() - 1
        last = A
        y = m >> a
        t += 1
        A += a
    return (y, t, A, last)

@lru_cache(None)
def maxD(t, A, u):
    q = (EPS + 1) ** 2 * 3 ** (t + u) // (EPS ** 2 * (1 << A))
    return q.bit_length() - 1

def tail_mean(u, D0, Dmax):
    rmax = Dmax - D0
    if rmax < 0:
        return 0.0
    rat = 2 ** (-1.5)
    return sqrt(3.0 ** u / 2.0 ** D0) * (1 - rat ** (rmax + 1)) / (2 * (1 - rat))

@lru_cache(None)
def conditional(t, A, H, m, u):
    rem = H + 1 - m
    return fsum((comb(rem, j) * 2.0 ** (-rem) * tail_mean(u + j, H + 1, maxD(t, A, u + j)) for j in range(rem + 1)))

def source_terms(x, sign=1):
    h = x.bit_length() - 1
    y, t, A, last = raw_block(x, h, sign)
    k = t - (last == h)
    if not (100 * k < 99 * h and (EPS + 1) * 3 ** (k + 1) > 1 << h + 45):
        return None
    if (EPS + 1) * 3 ** t < EPS * (1 << A):
        return None
    H = (3 ** t * x).bit_length() - 1 - A
    if H < h:
        return None
    w = sqrt(3.0 ** t / 2.0 ** A)
    prev = conditional(t, A, H, 1, 1)
    initial = w * prev
    vals = []
    n = (3 * y + sign) // 2
    u = 1
    for i in range(1, H + 1):
        odd = n & 1
        u += odd
        n = (3 * n + sign) // 2 if odd else n // 2
        now = conditional(t, A, H, i + 1, u)
        vals.append(w * (now - prev))
        prev = now
    r = 0
    dmax = maxD(t, A, u)
    while True:
        if n & 1:
            final = sqrt(3.0 ** u / 2.0 ** (H + 1 + r)) if H + 1 + r <= dmax else 0.0
            vals.append(w * (final - prev))
            break
        r += 1
        n //= 2
        now = tail_mean(u, H + 1 + r, dmax)
        vals.append(w * (now - prev))
        prev = now
    z, un, Dn, _ = raw_block(y, H, sign)
    require(u == un and Dn == H + 1 + r, 'u == un and Dn == H + 1 + r')
    direct = w * sqrt(3.0 ** un / 2.0 ** Dn) if Dn <= maxD(t, A, un) else 0.0
    require(abs(direct - initial - fsum(vals)) < 1e-09 * max(1, direct, initial), 'abs(direct - initial - fsum(vals)) < 1e-09 * max(1, direct, initial)')
    return (initial, direct, vals)

def population(h, xs=None, sign=1):
    if xs is None:
        xs = range((1 << h) + 1, 1 << h + 1, 2)
    initial, final = ([], [])
    increments = defaultdict(list)
    n = 0
    for x in xs:
        row = source_terms(x, sign)
        if row is None:
            continue
        n += 1
        ini, fin, ds = row
        initial.append(ini)
        final.append(fin)
        for i, d in enumerate(ds, 1):
            increments[i].append(d)
    deltas = {i: fsum(ds) for i, ds in increments.items()}
    totalI, totalF = (fsum(initial), fsum(final))
    positive = fsum((max(0, d) for d in deltas.values()))
    budget = 6 / 5 * 2 ** (h - 1) * (29 / 30) ** (2 * h)
    out = dict(h=h, sign=sign, n=n, reference=totalI, native=totalF, residual=totalF - totalI, increments=deltas, positive_variation=positive, HIGH_budget=budget, positive_over_budget=positive / budget, telescoping_error=totalF - totalI - fsum(deltas.values()))
    print(h, sign, n, 'Qhat', totalF, 'Lhat', totalI, 'positive/HIGH', positive / budget, 'residual/HIGH', (totalF - totalI) / budget, flush=True)
    return out
if __name__ == '__main__':
    out = {'complete_heights': [], 'local_cells': []}
    for h in (4, 5, 6, 7, 8, 10, 12, 14, 16, 18, 20):
        out['complete_heights'].append(population(h))
        Path(sys.argv[1]).write_text(json.dumps(out, indent=2))
    for h, m, r in ((75, 73, 3558041424740990114919), (90, 88, 8261535110399321114279479)):
        xs = [r + (1 << m) * q for q in range(4, 8)]
        for sign in (1, -1):
            vals = xs if sign == 1 else [3 * (1 << h) - x for x in xs]
            rec = population(h, vals, sign)
            rec['xs'] = [str(x) for x in vals]
            out['local_cells'].append(rec)
    Path(sys.argv[1]).write_text(json.dumps(out, indent=2))
