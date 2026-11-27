"""Exact affine-word enumeration for the sparse subsystem, no top-size scan.

Every hit is replayed through native edges. This is a bounded diagnostic,
not a certificate of termination or of regular separability.
"""
import argparse
import itertools
import json
import math
from pathlib import Path
p = argparse.ArgumentParser()
p.add_argument('--native', type=int, default=60)
p.add_argument('--depth', type=int, default=200)
p.add_argument('--tops', type=int, default=16)
p.add_argument('--multiplier', type=int, default=3)
p.add_argument('--offset', type=int, default=1)
p.add_argument('--out', required=True)
arg = p.parse_args()
aa = arg.multiplier ** 4
cc = arg.offset * (arg.multiplier ** 3 + 2 * arg.multiplier ** 2 + 4 * arg.multiplier + 8)
ret = {}
paths = {}
word_count = 0
pair_depth_count = 0

def replay(x, word):
    for letter in word:
        if letter == 'h':
            if not x % 2 == 0:
                raise ValueError('x % 2 == 0')
            y = x // 2
            native = '0'
        else:
            if not (aa * x + cc) % 64 == 0:
                raise ValueError('(aa * x + cc) % 64 == 0')
            y = (aa * x + cc) // 64
            native = '001111'
        n = 4 * x
        for bit in native:
            if not (n > 1 and n % 2 == int(bit)):
                raise ValueError((n, bit, x, word))
            n = n // 2 if bit == '0' else (arg.multiplier * n + arg.offset) // 2
        if not (n == 4 * y and y > 0):
            raise ValueError('n == 4 * y and y > 0')
        x = y
    return x
for r in range(arg.native // 6 + 1):
    for s in range(arg.native - 6 * r + 1):
        if not r + s:
            continue
        n = 6 * r + s
        a, d = (aa ** r, 1 << n)
        D = d - a
        if D == 0:
            continue
        c0 = cc * (aa ** r - 64 ** r) // (aa - 64) if r else 0
        clo, chi = sorted((c0, c0 * 2 ** s))
        tasks = {}
        for A in range(1, arg.tops + 1):
            for B in range(1, arg.tops + 1):
                if A == B:
                    continue
                E = a * A - d * B
                for m in range(1, arg.depth + 1):
                    lo, hi = sorted(((1 << m) * E + clo, (1 << m) * E + chi))
                    wlo, whi = sorted((0, ((1 << m) - 1) * D))
                    if hi < wlo or lo > whi:
                        continue
                    tasks.setdefault(-(1 << m) * E % abs(D), []).append((A, B, m))
                    pair_depth_count += 1
        if not tasks:
            continue
        for gpos in itertools.combinations(range(r + s), r):
            gs = set(gpos)
            a0, d0, c = (1, 1, 0)
            word = ''.join(('g' if i in gs else 'h' for i in range(r + s)))
            for letter in word:
                if letter == 'g':
                    c = aa * c + cc * d0
                    a0 *= aa
                    d0 *= 64
                else:
                    d0 *= 2
            if not (a0, d0) == (a, d):
                raise ValueError('(a0, d0) == (a, d)')
            word_count += 1
            for A, B, m in tasks.get(c % abs(D), []):
                numerator = (1 << m) * (a * A - d * B) + c
                if not numerator % D == 0:
                    raise ValueError('numerator % D == 0')
                W = numerator // D
                if not 0 <= W < 1 << m:
                    continue
                x, y = (W + (1 << m) * A, W + (1 << m) * B)
                if not replay(x, word) == y:
                    raise ValueError('replay(x, word) == y')
                key = (m, W)
                ret.setdefault(key, set()).add((A, B))
                paths.setdefault((m, W, A, B), word)
words = list(ret)
byp = {}
for w in words:
    for pair in ret[w]:
        byp.setdefault(pair, set()).add(w)
adj = {w: set() for w in words}
for pair, ws in byp.items():
    for u in ws:
        for v in byp.get(pair[::-1], set()):
            if not u != v:
                raise ValueError('actual cycle found')
            adj[u].add(v)
best = []

def expand(R, P):
    global best
    if len(R) > len(best):
        best = list(R)
    if len(R) + len(P) <= len(best):
        return
    for v in sorted(P, key=lambda v: (-len(adj[v] & P), v)):
        if len(R) + len(P) <= len(best):
            return
        expand(R + [v], P & adj[v])
        P = P - {v}
expand([], set((w for w in words if adj[w])))
conflicts = []
for u in best:
    for v in best:
        if u >= v:
            continue
        pair = min(ret[u] & {(b, a) for a, b in ret[v]})
        conflicts.append(dict(u=u, v=v, pair=pair, word_u=paths[*u, *pair], word_v=paths[*v, *pair[::-1]]))
hits12 = sorted(((m, W, paths[m, W, 1, 2]) for m, W in words if (1, 2) in ret[m, W]))
report = dict(args={k: v for k, v in vars(arg).items() if k != 'out'}, word_count=word_count, pair_depth_count=pair_depth_count, words_with_returns=len(words), edges=sum(map(len, adj.values())) // 2, max_clique=len(best) if best else 1 if words else 0, clique=best, clique_paths=conflicts, hits12=hits12, returns=[dict(m=m, W=W, pairs=[dict(A=A, B=B, word=paths[m, W, A, B]) for A, B in sorted(ret[m, W])]) for m, W in sorted(ret)])
Path(arg.out).write_text(json.dumps(report, indent=2) + '\n')
print({k: v for k, v in report.items() if k not in ('returns', 'hits12', 'clique_paths')})
print('first 1->2 rays', hits12[:5])
