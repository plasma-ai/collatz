"""First test of integer gap seeds stripped of powers of both 2 and 3."""
from pathlib import Path
HERE = Path(__file__).resolve().parents[1] / 'assets'
import json
from pathlib import Path
from fractions import Fraction as Q
from math import gcd
from centred import oddpart, orbit, source

def test(w):
    xs, d = source(w)
    K = len(w)
    M = max(xs)
    records = []
    for i in range(K):
        for j in range(i):
            z, a = oddpart(abs(xs[i] - xs[j]))
            b = 0
            while z % 3 == 0:
                z //= 3
                b += 1
            seq, v, t = orbit(z, 3, d, 5000)
            rec = dict(i=i, j=j, v2=a, v3=b, seed=str(Q(z, d)))
            if t is None:
                rec.update(status='cap')
            else:
                cyc = seq[t:]
                word = v[t:]
                q = d // gcd(d, cyc[0])
                rec.update(transient=t, word=word, period=len(word), conductor=q, maximum=str(Q(max(cyc), d)), rank_down=len(word) > 1 and (len(word), max(cyc)) < (K, M))
            records.append(rec)
    return records

def main():
    out = {}
    for name, w in (('prime', (1,) * 12 + (2, 3, 7)), ('terminal', (1, 1, 1, 1, 1, 3, 2, 1, 2, 1, 2, 1, 2, 1, 4)), ('alpha', (1, 1, 1, 2, 1, 3, 1, 1, 2, 3)), ('native5', (1, 2, 2))):
        r = test(w)
        out[name] = r
        pass
        targets = {}
        for a in r:
            if a.get('rank_down'):
                key = (a['period'], a['maximum'])
                targets.setdefault(key, a)
        for a in targets.values():
            pass
    pass
    return out
