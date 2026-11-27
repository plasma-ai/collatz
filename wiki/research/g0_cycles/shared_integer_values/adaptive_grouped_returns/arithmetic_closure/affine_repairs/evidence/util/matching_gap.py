"""Test a forward/backward modulus extension against literal opposite matching.

The simple forward/backward identity is not disputed. The proposed extension
to the actual matched consumer needs a different coefficient calculation.
"""
import json
import sys
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3] / 'matched_paths/evidence'
sys.path.insert(0, str(ROOT))
from util.sources import Table, physical, need


def first_witness(word, rotate=False):
    t = Table(physical(word))
    if rotate:
        t.rotate(min(range(t.m), key=lambda i: t.ns[i]))
    c = int(t.cp[t.m])
    d_full = 2**t.sp[t.m] - 3**t.m
    common = gcd(c, d_full)
    for i in range(t.k):
        for j in range(i+1, t.k):
            cuts = (i, j, i+t.k, j+t.k)
            fwd = [(F(int(t.pp[z]), 2**t.sp[z]), F(int(t.cp[z]), 2**t.sp[z])) for z in (i, j)]
            ends = fwd + [(t.match[z][0]*u, t.match[z][0]*v+t.match[z][1]) for z, (u, v) in zip((i, j), fwd)]
            for edge in (1, 3):
                z, z2 = cuts[edge], cuts[(edge+1) % 4]
                g = t.content(z, z2)
                a = ends[(edge+1) % 4][0]-ends[edge][0]
                b = ends[(edge+1) % 4][1]-ends[edge][1]
                den = lcm(a.denominator, b.denominator)
                aa, bb = int(a*den), int(b*den)
                h = gcd(aa, g)
                old_mod = g//gcd(g, common)
                if bb % h:
                    continue
                mod = g//h
                if mod == old_mod:
                    continue
                residue = (-bb//h)*pow(aa//h, -1, mod) % mod if mod > 1 else 0
                n, q = int(t.ns[0]), int(t.q)
                need(gcd(q, mod) == 1, 'solvable matched condition is prime to q')
                need((q*residue-n) % mod == 0, 'actual matched residue is the source residue')
                return dict(word=list(word), m=t.m, k=t.k, e=t.row['e'],
                            cuts=list(cuts), edge=edge, g=g, old_mod=old_mod,
                            actual_mod=mod, actual_residue=residue,
                            coefficient=str(a), constant=str(b),
                            q_bits=q.bit_length(), source_min_floor=int(min(t.ns)//t.q),
                            q=str(q), n=str(n), full_gcd=str(common))
    return None


words = json.loads((ROOT/'assets/words.json').read_text())
out = {
    'simple': first_witness([1]),
    'actual_61': first_witness(words['coprime_contents_61'], True),
}
need(out['simple'] is not None, 'small scope counterexample retained')
need(out['actual_61'] is not None, 'source-conditioned scope counterexample retained')
target = (Path(__file__).resolve().parents[1] / 'output' / (Path(__file__).stem + '.json'))
target.write_text(json.dumps(out, indent=2)+'\n')
for label, row in out.items():
    print(label, {k: row[k] for k in ('m','cuts','edge','g','old_mod','actual_mod','actual_residue','source_min_floor')})
