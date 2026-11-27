"""Unbounded ternary suppliers keep the earlier delayed-stem original."""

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


def inv(n, word):
    for ch in word:
        if ch == 'P':
            m = 4 * n + 2
        elif ch == 'U':
            if n % 3:
                raise ValueError('U')
            m = 4 * n // 3
        else:
            if n % 3 != 2:
                raise ValueError('V')
            m = (2 * n - 1) // 3
        if step(m)[0] != n:
            raise ValueError('edge')
        n = m
    return n


rows = []
for E in (5, 8, 16, 32, 64):
    z = 207
    e = f = c = 0
    G = ''
    while f < E:
        if z % 3 == 1:
            z = 4 * z + 2
            c = 4 * c + 2 * 3**f
            e += 2
            G += 'P'
        if z % 3 == 0:
            z = 4 * z // 3
            c *= 4
            e += 2
            f += 1
            G += 'U'
        else:
            z = (2 * z - 1) // 3
            c = 2 * c - 3**f
            e += 1
            f += 1
            G += 'V'
    s = 1
    while 2 ** (e + s + 1) >= 3 ** (E + s):
        s += 1
    F = E + s
    M = 3**F
    res = -(c + 3**E) * pow(2**e, -1, M) % M
    W = G + 'V' * s
    if res % 243 != 207:
        raise ValueError('delayed guard')
    tests = []
    for r in (1, 2, 7, 32, 64):
        q = (res + 3) * pow(pow(8, r, M), -1, M) % M
        for qq in (q, q + M):
            R = 8**r * qq
            n = R - 3
            N = (64 * R - 237) // 81
            if 81 * N != 64 * R - 237:
                raise ValueError('earlier original')
            x = N
            for ch in 'oouu':
                x, actual = step(x)
                if actual != ch:
                    raise ValueError('stem branch')
            if x != n:
                raise ValueError('stem endpoint')
            m = inv(n, W)
            if not 0 <= m < N:
                raise ValueError('unchanged original payment')
            z = m
            for _ in W:
                z = step(z)[0]
            if z != n:
                raise ValueError('meeting')
            tests.append(dict(r=r, q=qq, original=N, entry=n, owner=m))
    rows.append(dict(E=E, F=F, e=e + s, word=W, residue=res, modulus=M, tests=tests))
(OUT / 'delayed_deep_guard.json').write_text(json.dumps(rows, indent=2))
print(
    json.dumps(
        [
            dict(
                E=row['E'],
                F=row['F'],
                letters=len(row['word']),
                replays=len(row['tests']),
            )
            for row in rows
        ]
    )
)
