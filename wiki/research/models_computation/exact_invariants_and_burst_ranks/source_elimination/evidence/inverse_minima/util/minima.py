"""Exact author evidence: minima."""
from util.common import require, output_folder

from functools import lru_cache
import json
from pathlib import Path
OUT = output_folder('minima')
INF = float('inf')

def v3(n):
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k

def rank(n):
    while n % 2 == 0:
        n //= 2
    v = v3(n + 1)
    return (n + 1) // 3 ** v * 2 ** v

def chain(z):
    r = [z]
    while z % 3 == 2:
        z = (2 * z - 1) // 3
        r.append(z)
    return r

@lru_cache(None)
def F(d, z):
    vals = chain(z)
    best = min(((x + 1, 'O' * j) for j, x in enumerate(vals) if x % 2), default=(INF, ''))
    if d:
        for j, x in enumerate(vals):
            value, word = F(d - 1, 2 * x)
            if value < best[0]:
                best = (value, 'O' * j + 'E' + word)
    return best

@lru_cache(None)
def G(d, z):
    vals = chain(z)
    x = vals[-1]
    j = len(vals) - 1
    best = (x + 1, 'O' * j) if x % 2 else (INF, '')
    if d:
        value, word = G(d - 1, 2 * x)
        if value < best[0]:
            best = (value, 'O' * j + 'E' + word)
    return best

def replay(z, w):
    start = z
    for a in w:
        if a == 'E':
            z *= 2
        else:
            if z % 3 != 2:
                raise ValueError((start, w, z))
            z = (2 * z - 1) // 3
        if z < 1:
            raise ValueError('nonpositive')
    return z

def brute(d, z):
    stack = [(d, z, '')]
    seen = set()
    best = (INF, '')
    while stack:
        b, x, w = stack.pop()
        if (b, x) in seen:
            continue
        seen.add((b, x))
        if x % 2 and x + 1 < best[0]:
            best = (x + 1, w)
        if b:
            stack.append((b - 1, 2 * x, w + 'E'))
        if x % 3 == 2:
            stack.append((b, (2 * x - 1) // 3, w + 'O'))
    return (best, len(seen))

def controls(a, c, n, limit=200):
    path = []
    seen = {}
    while n not in seen and len(path) < limit:
        seen[n] = len(path)
        path.append(n)
        n = (a * n + c) // 2 if n % 2 else n // 2
    return path[seen[n]:] if n in seen else None

def main():
    results = {'exact_grid': 0, 'greedy_misses': [], 'families': [], 'controls': {}}
    for z in range(1, 128):
        for d in range(5):
            a = F(d, z)
            b, count = brute(d, z)
            if a[0] != b[0]:
                raise ValueError((z, d, a, b))
            if a[0] < INF:
                h = replay(z, a[1])
                require(h + 1 == a[0] and h % 2 and (v3(h + 1) == 0), 'h + 1 == a[0] and h % 2 and (v3(h + 1) == 0)')
            results['exact_grid'] += 1
    for z in range(1, 2001):
        for d in range(1, 9):
            f = F(d, z)
            g = G(d, z)
            if f[0] < g[0] and len(results['greedy_misses']) < 20:
                results['greedy_misses'].append({'z': z, 'd': d, 'F': f, 'G': g})
        if len(results['greedy_misses']) >= 20:
            break
    for z, d, R in [(2406917045, 1, 1317690364), (109766, 7, 48128), (59273317, 8, 79031090)]:
        f = F(d, z)
        results['families'].append({'z': z, 'd': d, 'R': R, 'F': f, 'head': replay(z, f[1])})
    for a, c, starts in [(3, -1, [5, 17]), (5, 1, [13, 17])]:
        for n in starts:
            results['controls'][f'{a},{c},{n}'] = controls(a, c, n)
    results['memo'] = str(F.cache_info())
    (OUT / 'minima.json').write_text(json.dumps(results, indent=2) + '\n')
    print(json.dumps(results, indent=2))
