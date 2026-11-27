"""Continue every newly found smaller-maximum control, keeping original K."""
from pathlib import Path
HERE = Path(__file__).resolve().parents[1] / 'assets'
import json
from fractions import Fraction as Q
from pathlib import Path
from smooth_gaps import test
from centred import source

def canon(w):
    w = tuple(w)
    return min((w[i:] + w[:i] for i in range(len(w))))

def main():
    w = (1, 1, 1, 1, 1, 3, 2, 1, 2, 1, 2, 1, 2, 1, 4)
    chain = []
    original_K = len(w)
    for j in range(50):
        xs, d = source(w)
        M = Q(max(xs), d)
        rows = test(w)
        accepted = [r for r in rows if r.get('rank_down')]
        rec = dict(word=w, q=d, maximum=str(M), seeds=len(rows), closed=sum(('period' in r for r in rows)), accepted=accepted)
        chain.append(rec)
        pass
        if not accepted:
            break
        best = min(accepted, key=lambda r: (r['period'], Q(r['maximum'])))
        w = canon(best['word'])
        if not (len(w), Q(best['maximum'])) < (len(xs), M):
            raise ValueError("(len(w), Q(best['maximum'])) < (len(xs), M)")
        if not len(w) <= original_K:
            raise ValueError('len(w) <= original_K')
    else:
        raise ValueError('chain cap reached')
    pass
    base = (1, 2, 1, 2, 2) * 3
    f = (2, 1) + base[2:]
    ys, q = source(f)
    if not (len(ys) == 15 and q == 2428309):
        raise ValueError('len(ys) == 15 and q == 2428309')
    if not Q(max(ys), q) < Q(chain[-1]['maximum']):
        raise ValueError("Q(max(ys), q) < Q(chain[-1]['maximum'])")
    lower = dict(word=f, q=q, minimum=str(Q(min(ys), q)), maximum=str(Q(max(ys), q)), purpose='A lower native target exists although the finite seed family misses it.')
    pass
    return (chain, lower)
