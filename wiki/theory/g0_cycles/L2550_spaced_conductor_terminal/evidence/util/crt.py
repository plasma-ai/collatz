"""First CRT test on the balanced terminal, and exact ordinary controls."""
import json
import sys
from collections import Counter
from fractions import Fraction as Q
from math import gcd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[6] / 'wiki/research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/evidence'))
from util.seed_orbits import base_pairs, direct_numerators, saturated_numerators, classify
from util.seed_probes import CONTROLS, literal
from terminal import balanced


def probe(name, w, m, forcing, bounded=False):
    X = literal(w, m, forcing)
    q = X[0].denominator
    M = max(map(abs, X))
    aa, bb = base_pairs(X)
    akeys, bkeys = sorted(aa, key=abs), sorted(bb, key=abs)
    if bounded:
        akeys, bkeys = akeys[:128], bkeys[:64]
    seeds = {}
    pairs = 0
    skipped = 0
    for A in akeys:
        for B in bkeys:
            if gcd(B,q) != 1:
                skipped += 1
                continue
            pairs += 1
            nums = direct_numerators(A,B,q,65) if bounded else saturated_numerators(A,B,q)[0]
            for n in nums:
                y = Q(n,q) * (1 if X[0] > 0 else -1)
                if y.denominator != 1:
                    raise AssertionError('whole conductor cancellation')
                if abs(y) < M:
                    seeds.setdefault(y, dict(A=A,B=B,products=aa[A],gap=bb[B]))
    kinds = Counter()
    examples = {}
    for y in sorted(seeds):
        row = classify(y,m,forcing,M,len(w))
        # The held classifier uses period > 1; here "nontrivial" must also
        # exclude the 5x+1 cycle (1,3), which has period two.
        kind = row['kind']
        if 'cycle' in row and any(abs(Q(z)) == 1 for z in row['cycle']):
            kind = 'trivial_return'
        kinds[kind] += 1
        examples.setdefault(kind, dict(seed=str(y),result=row,origin=seeds[y]))
    out = dict(name=name,word=w,m=m,forcing=forcing,q=q,maximum=str(M),
               full_base_counts=[len(aa),len(bb)],tested_base_counts=[len(akeys),len(bkeys)],
               admissible_pairs=pairs,nonunit_pairs=skipped,
               heights='0..64' if bounded else 'all (exact residue orbit)',
               seeds=[str(y) for y in sorted(seeds)],classification=dict(kinds),examples=examples)
    print(name,'bases',out['full_base_counts'],'tested',pairs,'seeds',len(seeds),'classes',dict(kinds),flush=True)
    return out


rows = [probe('balanced29',balanced(29,46),3,1,True)]
for name,w,m,b in CONTROLS:
    if name in ('retained','eight'):
        continue
    rows.append(probe(name,w,m,b))
(Path(__file__).resolve().parents[1] / 'output' / 'crt.json').write_text(json.dumps(rows,indent=2)+'\n')
