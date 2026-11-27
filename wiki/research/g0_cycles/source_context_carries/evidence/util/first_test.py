from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path

from core import excursion, need, rank, row, source, strip, valuation

HERE = Path(__file__).resolve().parent.parent


def analyze(word, label):
    c, xs, D, G = source(word)
    R = rank(word)
    seeds, fates, links = {}, {}, []
    for i, j in combinations(range(len(word)), 2):
        d, a, b = strip(xs[i]-xs[j])
        seeds.setdefault(d, []).append((i,j))
        e, f = word[i], word[j]
        xx, yy = xs[(i+1)%len(word)], xs[(j+1)%len(word)]
        need(2**e*xx-2**f*yy == 3*(xs[i]-xs[j]), "pair transport")
        dn, an, bn = strip(xx-yy)
        if e == f:
            need(d == dn and an == a-e and bn == b+1, "equal-letter transport")
        else:
            need(a == min(e,f), "unequal-letter valuation")
        links.append(dict(pair=[i,j], exponents=[e,f], d=d, successor_core=dn,
                          v2=a,v3=b, equal=e==f))
    for d in seeds:
        fates[d] = excursion(d,c,R,5000)
    out = dict(label=label, word=word, c=c, G=G, rank=R,
               min_ratio=str(Fraction(min(xs),c)), distinct_seeds=len(seeds),
               counts=dict(Counter(r['kind'] for r in fates.values())),
               links=links, seeds=[dict(d=d, pairs=seeds[d], **fates[d]) for d in seeds])
    print(label, {k:out[k] for k in ['c','G','rank','min_ratio','distinct_seeds','counts']},flush=True)
    return out


def main():
    cases = [('guard17',[1]*7+[2]*10),('native5',[1,2,2]),
             ('native13',[1,1,2,2,2]),('nonbinary5',[1,1,3]),
             ('high_transport',[3,2,1,1,1,1,4,1,1])]
    data=[analyze(w,label) for label,w in cases]
    return data
