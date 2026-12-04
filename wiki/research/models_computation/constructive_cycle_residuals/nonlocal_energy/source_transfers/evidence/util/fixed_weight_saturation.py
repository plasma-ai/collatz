"""Exact limits of the joint-lattice repair at fixed contracting weights."""
from source_core import require
from pathlib import Path
output_stem = Path(__file__).resolve().parents[1] / 'output' / Path(__file__).stem
output_stem.parent.mkdir(parents=True, exist_ok=True)
from source_core import *
from math import prod, gcd
from pathlib import Path
import json

def joint(bs, hs, r, t=F(0)):
    es = []
    for i, u in enumerate(bs):
        W = tuple((e for j in range(1, r + 1) for e in bs[(i + j) % len(bs)].word))
        e = absolute_edge(u, block(W) if W else None, hs[i], hs[(i + 1) % len(bs)])
        if e is None:
            return None
        es.append(e)
    ok = all((e['lo'] < t < e['hi'] for e in es))
    nz = any((e['c'] != 0 for e in es)) or len({e['p'] for e in es}) > 1
    return (ok and nz, es)
out = []

def say(*s):
    line = ' '.join(map(str, s))
    print(line, flush=True)
    out.append(line)
w = (1, 2, 2)
bs = [block((e,)) for e in w]
nums = [block(w[i:] + w[:i]).b for i in range(len(w))]
hs = [prod(nums) // n for n in nums]
p = F(prod(nums), block(w).D)
c = cert(bs, hs)
require(c is not None and (not c['ok']), 'relative criterion exact-zero failure')
for r in (1, 2, 3, 5):
    from relative_core import certificate
    old = certificate(list(w), list(range(len(w))), hs, r)
    require(old['contract'] and (not old['sharp']), 'relative lookahead cannot repair zero')
res, es = joint(bs, hs, 0, p)
require(res and all((e['c'] != 0 for e in es)), 'absolute phase repairs nonintegral zero differences')
say('relative zero at every lookahead; absolute r0 succeeds:', w, hs, 'common p', p, 'odd contraction denominators', [e['H'] for e in es], 'classes', [e['c'] for e in es])
samples = json.loads(output_stem.with_name('long_sources.json').read_text())
count = 0
for row in samples:
    if not row.get('certificate'):
        continue
    w = tuple(row['word'])
    cuts = row['boundaries'][:-1]
    bs = [block(w[cuts[i]:cuts[i + 1] if i + 1 < len(cuts) else len(w)]) for i in range(len(cuts))]
    hs = row['certificate']
    D = block(w).D
    bounds = []
    for i, u in enumerate(bs):
        hn = hs[(i + 1) % len(bs)]
        H = u.T * hs[i] - u.Q * hn
        B = (hn * u.b + H - 1) // H
        N = block(w[cuts[i]:] + w[:cuts[i]]).b
        bounds.append((N + D * B).bit_length())
    r = len(bs) * ((max(bounds) + sum(w) - 1) // sum(w))
    ok, es = joint(bs, hs, r)
    require(gcd(D, block(w).b) < D, 'test nonintegral premise')
    require(ok and all((e['c'] for e in es)), 'explicit lookahead bound')
    count += 1
say('fixed-weight saturation bound exact checks', count)
for rep in (2, 3, 5, 8):
    bs = [block((2,))] * rep
    hs = [1] * rep
    for r in (0, 1, rep, 2 * rep):
        ok, _ = joint(bs, hs, r)
        require(not ok, 'terminal zero fibre')
say('terminal repetitions retain the exact-zero fibre')
output_stem.with_suffix('.out.txt').write_text('\n'.join(out) + '\n')
