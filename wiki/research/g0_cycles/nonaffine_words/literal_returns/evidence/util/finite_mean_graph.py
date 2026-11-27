"""First test of finite, source-only mean graphs. No trajectory cutoffs.

Each vertex is an odd integer nearest a mean of two distinct source phases.
Its only possible edge is the actual native odd-map edge, if that image is
another vertex. Every accepted cycle is checked for original primitive rank.
No uniform closure or matching theorem is assumed.
"""
import json
import sys
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path

SHARED = Path(__file__).resolve().parents[3] / 'positive_convolution/evidence/util'
sys.path.insert(0, str(SHARED))
from convolution import literal, canonical


def require(p, msg):
    if not p:
        raise ArithmeticError(msg)


def edge(x, m, d):
    y, e = m*x+d, 0
    require(y != 0, 'nonzero successor numerator')
    while y % 2 == 0:
        y //= 2
        e += 1
    require(e > 0 and y % 2, 'literal odd row')
    return y, e


def matching(cycle, witnesses):
    """Find disjoint source pairs, one for each cycle phase."""
    order = sorted(cycle, key=lambda y: len(witnesses[y]))
    ans = []

    def rec(at, used):
        if at == len(order):
            return True
        y = order[at]
        for i,j,r in witnesses[y]:
            mask = (1 << i) | (1 << j)
            if not mask & used:
                ans.append((y,i,j,r))
                if rec(at+1, used | mask):
                    return True
                ans.pop()
        return False

    return list(ans) if rec(0,0) else None


def run(name, word, m=3, d=1):
    source_q = literal(word, m, d)
    require(all(x.denominator == 1 for x in source_q), 'native integer source')
    X = tuple(map(int, source_q))
    K, M = len(X), max(X)
    witnesses = defaultdict(list)
    for i,j in combinations(range(K), 2):
        mu = (X[i]+X[j])//2
        for r in ((0,) if mu % 2 else (-1,1)):
            y = mu+r
            require(min(X) <= y <= M, 'integer midpoint interval')
            witnesses[y].append((i,j,r))
    graph = {x: edge(x,m,d)[0] for x in witnesses}
    done, cycles = set(), {}
    for seed in witnesses:
        path, pos, x = [], {}, seed
        while x in graph and x not in done and x not in pos:
            pos[x] = len(path)
            path.append(x)
            x = graph[x]
        if x in pos:
            cycle = canonical(tuple(path[pos[x]:]))
            require(len(set(cycle)) == len(cycle), 'actual primitive traversal')
            w = tuple(edge(y,m,d)[1] for y in cycle)
            require(literal(w,m,d) == cycle, 'full fixed point reconstruction')
            match = matching(cycle,witnesses)
            if match:
                require(2*len(cycle) <= K, 'matching forces primitive count loss')
                for y,i,j,r in match:
                    require(2*(y-r)-X[j] == X[i], 'decorated inverse source phase')
            cycles[cycle] = {'word':w,'strict_original_rank':(len(cycle),max(cycle)) < (K,M),
                             'nonconstant':len(cycle)>1,'disjoint_pairs':match}
        done.update(path)
    out = {'name':name,'source':word,'m':m,'d':d,'K':K,'maximum':M,
           'vertices':len(graph),'internal_edges':sum(y in graph for y in graph.values()),
           'cycles':[dict(phases=c,**v) for c,v in cycles.items()]}
    return out


SOURCES = [
    ('unit_fixed', (2,),3,1),
    ('minus5',(1,2),3,-1),
    ('minus17',(1,1,1,2,1,1,4),3,-1),
    ('negative_unit5',(1,2),3,1),
    ('negative_unit17',(1,1,1,2,1,1,4),3,1),
    ('five13',(1,1,5),5,1),
    ('five17',(1,3,3),5,1),
    ('forcing5_low',(1,2,2),3,5),
    ('forcing5_high',(1,1,3),3,5),
    ('denominator13_native',(1,2,1,2,2),3,13),
    ('forcing59',(1,1,3,1,3,1),3,59),
    ('forcing83',(1,1,2,1,1,3,3,4,1,2,1,1,1,2),3,83),
    ('forcing295',(1,1,2,2,1,3),3,295),
    ('prime186793_native',(1,)*12+(2,3,7),3,2428309),
]

if __name__ == '__main__':
    result = [run(*row) for row in SOURCES]
    w83 = next(row[1] for row in SOURCES if row[0]=='forcing83')
    X83 = tuple(map(int,literal(w83,3,83)))
    means83 = set()
    for i,j in combinations(range(len(X83)),2):
        mu = (X83[i]+X83[j])//2
        means83.update((mu,) if mu%2 else (mu-1,mu+1))
    require(403 in means83 and 323 not in means83 and edge(403,3,83)[0]==323,
            'exact failure of mean-set invariance')
    x,values = 27,[]
    while x != 1:
        require(len(values)<100, 'finite ordinary counterexample must terminate')
        values.append(x)
        x,_ = edge(x,3,1)
    require(len(values)==41 and max(values)==3077,
            'crossing a finite value cap need not mean unboundedness')
    output = Path(__file__).resolve().parents[1] / 'output'
    output.mkdir(exist_ok=True)
    (output / (Path(__file__).stem+'.json')).write_text(json.dumps(result,indent=2)+'\n')
    for row in result:
        print(json.dumps(row),flush=True)
