"""First test: pay mandatory comparator prefixes before upper-only support.

For remaining clock s>=L, H_s(z)>=H_L(z).  For s<L the original earlier
window must be checked.  The full residual upper capacities are retained.
Empirical ball and singleton prices are finite-instance inputs only.
"""
from __future__ import annotations

import csv
import json
from array import array
from collections import defaultdict
from math import floor, log
from pathlib import Path

from exact_box_obstruction import S, T, check, exact_rows, green

OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
a, b = (2 ** (-0.25), 1.5**0.25)
balls = {
    (int(r['K']), int(r['j'])): float(r['max_upper'])
    for r in csv.DictReader((OUT / 'balls.csv').open())
}
g = array('d')
with (OUT / 'green.bin').open('rb') as f:
    g.fromfile(f, 2 * (1 << 21))


def kind(x):
    if x % 4 == 0:
        return 'E0'
    if not x & 1:
        return 'E2'
    M = (x + 1 & -(x + 1)).bit_length() - 1
    return 'C' if 3**M * (x + 1 >> M) % 4 == 1 else 'R'


beta = {'E0': 70, 'E2': 95, 'C': 95, 'R': 129}


def keyprice(y, mode):
    if mode == 'actual':
        return (('atom', y), g[2 * y + 1] if y < 1 << 21 else green(y)[1] / S)
    if y <= 1024:
        return (('base', y), g[2 * y + 1] if y < 3 else 256.0)
    K = y.bit_length() - 1
    if mode == 'old' or K > 20:
        return (('class', K, kind(y)), beta[kind(y)] * (2**K + 1))
    j = floor(0.88 * K * log(2) / log(3))
    return (('ball', K, j, y % 3**j), balls[K, j])


def H(z, L):
    value = 0.0
    w = 1.0
    for _ in range(L):
        value += w
        w *= b if z & 1 else a
        z = T(z)
    return value


out = []
for h in (12, 20, 40, 64, 80, 88):
    data, exact = exact_rows(615, h)
    rows = {x: (z, pl / S, wl / S) for x, (z, pl, pu, wl, wu) in exact.items()}
    zs = set((row[0] for row in rows.values()))
    for L in (0, 4, 16, 64, 128):
        lower = {z: H(z, L) for z in zs}
        for mode in ('old', 'ball', 'actual'):
            total = 0
            pos = 0
            allowances = {}
            for M, (A, O, ql, qh) in data.items():
                q = float(qh)
                A0 = q * 3**M * sum((rows[x][1] for x in A))
                D0 = sum((rows[x][1] for x in O))
                n = defaultdict(float)
                d = defaultdict(float)
                for x in A:
                    n[rows[x][0]] += q * 3**M * rows[x][2]
                for x in O:
                    d[rows[x][0]] += rows[x][2]
                kp = {z: keyprice(z, mode) for z in d}
                spent = defaultdict(float)
                price = {}
                for z in d:
                    key, p = kp[z]
                    spent[key] += lower[z]
                    price[key] = p
                cap = {key: max(0.0, p - spent[key]) for key, p in price.items()}
                check(
                    all((spent[key] <= p * (1 + 1e-10) for key, p in price.items())),
                    'mathematical obligation',
                )

                def support(eta):
                    answer = A0 - eta * D0
                    mx = defaultdict(float)
                    for z, dz in d.items():
                        c = n[z] - eta * dz
                        answer += c * lower[z]
                        key, p = kp[z]
                        mx[key] = max(mx[key], c)
                    return answer + sum((cap[key] * c for key, c in mx.items()))

                lo = 0
                hi = q * 3**M
                for _ in range(55):
                    mid = (lo + hi) / 2
                    if support(mid) > 0:
                        lo = mid
                    else:
                        hi = mid
                total += hi
                allowances[M] = hi
                pos += sum((z > 1024 and n[z] - hi * d[z] > 1e-12 for z in d))
            row = {
                'h': h,
                'L': L,
                'mode': mode,
                'allowance_sum': total,
                'positive_nonbase': pos,
                'allowances': allowances,
            }
            out.append(row)
            print(
                json.dumps({k: v for k, v in row.items() if k != 'allowances'}),
                flush=True,
            )
(OUT / 'prefix_floor.json').write_text(json.dumps(out, indent=2) + '\n')
