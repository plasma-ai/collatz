"""The requested finite grammar first tests, with exact interval endpoints."""
from source_core import require
from pathlib import Path
output_stem = Path(__file__).resolve().parents[1] / 'output' / Path(__file__).stem
output_stem.parent.mkdir(parents=True, exist_ok=True)
from source_core import *
from itertools import product, combinations
from pathlib import Path
import json
out = []
data = []

def say(*args):
    s = ' '.join(map(str, args))
    print(s, flush=True)
    out.append(s)

def edge_windows(vertices, allowed, hs):
    es = []
    for i, j in allowed:
        e = edge(vertices[i], vertices[j], hs[i], hs[j])
        if e is None:
            return None
        es.append((i, j, e))
    lo = max((e['lo'] for _, _, e in es))
    hi = min((e['hi'] for _, _, e in es))
    return (lo, hi, es)

def two_grammar(u, v, H, isolated=False):
    allowed = ((0, 0), (0, 1), (1, 0)) if isolated else tuple(product(range(2), repeat=2))
    contracted = 0
    for B in range(1, H + 1, 2):
        for h, hn in product(range(1, B + 1, 2), repeat=2):
            if max(h, hn) != B:
                continue
            r = edge_windows([u, v], allowed, [h, hn])
            if r is None:
                continue
            contracted += 1
            if r[0] < r[1]:
                cross = [e for i, j, e in r[2] if i != j]
                nz = any((e['c'] for e in cross)) or len({e['p'] for e in cross}) > 1
                if nz:
                    return ((h, hn, str(r[0]), str(r[1])), contracted)
    return (None, contracted)
u = block((1, 1, 2, 1, 1, 3, 3))
v = block((4, 1, 2, 1, 1, 1, 2))
hit, count = two_grammar(u, v, 31)
say('collision grammar', hit, 'tested contracting', count)
require(hit is not None, 'collision repair')
u, v = (block((1,)), block((2,)))
for depth in range(11):
    expanding, contracting = (u, v) if u.D < 0 else (v, u)
    uv = cat(contracting, expanding)
    hit, count = two_grammar(contracting, expanding, 127, isolated=True)
    say('straddle', depth, 'types', (contracting.k, contracting.a), (expanding.k, expanding.a), 'pairD', uv.D, 'hit', hit, 'contracting', count)
    data.append(dict(kind='straddle', depth=depth, U=contracting.word, V=expanding.word, pairD=uv.D, hit=hit, contracting=count))
    if uv.D < 0:
        r = 1
        compound = cat(expanding, contracting)
        while compound.D < 0:
            r += 1
            compound = cat(compound, contracting)
        hit2, c2 = two_grammar(contracting, compound, 63)
        say(' buffer repair', r, 'type', (compound.k, compound.a), 'hit', hit2)
        data.append(dict(kind='buffer', depth=depth, r=r, hit=hit2, word=compound.word))
    mediant = cat(u, v)
    if mediant.D < 0:
        u = mediant
    else:
        v = mediant
stack = [(block((1,)), block((2,)), 0)]
total = passes = 0
fails = []
while stack:
    u, v, dep = stack.pop()
    if u.D > 0 and v.D > 0:
        total += 1
        r = edge_windows([u, v], tuple(product(range(2), repeat=2)), [1, 1])
        if r[0] < r[1]:
            passes += 1
        elif len(fails) < 5:
            fails.append((u.word, v.word, str(r[0]), str(r[1])))
    if dep < 12:
        uv = cat(u, v)
        stack.extend(((u, uv, dep + 1), (uv, v, dep + 1)))
say('both-contracting SB depth12', passes, '/', total, 'failed examples', fails)
data.append(dict(kind='both_contracting', total=total, passes=passes, fails=fails))
for k, a in ((3, 5), (4, 7), (5, 8), (6, 10), (7, 12)):
    W = [block(w) for w in compositions(a, k)]
    allowed = tuple(product(range(len(W)), repeat=2))
    r = edge_windows(W, allowed, [1] * len(W))
    lo, hi, es = r
    t = (lo + hi) / 2
    bad = [(i, j, e) for i, j, e in es if not e['lo'] < t < e['hi']]
    collision = [(i, j) for i, j in combinations(range(len(W)), 2) if (W[i].b - W[j].b) % (2 ** a + 3 ** k) == 0]
    say('alphabet', k, a, 'n', len(W), 'gap', hi - lo, 'bad', len(bad), 'integer pair collisions', len(collision))
    examples = [dict(U=W[i].word, V=W[j].word, lo=str(e['lo']), hi=str(e['hi']), c=e['c']) for i, j, e in bad[:8]]
    say('bad edges', examples)
    data.append(dict(kind='alphabet', k=k, a=a, n=len(W), lo=str(lo), hi=str(hi), t=str(t), bad=len(bad), examples=examples, collisions=[(W[i].word, W[j].word) for i, j in collision]))
    if lo < hi:
        continue
    for h in (3, 5, 7, 9):
        loh = None
        hih = None
        for i, j, e in es:
            c = h * e['c'] % e['mod']
            np = c if c else e['mod']
            nn = c - e['mod'] if c else -e['mod']
            l = h * e['p'] - e['al'] * np / 2
            z = h * e['p'] - e['al'] * nn / 2
            loh = l if loh is None else max(loh, l)
            hih = z if hih is None else min(hih, z)
        say(' uniform h', h, 'gap', hih - loh)
output_stem.with_suffix('.out.txt').write_text('\n'.join(out) + '\n')
output_stem.with_suffix('.json').write_text(json.dumps(data, indent=2) + '\n')
