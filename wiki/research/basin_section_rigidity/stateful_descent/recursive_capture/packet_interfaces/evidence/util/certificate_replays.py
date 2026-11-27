"""Literal replays of the new anchor certificates and failed terminal leaf."""

from pathlib import Path
import json
from fractions import Fraction

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)


def S(x):
    if x % 2:
        return (3 * x + 1) // 2
    if x % 4 == 0:
        return 3 * x // 4
    return (x - 2) // 4


def inv(x, H):
    for ch in H:
        if ch == 'P':
            x = 4 * x + 2
        elif ch == 'U':
            if not x % 3 == 0:
                raise ValueError('Exact arithmetic obligation failed: x % 3 == 0')
            x = 4 * x // 3
        else:
            if not x % 3 == 2:
                raise ValueError('Exact arithmetic obligation failed: x % 3 == 2')
            x = (2 * x - 1) // 3
    return x


rows = []
for v in (7, 13, 22, 61, 70, 163, 207, 450, 693, 936):
    data = json.loads((HERE / f'anchor_union_{v}.json').read_text())
    if not data['status'] == 'complete':
        raise ValueError(
            "Exact arithmetic obligation failed: data['status'] == 'complete'"
        )
    for code in data['codes']:
        tr = code['transfer']
        mod = code['denominator']
        res = code['residue']
        for shift in (0, 1, 7):
            t = max(1, tr['tmin']) + shift
            binary = 8**t
            n = res + mod * ((-3 - res) * pow(mod, -1, binary) % binary)
            period = mod * binary
            if n < code['threshold']:
                n += (code['threshold'] - n + period - 1) // period * period
            if not (n > 0 and n >= code['threshold']):
                raise ValueError(
                    "Exact arithmetic obligation failed: n > 0 and n >= code['threshold']"
                )
            meeting = n
            for _ in range(2 * t):
                meeting = S(meeting)
            H = 'UV' * (t - tr['tmin']) + tr['H'] + code['tail']
            m = inv(meeting, H)
            if not (0 <= m < n and mod * m == code['numerator'] * n + code['constant']):
                raise ValueError(
                    "Exact arithmetic obligation failed: 0 <= m < n and mod * m == code['numerator'] * n + code['constant']"
                )
            x = m
            for _ in H:
                x = S(x)
            if not x == meeting:
                raise ValueError('Exact arithmetic obligation failed: x == meeting')
            rows.append(dict(anchor=v, t=t, n=n, m=m, word=H))
terminal = []
for n in (61, 547):
    path = [n]
    x = S(n)
    while x >= n:
        path.append(x)
        x = S(x)
    path.append(x)
    terminal.append(dict(n=n, path=path, first_descent_clock=len(path) - 1))
if not terminal[0]['path'] == [61, 92, 69, 104, 78, 19]:
    raise ValueError(
        "Exact arithmetic obligation failed: terminal[0]['path'] == [61, 92, 69, 104, 78, 19]"
    )
if not terminal[1]['path'] == [547, 821, 1232, 924, 693, 1040, 780, 585, 878, 219]:
    raise ValueError(
        "Exact arithmetic obligation failed: terminal[1]['path'] == [547, 821, 1232, 924, 693, 1040, 780, 585, 878, 219]"
    )
if not inv(693, 'UUVV') == 547:
    raise ValueError("Exact arithmetic obligation failed: inv(693, 'UUVV') == 547")
if not inv(207, 'UUVV') == 163:
    raise ValueError("Exact arithmetic obligation failed: inv(207, 'UUVV') == 163")
if not 70 % 81 != 207 % 81:
    raise ValueError('Exact arithmetic obligation failed: 70 % 81 != 207 % 81')
if not 22 % 243 != 207 % 243:
    raise ValueError('Exact arithmetic obligation failed: 22 % 243 != 207 % 243')
Nres = 155176
Nmod = 531441
stem = []
for r in (1, 2, 7, 32):
    entrymod = 81 * Nmod
    entryres = (81 * Nres + 45) * pow(64, -1, entrymod) % entrymod
    m2 = 8**r
    entry = entryres + entrymod * ((-3 - entryres) * pow(entrymod, -1, m2) % m2)
    if entry <= 3:
        entry += entrymod * m2
    N = (64 * entry - 45) // 81
    if not (81 * N == 64 * entry - 45 and N % Nmod == Nres):
        raise ValueError(
            'Exact arithmetic obligation failed: 81 * N == 64 * entry - 45 and N % Nmod == Nres'
        )
    x = N
    for _ in range(4):
        x = S(x)
    if not (x == entry and entry % 243 == 207):
        raise ValueError(
            'Exact arithmetic obligation failed: x == entry and entry % 243 == 207'
        )
    q = (entry + 3) // 8**r
    for _ in range(2 * r):
        x = S(x)
    if not x == q * 9**r - 3:
        raise ValueError('Exact arithmetic obligation failed: x == q * 9 ** r - 3')
    H = 'UV' * r + 'UUVV' + 'PUPUU' + 'V' * 9
    m = inv(x, H)
    if not (0 <= m < N and 531441 * m == 524288 * N - 206321):
        raise ValueError(
            'Exact arithmetic obligation failed: 0 <= m < N and 531441 * m == 524288 * N - 206321'
        )
    z = m
    for _ in H:
        z = S(z)
    if not z == x:
        raise ValueError('Exact arithmetic obligation failed: z == x')
    stem.append(dict(r=r, N=N, entry=entry, m=m, word=H))
out = dict(
    anchor_certificate_replays=rows,
    terminal_leaf_failures=terminal,
    delayed_original_preserved=stem,
)
(HERE / 'certificate_replays.json').write_text(json.dumps(out, indent=2))
print(
    json.dumps(
        dict(anchor_replays=len(rows), terminal=terminal, delayed_replays=len(stem))
    )
)
