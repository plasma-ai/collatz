"""Exact author evidence: adaptive."""
from util.common import require, output_folder

from functools import lru_cache
from pathlib import Path
import json
OUT = output_folder('adaptive')
INF = float('inf')

def chain(a):
    out = [a]
    while a % 3 == 0:
        a = a // 3 * 2
        out.append(a)
    return out

@lru_cache(None)
def shadow(d, b):
    """Maximum O count with <=d more E, b positive; E(b)=2b+1."""
    vals = chain(b)
    best = len(vals) - 1
    if d:
        best = max(best, max((j + shadow(d - 1, 2 * x + 1) for j, x in enumerate(vals))))
    return best

def H(d):
    return shadow(d - 1, 1) if d else 0

@lru_cache(None)
def F(d, a, mode):
    vals = chain(a)
    best = min((x for x in vals if x % 2 == 0), default=INF)
    if d:
        for j, x in enumerate(vals):
            m = len(vals) - 1 - j
            if mode == 'rough' and m >= 1 and (2 * 3 ** m > 2 ** m * 3 ** (d - 1)):
                continue
            if mode == 'exact' and m > H(d):
                continue
            best = min(best, F(d - 1, 2 * x - 1, mode))
    return best

def brute(d, a):
    seen = set()
    stack = [(d, a)]
    best = INF
    while stack:
        e, x = stack.pop()
        if (e, x) in seen:
            continue
        seen.add((e, x))
        if x % 2 == 0:
            best = min(best, x)
        if e:
            stack.append((e - 1, 2 * x - 1))
        if x % 3 == 0:
            stack.append((e, x // 3 * 2))
    return best

def main():
    out = {'H': {d: H(d) for d in range(1, 17)}, 'grid_count': 0, 'literal_count': 0, 'special': []}
    for z in range(1, 501):
        for d in range(9):
            f = F(d, z + 1, 'full')
            for mode in ('rough', 'exact'):
                require(F(d, z + 1, mode) == f, (z, d, mode))
            out['grid_count'] += 1
            if z < 100 and d < 6:
                require(brute(d, z + 1) == f, (z, d, 'literal'))
                out['literal_count'] += 1
        if z % 100 == 0:
            F.cache_clear()
    for z, d in [(167, 4), (59273317, 8), (2406917045, 1), (109766, 7)]:
        values = {mode: F(d, z + 1, mode) for mode in ('full', 'rough', 'exact')}
        require(len(set(values.values())) == 1, (z, d, values))
        out['special'].append({'z': z, 'd': d, 'values': values})
    out['111_chain'] = []
    for z in (111, 167, 251, 377, 566):
        for d in range(13):
            f = F(d, z + 1, 'full')
            require(F(d, z + 1, 'exact') == F(d, z + 1, 'rough') == f, "F(d, z + 1, 'exact') == F(d, z + 1, 'rough') == f")
        out['111_chain'].append({'z': z, 'd': 12, 'F': f})
    out['cache'] = str(shadow.cache_info())
    (OUT / 'checks.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))
