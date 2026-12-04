"""Exact author evidence; failures raise under optimized Python too."""

from pathlib import Path
import sys
REPO = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
BANK = REPO / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence' / 'assets'
sys.path.insert(0, str(REPO / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence' / 'util'))
D = Path(__file__).resolve().parents[1] / 'assets'
O = Path(__file__).resolve().parents[1] / 'output'
O.mkdir(exist_ok=True)

from functools import lru_cache

@lru_cache(None)
def event(n):
    if not (n >= 98 and n % 115 == 98 and (n % 128 in (1, 127))):
        raise ValueError('evidence obligation failed')
    s = 1 if n % 128 == 1 else -1
    m = (n - s) // 128
    a = (m & -m).bit_length() - 1
    j, r = divmod(a, 7)
    u = m >> a
    flag = int(r == 1 and (243 * pow(243, j, 64) * (u % 64) + s) % 64 == 0)
    return (s, j, r, u, flag)

@lru_cache(None)
def body(n, nm):
    s, j, r, u, flag = event(n)
    ch = int(s == -1)
    if nm[0] == 'F1':
        channel, k = divmod(nm[1], 8196)
        if ch != channel:
            return 0
        if k == 0:
            return u.bit_length()
        if k >= 8193:
            return 1
        pair, out = divmod(k - 1, 2)
        c0, c1 = divmod(pair, 64)
        maps = [[code // 2 ** h % 2 for h in range(6)] for code in (c0, c1)]
        msb = False
    elif nm[0] in ('L', 'M'):
        channel, z = divmod(nm[1], 2 * 729 * 729)
        out, z = divmod(z, 729 * 729)
        c0, c1 = divmod(z, 729)
        if ch != channel:
            return 0
        maps = [[code // 3 ** h % 3 for h in range(6)] for code in (c0, c1)]
        msb = nm[0] == 'M'
    else:
        if not nm[0] in ('LM', 'MM'):
            raise ValueError('evidence obligation failed')
        return body(n, ('M' if nm[0] == 'MM' else 'L', nm[1])) * body(n, ('M', nm[2]))
    bits = [int(b) for b in bin(u)[2:]]
    if not msb:
        bits.reverse()
    x, y = (1, 0)
    for b in bits:
        a, b, c, d, e, f = maps[b]
        x, y = (a * x + b * y + e, c * x + d * y + f)
    return (x, y)[out]

def value(n, nm):
    s, j, r, u, flag = event(n)
    if nm[0] == 'event_flag':
        return flag
    if nm[0] == 'exit_delay':
        return (1 - flag) * (j + 1)
    if nm[0] == 'event_delay':
        return flag * (j + 1)
    if not nm[0] == 'lift':
        raise ValueError('evidence obligation failed')
    return flag * 2 ** (int(nm[1]) * j) * body(n, tuple(nm[2]))
