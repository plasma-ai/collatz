"""First test: long thin words, local traps, and complete certificates."""
from source_core import require
from pathlib import Path
output_stem = Path(__file__).resolve().parents[1] / 'output' / Path(__file__).stem
output_stem.parent.mkdir(parents=True, exist_ok=True)
from source_core import *
from itertools import product
from math import gcd
from random import Random
from pathlib import Path
import json
rng = Random(963302)
data = []
out = []

def say(*args):
    s = ' '.join(map(str, args))
    print(s, flush=True)
    out.append(s)
for K in (40, 41, 53, 60, 80, 100, 120):
    for sample in range(2):
        w = random_word(rng, K)
        for m in (3, 4):
            cuts = [i * K // m for i in range(m)] + [K]
            bs = [block(w[cuts[i]:cuts[i + 1]]) for i in range(m)]
            records = []
            for i, u in enumerate(bs):
                v = bs[(i + 1) % m]
                uv = cat(u, v)
                mod = 2 ** (v.a + 1)
                best = None
                for h, hn in product(range(1, 32, 2), repeat=2):
                    c = (hn * v.cls(v.a + 1) - h * uv.cls(v.a + 1)) % mod
                    absolute = abs(centered(c, mod))
                    if best is None or absolute < best[0]:
                        best = (absolute, h, hn)
                records.append(dict(i=i, positive=uv.D > 0, gcd=gcd(uv.D, uv.b), conductor=uv.D, mod=mod, best=best))
            options = [range(1, 32, 2)] * m
            count = 0
            found = None
            most_trapped = 0
            min_spread = None
            trapped_gcds = []
            for hs in product(*options):
                if any((u.Q * hs[(i + 1) % m] >= u.T * hs[i] for i, u in enumerate(bs))):
                    continue
                c = cert(bs, hs)
                count += 1
                R = c['spread']
                trapped = [abs(centered(e['c'], e['mod'])) <= R for e in c['edges']]
                most_trapped = max(most_trapped, sum(trapped))
                if all(trapped):
                    trapped_gcds.append([r['gcd'] for r in records])
                if c['ok'] and found is None:
                    found = hs
                if min_spread is None or R < min_spread:
                    min_spread = R
            row = dict(K=K, A=sum(w), sample=sample, m=m, word=w, boundaries=cuts, local=records, contracting=count, certificate=found, most_trapped=most_trapped, all_trapped=len(trapped_gcds), all_trapped_gcds=trapped_gcds[:1], min_spread=str(min_spread))
            data.append(row)
            say('K', K, 'sample', sample, 'm', m, 'contract', count, 'cert', found, 'traps', most_trapped, 'alltrapped', len(trapped_gcds), 'gcds', [r['gcd'] for r in records], 'positive', [r['positive'] for r in records])
prefix, xs = orbit(313, 29)
tail = (1,) * 10 + (8,)
w = prefix + tail
require(len(w) == 40 and sum(w) == (3 ** 40).bit_length(), 'thin embedding')
u, v = (block(prefix[:14]), block(prefix[14:]))
bs = [u, v, block(tail)]
found = []
traps = []
for hs in product(range(1, 32, 2), repeat=3):
    c = cert(bs, hs)
    if c is None:
        continue
    e = c['edges'][0]
    lift = hs[1] * xs[14] - hs[0] * xs[0]
    require(centered(e['c'], e['mod']) == lift, ('embedded path', hs))
    if abs(lift) <= c['spread']:
        traps.append((hs, str(c['spread']), lift, c['ok']))
    if c['ok']:
        found.append(hs)
say('embedded 313 thin K40 A64: local gcd', gcd(cat(u, v).D, cat(u, v).b), 'source D', block(w).D, 'gcd', gcd(block(w).D, block(w).b), 'trapped edges with contraction', len(traps), 'sample', traps[:3], 'certs', len(found), 'first', found[:1])
data.append(dict(embedded_word=w, trap_samples=traps[:3], certs=found[:3]))
output_stem.with_suffix('.out.txt').write_text('\n'.join(out) + '\n')
output_stem.with_suffix('.json').write_text(json.dumps(data, indent=2) + '\n')
