"""Exact finite-orbit obstruction to unrestricted same-center scaling joins."""

from coupled_runs import affine
from pathlib import Path
import json

OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)


def step(x):
    if x & 1:
        return ((3 * x + 1) // 2, 'o')
    if x % 4 == 0:
        return (3 * x // 4, 'u')
    return ((x - 2) // 4, 'p')


def data(n):
    x = n
    word = ''
    seen = set()
    while x:
        if x in seen or len(word) > 10000:
            raise ValueError('unresolved finite orbit')
        seen.add(x)
        x, ch = step(x)
        word += ch
    a, b, c = affine(word)
    return dict(n=n, word=word, a=a, b=b, I=b - 2 * a)


n = 61
root = data(n)
owners = []
for e in range(4):
    for j in range(7):
        m = 2**j * 3**e - 3
        if 0 <= m < n:
            row = data(m)
            row.update(L=j, K=e, necessary_gap=root['I'] - row['I'] - (6 - j - 2 * e))
            owners.append(row)
res = dict(
    original=root,
    owners=owners,
    same_center_candidates=[row['n'] for row in owners if row['necessary_gap'] == 0],
)
(OUT / 'smooth_obstruction.json').write_text(json.dumps(res, indent=2))
print(json.dumps(res))
