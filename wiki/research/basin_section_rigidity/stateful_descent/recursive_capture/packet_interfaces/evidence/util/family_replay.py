"""Exact checks of an unbounded elevated-join family; no earliest-join claim."""

from pathlib import Path
import json
from fractions import Fraction

OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)


def step(x):
    if x & 1:
        return ((3 * x + 1) // 2, 'o')
    if x % 4 == 0:
        return (3 * x // 4, 'u')
    return ((x - 2) // 4, 'p')


def forward(x, word):
    for ch in word:
        x, actual = step(x)
        if actual != ch:
            raise ValueError(('forward guard', ch, actual))
    return x


def inverse(x, word):
    for ch in word:
        if ch == 'P':
            y = 4 * x + 2
        elif ch == 'U':
            if x % 3:
                raise ValueError(('U guard', x))
            y = 4 * x // 3
        else:
            if x % 3 != 2:
                raise ValueError(('V guard', x))
            y = (2 * x - 1) // 3
        if step(y)[0] != x:
            raise ValueError('inverse identity')
        x = y
    return x


def v2(x):
    return (x & -x).bit_length() - 1


def half_rule(r, q):
    R = q * 8**r
    n = R - 3
    exit = q * 9**r - 3
    if exit % 4 != 2:
        return None
    z = step(exit)[0]
    k = v2(z + 1)
    if k < 1:
        return None
    peak = forward(z, 'o' * k)
    if peak % 4 != 2:
        return None
    f = 'ou' * r + 'p' + 'o' * k + 'p'
    H = 'U' + 'V' * (k - 1) + 'UPV' + 'UV' * (r - 1)
    y = forward(n, f)
    m = inverse(y, H)
    if m != R // 2 - 3 or not 0 <= m < n:
        raise ValueError('price')
    if forward(m, ''.join(({'P': 'p', 'U': 'u', 'V': 'o'}[c] for c in H[::-1]))) != y:
        raise ValueError('join')
    row = dict(
        r=r,
        q=q,
        k=k,
        n=str(n),
        m=str(m),
        join=str(y),
        forward_depth=len(f),
        inverse_depth=len(H),
        height_floor=y // n,
    )
    if R % 243 == 210:
        N = (64 * R - 237) // 81
        if forward(N, 'oouu') != n or not m < N:
            raise ValueError('stem')
        row['delayed_original'] = str(N)
    return row


rows = []
for j in range(1, 6):
    r = 4**j
    row = half_rule(r, 1)
    if row is None or row['k'] != 2 * j + 1:
        raise ValueError('family guard')
    rows.append(row)
old = []
for r in (8, 12, 16, 20, 24, 32, 40):
    for q in (1, 5, 7, 11, 13):
        row = half_rule(r, q)
        if row:
            old.append(row)
stems = []
for r in range(1, 65):
    for q in range(1, 4 * 243 + 1):
        if q * pow(8, r, 243) % 243 != 210:
            continue
        row = half_rule(r, q)
        if row and 'delayed_original' in row:
            stems.append(row)
if inverse(135, 'UUUV') != 213 or inverse(1215, 'UUUUUVV') != 2275:
    raise ValueError('block')
for n in range(6, 1000, 9):
    if inverse(n, 'UV') != (8 * n - 3) // 9:
        raise ValueError('UV')
x = 135135
odd_runs = 0
prev = ''
for _ in range(117):
    x, ch = step(x)
    odd_runs += ch == 'o' and prev != 'o'
    prev = ch
if (x, odd_runs) != (142961, 28):
    raise ValueError('record')
y = 84717
for _ in range(3):
    y = step(y)[0]
if y != x:
    raise ValueError('smaller owner')


def native_cycle(n, a, c):
    seen = {}
    values = []
    for i in range(10000):
        if n in seen:
            return min(values[seen[n] :])
        seen[n] = i
        values.append(n)
        n = (a * n + c) // 2 if n & 1 else n // 2
    raise ValueError('unresolved control')


controls = {
    (a, c): [native_cycle(n, a, c) for n in (20, 17)] for a, c in ((3, -1), (5, 1))
}
if controls != {(3, -1): [5, 17], (5, 1): [13, 17]}:
    raise ValueError('control')
res = dict(
    power_family=rows,
    old_domain_payers=old,
    delayed_stems=stems,
    controls={str(k): v for k, v in controls.items()},
)
(OUT / 'family_replay.json').write_text(json.dumps(res, indent=2))
print(
    json.dumps(
        dict(
            power_family=[
                {k: v for k, v in row.items() if k not in ('n', 'm', 'join')}
                for row in rows
            ],
            old_payers=[
                (
                    r['r'],
                    r['q'],
                    r['forward_depth'],
                    r['inverse_depth'],
                    r['height_floor'],
                )
                for r in old
            ],
            delayed_stems=len(stems),
            controls=res['controls'],
        )
    )
)
