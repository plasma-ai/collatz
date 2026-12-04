"""Test the exact proposed implication before using it in a descent."""
from source_core import require
from pathlib import Path
output_stem = Path(__file__).resolve().parents[1] / 'output' / Path(__file__).stem
output_stem.parent.mkdir(parents=True, exist_ok=True)
from source_core import *
from math import gcd
from itertools import product
import json
from pathlib import Path
out = []

def say(*s):
    line = ' '.join(map(str, s))
    out.append(line)
    print(line, flush=True)
from relative_core import certificate
checked = 0
for k in range(2, 7):
    a = (3 ** k).bit_length()
    for w in compositions(a, k):
        for j in range(1, k):
            u, v = (block(w[:j]), block(w[j:]))
            for h, hn in product((1, 3, 5), repeat=2):
                new = cert([u, v], [h, hn])
                old = certificate(list(w), [0, j], [h, hn], 1)
                require((new is not None) == old['contract'], ('contract', w, j, h, hn))
                if new is not None:
                    require(new['ok'] == old['sharp'], ('sharp', w, j, h, hn))
                    require(new['hi'] - new['lo'] == old['sharp_gap'], ('gap', w, j, h, hn))
                checked += 1
say('independent core matches:', checked)
witness = None
for k in range(2, 9):
    if witness:
        break
    a = (3 ** k).bit_length()
    for w in compositions(a, k):
        if witness:
            break
        for j in range(1, k):
            if witness:
                break
            u, v = (block(w[:j]), block(w[j:]))
            for h, hn in product(range(1, 20, 2), repeat=2):
                c = cert([u, v], [h, hn])
                if c is None or c['ok']:
                    continue
                delta = hn * cat(v, u).fixed - h * cat(u, v).fixed
                if delta <= 0:
                    continue
                e0, e1 = c['edges']
                l0, l1 = (e0['pos'], -e1['neg'])
                threshold = (e0['al'] * l0 + e1['al'] * l1) / (e0['al'] + e1['al'])
                require(delta >= threshold, ('threshold', w, j, h, hn))
                if max(l0, l1) > delta:
                    witness = (w, j, h, hn, str(delta), l0, l1, str(threshold), str(c['hi'] - c['lo']))
                    break
say('false both-truncations equivalence:', witness)
require(witness is not None, 'counterexample not found')
for n, k in [(165, 17), (313, 29), (63, 34)]:
    w, xs = orbit(n, k)
    j = k // 2
    u, v = (block(w[:j]), block(w[j:]))
    uv = cat(u, v)
    mod = 2 ** (v.a + 1)
    maximum = 0
    vals = []
    for h, hn in product(range(1, 32, 2), repeat=2):
        delta = hn * cat(v, u).fixed - h * uv.fixed
        residue = delta.numerator * pow(delta.denominator, -1, mod) % mod
        lifted = hn * xs[j] - h * xs[0]
        require(residue == lifted % mod, ('path residue', n, k, h, hn))
        if abs(lifted) < mod / 2:
            require(centered(residue, mod) == lifted, 'unwrapped lift')
        maximum = max(maximum, abs(lifted))
        vals.append(delta)
    say('all 256 weights path trap', n, k, 'split', j, 'D', uv.D, 'gcd', gcd(uv.D, uv.b), 'M', mod, 'maxlift', maximum, 'allnonintegral', all((x.denominator > 1 for x in vals)))
output_stem.with_suffix('.out.txt').write_text('\n'.join(out) + '\n')
