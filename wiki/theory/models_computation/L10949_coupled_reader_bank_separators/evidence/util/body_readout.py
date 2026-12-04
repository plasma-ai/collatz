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
def raw(u, s, nm):
    ch = int(s == -1)
    if nm[0] == 'F1':
        channel, k = divmod(nm[1], 8196)
        if channel != ch:
            return 0
        if k == 0:
            return u.bit_length()
        if k >= 8193:
            return 1
        pair, out = divmod(k - 1, 2)
        c0, c1 = divmod(pair, 64)
        maps = [[c // 2 ** h % 2 for h in range(6)] for c in (c0, c1)]
        msb = False
    elif nm[0] in ('L', 'M'):
        channel, z = divmod(nm[1], 2 * 729 * 729)
        out, z = divmod(z, 729 * 729)
        c0, c1 = divmod(z, 729)
        if channel != ch:
            return 0
        maps = [[c // 3 ** h % 3 for h in range(6)] for c in (c0, c1)]
        msb = nm[0] == 'M'
    else:
        return raw(u, s, ('M' if nm[0] == 'MM' else 'L', nm[1])) * raw(u, s, ('M', nm[2]))
    bits = [int(b) for b in bin(u)[2:]]
    if not msb:
        bits.reverse()
    x, y = (1, 0)
    for b in bits:
        a, bb, c, d, e, ff = maps[b]
        x, y = (a * x + bb * y + e, c * x + d * y + ff)
    return (x, y)[out]
