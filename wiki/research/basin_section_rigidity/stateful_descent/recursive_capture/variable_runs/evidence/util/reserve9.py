"""Exact finite exceptional checks for a global negative-basin potential.

The L5855 proof gives the analytic tail; this checks its polynomial constants
and every outgoing inverse edge from an exceptional potential state.
"""
from paths import OUT, ASSETS
import json
from fractions import Fraction as F
from pathlib import Path
D = {8: 0, 11: 3, 45: 17, 30: 13, 20: 9, 27: 12, 18: 8, 12: 4, 15: 6, 10: 2, 41: 16, 55: 19, 61: 20}

def H4(y):
    return 8 ** 4 * F(3, 2) ** D[y] if y in D else F(y ** 4)

def edges(y):
    yield ('P', 4 * y + 1, 14)
    if y % 3 == 2:
        yield ('U', (4 * y + 1) // 3, 3)
    if y % 3 == 0:
        yield ('V', 2 * y // 3, -4)
rows = []
for y in D:
    if not 8 ** 4 <= H4(y) <= y ** 4:
        raise RuntimeError('8 ** 4 <= H4(y) <= y ** 4')
    for ch, z, d in edges(y):
        ratio = H4(z) * F(2, 3) ** d / H4(y)
        if not ratio <= 1:
            raise RuntimeError((y, ch, z, d, ratio))
        rows.append(dict(y=y, ch=ch, z=z, d=d, ratio=str(ratio)))
if not F(4 * 16 + 1, 3 * 16) ** 4 * F(2, 3) ** 3 < 1:
    raise RuntimeError('F(4 * 16 + 1, 3 * 16) ** 4 * F(2, 3) ** 3 < 1')
if not F(4 * 8 + 1, 8) ** 4 * F(2, 3) ** 14 < 1:
    raise RuntimeError('F(4 * 8 + 1, 8) ** 4 * F(2, 3) ** 14 < 1')

def forward(y):
    if y % 2 == 0:
        return 3 * y // 2
    if y % 4 == 3:
        return (3 * y - 1) // 4
    return (y - 1) // 4
excluded = {}
for y0 in list(range(8)) + [9, 13, 14]:
    y = y0
    seen = []
    while y not in seen:
        seen.append(y)
        if not y != 8:
            raise RuntimeError('y != 8')
        y = forward(y)
    excluded[y0] = seen + [y]
for y in range(8, 10001):
    if y in (9, 13, 14):
        continue
    for ch, z, d in edges(y):
        if z < 8:
            continue
        if not H4(z) * F(2, 3) ** d <= H4(y):
            raise RuntimeError((y, ch, z))
out = dict(exceptions=D, exceptional_edges=rows, excluded=excluded, U_tail_ratio=str(F(65, 48) ** 4 * F(2, 3) ** 3), P_tail_ratio=str(F(33, 8) ** 4 * F(2, 3) ** 14), integer_spotcheck=10000)
(OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(out, indent=2))
print(json.dumps(out, indent=1))
