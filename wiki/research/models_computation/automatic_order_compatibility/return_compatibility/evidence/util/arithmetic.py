"""Exact word evaluation and canonical arithmetic for the retained inputs."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ASSETS = HERE / 'assets'
OUTPUT = HERE / 'output'
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
MODEL_HOME = ROOT / 'wiki/research/models_computation/automatic_order_compatibility/minplus_construction/evidence/assets'
SOURCES = sorted({n for n in range(2, 65) if n % 3} | {80})


def require(ok, message):
    if not ok:
        raise ValueError(message)


def load(name):
    return json.loads((ASSETS / name).read_text())


def T(n, multiplier=3, offset=1):
    return n // 2 if n % 2 == 0 else (multiplier * n + offset) // 2


def trits(n):
    require(type(n) is int and n > 0, 'positive ordinary integer')
    digits = []
    while n:
        n, d = divmod(n, 3)
        digits.append(d)
    return tuple(reversed(digits))


def orbit(path):
    require(len(path) >= 2, 'nonempty path')
    require(all(type(n) is int and n > 0 for n in path), 'positive values')
    require(all(n > 1 and T(n) == m for n, m in zip(path, path[1:])),
            'actual halted native edges')


def evaluate(params, n, fallback=9):
    if n == 1:
        return 0
    seed, mats, final = params
    ds = trits(n)
    inf = float('inf')
    v = [inf if c < 0 else c for c in seed[ds[0] - 1]]
    for d in ds[1:]:
        v = [min([row[0] if row[0] >= 0 else inf]
                 + [v[j] + c for j, c in enumerate(row[1:]) if c >= 0])
             for row in mats[d]]
    return min([fallback * len(ds)] + [a + c for a, c in zip(v, final) if c >= 0])


def rows(params, word):
    """MSB evaluator terminal rows, in reference/active/fallback order."""
    inf = float('inf')
    _, mats, final = params
    size = len(final) + 2
    full = [[[0] + [inf] * (size - 1)]
            + [[inf if x < 0 else x for x in row] + [inf] for row in mat]
            + [[inf] * (size - 1) + [9]] for mat in mats]
    r = [inf] + [inf if x < 0 else x for x in final] + [0]
    for d in word:
        r = [min(r[i] + full[d][i][j] for i in range(size)) for j in range(size)]
    return [None if x == inf else x for x in r]
