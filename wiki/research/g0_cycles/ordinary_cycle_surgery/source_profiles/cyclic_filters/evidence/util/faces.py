"""Complete complementary-face joins for six fixed changed-forcing controls.

Every old source-two edge is a target one. All remaining exponents are
positive, with the unchanged total. This is a finite first test only.
Checks remain active under -O. No external packages or floating point.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb, gcd
from pathlib import Path
import json
from .core import numerators, primitive, need

FIXTURES = {
    'E29': (1,1,1,1,1,2,2,2,1,2,1,2,2,2,1,2,2,1,2,2,1,2,2,2,1,1,2,2,2),
    'E17': (1,1,1,2,2,2,2,2,1,2,1,2,1,2,1,2,2),
    'E10': (1,1,1,1,2,2,2,2,2,2),
    'E20': (1,1,1,1,2,2,2,2,1,1,2,2,2,2,1,1,2,2,2,2),
    'E3': (1,2,2),
    'E5': (1,2,1,2,2),
}


def weak_compositions(total, parts):
    if parts == 0:
        if total == 0:
            yield ()
    elif parts == 1:
        yield (total,)
    else:
        for t in range(total + 1):
            for rest in weak_compositions(total - t, parts - 1):
                yield (t,) + rest


def half_rows(e, extra, mod):
    p = e.count(1)
    for c in weak_compositions(extra, p):
        it = iter(c)
        f = tuple(1 + next(it) if a == 1 else 1 for a in e)
        power, rho = 1, 0
        for i, a in enumerate(f):
            rho += 3 ** (len(f)-1-i) * power
            power <<= a
        yield rho % mod, f


def scan(name, e):
    K, A = len(e), sum(e)
    need(primitive(e)==tuple(e), 'source primitive before rank comparison')
    b2, O = e.count(2), e.count(1)
    ns, D = numerators(e)
    G = gcd(D, ns[0])
    b = D // G
    xs = [b*n//D for n in ns]
    need(D > 0 and 0 < O < b2, 'binary strict rank domain')
    need(all(b*n % D == 0 for n in ns), 'actual integer source')
    # Balance numbers of variable sites; do not throw away any composition.
    cut = min(range(1,K), key=lambda m: (abs(e[:m].count(1)-e[m:].count(1)),abs(2*m-K)))
    ep, eq = e[:cut], e[cut:]
    expected = comb(b2+O-1, O-1)
    tested, accepted, primitive_ranks = 0, 0, defaultdict(int)
    witnesses = []
    residues = []
    for u in range(b2+1):
        v = b2-u
        right = defaultdict(list)
        nr = 0
        for r, word in half_rows(eq, v, G):
            right[r].append(word)
            nr += 1
        np = 0
        matches = 0
        factor = (-pow(3,K-cut,G)*pow(pow(2,cut+u,G),-1,G)) % G if G != 1 else 0
        for r, wp in half_rows(ep, u, G):
            np += 1
            for wq in right.get(factor*r % G, ()):
                f = wp+wq
                nt, Dt = numerators(f)
                need(Dt == D and sum(f)==A and min(f)>=1, 'target counts and legality')
                need(all(f[i]==1 for i,a in enumerate(e) if a==2), 'all old twos removed')
                need(all(b*n % D == 0 for n in nt), 'full target admission')
                ys = [b*n//D for n in nt]
                fp = primitive(f)
                rank = (sum(fp)-len(fp), sum(a>1 for a in fp))
                need(rank < (b2,b2), 'strict original primitive rank')
                primitive_ranks[str(rank)] += 1
                accepted += 1
                matches += 1
                # Retain only representative extrema, then replay them below.
                item = dict(word=f,states=ys,rank=rank,minimum=min(ys),maximum=max(ys))
                if len(witnesses)<5:
                    witnesses.append(item)
                else:
                    best = min(witnesses,key=lambda z:(z['minimum'],z['maximum'],z['word']))
                    if (item['minimum'],item['maximum'],item['word']) < (best['minimum'],best['maximum'],best['word']):
                        witnesses[-1]=item
        tested += np*nr
        residues.append(dict(prefix_extra=u,prefix_rows=np,suffix_rows=nr,matches=matches))
    need(tested==expected, 'complete composition-face accounting')
    for w in witnesses:
        f, ys = w['word'],w['states']
        need(all(3*ys[i]+b == 2**f[i]*ys[(i+1)%K] for i in range(K)), 'literal witness complete seam')
        need(all(y>0 and y%2 for y in ys), 'positive odd target')
    return dict(name=name,source=e,K=K,A=A,G=G,D=D,forcing=b,
                source_min=min(xs),source_max=max(xs),cut=cut,
                total_face=expected,joined=tested,admitted=accepted,
                primitive_ranks=dict(primitive_ranks),by_total=residues,witnesses=witnesses)
