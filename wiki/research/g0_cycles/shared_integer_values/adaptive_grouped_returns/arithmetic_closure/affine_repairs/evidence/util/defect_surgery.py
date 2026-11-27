"""Try one and two disjoint halving transfers to absorb the forcing-seven defect.

Every trial is a literal unit word at the same half counts. Success means its
closing numerator is congruent to that of B(X) modulo D, not just modulo a
selected prime. The scan of two transfers uses an ordered interval-sum table.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3] / 'matched_paths/evidence'
sys.path.insert(0,str(ROOT))
from util.sources import physical, need, domain


def numerator(es):
    c = s = 0
    for e in es:
        c = 3*c+2**s
        s += e
    return c


def setup(word):
    row = physical(word)
    k, e, d, c = row['k'], row['e'], int(row['d']), int(row['c'])
    # The same actual source from B=x_(k-1) to z=x_(2k-2), then exponent four.
    es = row['es'][k-1:2*k-2]+[4]
    need(len(es)==k and sum(es)==e, 'literal repaired half counts')
    cb = (4*c+d)//3
    defect = 6*2**(e-4)
    need(3*cb==4*c+d and numerator(es)==cb-defect,'literal boundary replacement')
    weights = []
    s = 0
    for j, f in enumerate(es):
        weights.append(3**(k-1-j)*2**s)
        s += f
    # P[v]-P[u] is the sum of weights j=u+1,...,v.
    prefix = [0]
    for weight in weights[1:]:
        prefix.append(prefix[-1]+weight)
    return row,es,d,cb,defect,prefix
