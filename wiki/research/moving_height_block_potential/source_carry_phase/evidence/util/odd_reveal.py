'Unguarded proper-prefix martingale; keeps original first-core sources.'
from pathlib import Path
from require import require
OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(exist_ok=True)

from collections import defaultdict
from math import sqrt, fsum
from pathlib import Path
import json
import random
from reveal import EPS, raw_block
LAM = (1 + sqrt(3)) / (2 * sqrt(2))
A0 = sqrt(3) / (2 * sqrt(2) - 1)
DELTA = 2 - sqrt(3)
C0 = 1 / (2 * (1 - 2 ** (-1.5)))

def test(h, xs=None, sign=1, scale=1):
    if xs is None:
        xs = range((1 << h) + 1, 1 << h + 1, 2)
    ds = defaultdict(list)
    initials = []
    lasts = []
    native = []
    admitted = 0
    for x in xs:
        y, t, A, last = raw_block(x, h, sign)
        k = t - (last == h)
        if not (100 * k < 99 * h and (EPS + 1) * 3 ** (k + 1) > 1 << h + 45):
            continue
        if (EPS + 1) * 3 ** t < EPS * (1 << A):
            continue
        H = (3 ** t * x).bit_length() - 1 - A
        if H < h:
            continue
        admitted += 1
        prev = sqrt(3.0 ** t / 2.0 ** A) * A0 * LAM ** H
        initials.append(prev)
        n = (3 * y + sign) // 2
        u = 1
        for r in range(1, H + 1):
            bit = n & 1
            d = prev * DELTA * (2 * bit - 1)
            ds[r].append(d)
            prev += d
            u += bit
            n = (3 * n + sign) // 2 if bit else n // 2
        lasts.append(prev)
        z, un, D, _ = raw_block(y, H, sign)
        require(u == un, 'u == un')
        q = sqrt(3.0 ** (t + u) / 2.0 ** (A + D))
        require(q <= prev / C0 * (1 + 1e-12), 'q <= prev / C0 * (1 + 1e-12)')
        native.append(q)
    vals = {r: fsum(v) * scale for r, v in ds.items()}
    positive = fsum((max(0, v) for v in vals.values()))
    den = 2 ** (h - 1) * (29 / 30) ** (2 * h)
    out = dict(h=h, sign=sign, admitted=admitted, scale=scale, initial=fsum(initials) * scale, preterminal=fsum(lasts) * scale, unguarded_native=fsum(native) * scale, increments=vals, positive=positive, positive_over_half_budget=2 * positive / den)
    require(abs(out['preterminal'] - out['initial'] - fsum(vals.values())) < 1e-09 * max(1, out['initial']), "abs(out['preterminal'] - out['initial'] - fsum(vals.values())) < 1e-09 * max(1, out['initial'])")
    print(h, sign, admitted, 'positive/half-budget', out['positive_over_half_budget'], flush=True)
    return out
if __name__ == '__main__':
    out = {'complete': [], 'local': [], 'sample': []}
    for h in (4, 6, 8, 10, 12, 14, 16, 18, 20):
        out['complete'].append(test(h))
    for h, m, r in ((75, 73, 3558041424740990114919), (90, 88, 8261535110399321114279479)):
        xs = [r + (1 << m) * q for q in range(4, 8)]
        for sign in (1, -1):
            out['local'].append(test(h, xs if sign == 1 else [3 * (1 << h) - x for x in xs], sign))
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(out, indent=2))
