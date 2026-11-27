"""Exact arbitrary-clock phase graph after the mod-19 offset-cycle test.

Each slope is a positive integer <= bound. A depth-two offset lies on
the sole admissible negative cycle, -5,-7,-10. A depth-five offset is
an integer predecessor of that cycle and must pay three odd predecessors
at the original source. Output clocks are fixed by multiplier equality,
not bounded by a chosen cutoff. State is (preceding depth, residue phase).
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
import time



def valuation(x,p):
    count=0
    while x%p==0:
        x//=p
        count+=1
    return count


@lru_cache(None)
def words(length, odds):
    if not 0 <= odds <= length:
        return {}
    result={}
    for places in combinations(range(length),odds):
        bits=tuple(int(i in places) for i in range(length))
        carry=0
        for k,b in enumerate(bits):
            if b:
                carry=3*carry+(1 << k)
        result[carry]=''.join(map(str,bits))
    return result


def profile(a,b,d):
    length=d+1+valuation(a,2)-valuation(b,2)
    odds=d+valuation(b,3)-valuation(a,3)
    if not 0 <= odds <= length:
        return None
    if F(b,a)*F(3**d,2**(d+1)) != F(3**odds,2**length):
        return None
    return length,odds


def edge(u,v,d):
    a,b=u
    c,e=v
    counts=profile(a,c,d)
    if counts is None:
        return None
    length,odds=counts
    deposit=(1 << length)*(F(c*(2**(d-2)-3**(d-2)),2**(d+1))+e)-3**odds*b
    return words(length,odds).get(deposit)


def candidates(bound):
    twos=[(a,b) for a in range(1,bound+1) for b in (-10,-7,-5)]
    fives=set()
    for a,(c,e) in product(range(1,bound+1),twos):
        counts=profile(a,c,2)
        if counts is None:
            continue
        length,odds=counts
        for carry in words(length,odds):
            b=F((1 << length)*e-carry,3**odds)
            if b.denominator==1 and (a+8*b+8)%27==0:
                fives.add((a,int(b)))
    return twos,sorted(fives)


def run(bound=31):
    start=time.monotonic()
    two,five=candidates(bound)
    vertices=list(product(two,five))
    allmaps=set(two+five)
    relations={d:{u:{v:edge(u,v,d) for v in target if edge(u,v,d) is not None}
                  for u in allmaps}
               for d,target in ((2,two),(5,five))}
    adj={}
    for vertex in vertices:
        u,v=vertex
        ss2=set(relations[2][u]) & set(relations[2][v])
        ss5=set(relations[5][u]) & set(relations[5][v])
        adj[vertex]=set(product(ss2,ss5))
    original_edges=sum(map(len,adj.values()))
    live=set(vertices)
    while True:
        nextlive={v for v in live if adj[v]&live}
        if nextlive==live:
            break
        live=nextlive
    adj={v:adj[v]&live for v in live}
    # A state phase closes after eighteen inputs, regardless of their depths.
    closed=[]
    for initial in sorted(live):
        paths={initial:[initial]}
        for _ in range(18):
            nxt={}
            for vertex,path in paths.items():
                for target in adj[vertex]:
                    nxt.setdefault(target,path+[target])
            paths=nxt
        if initial in paths:
            closed.append(paths[initial])
    witnesses=[]
    for path in closed[:8]:
        rows=[]
        for v,w in zip(path,path[1:]):
            row=dict(source=v,target=w,words={})
            for r,u in zip((2,5),v):
                for d,z in zip((2,5),w):
                    word=edge(u,z,d)
                    if word is None:
                        raise RuntimeError('literal edge witness')
                    row['words'][str((r,d))]=word
            rows.append(row)
        witnesses.append(rows)
    return dict(bound=bound,depth2_candidates=len(two),depth5_candidates=five,
                vertices=len(vertices),edges=original_edges,live=len(live),
                live_vertices=sorted(live),period18_vertices=len(closed),
                witnesses=witnesses,seconds=time.monotonic()-start)


if __name__=='__main__':
    bound=int(sys.argv[1]) if len(sys.argv)>1 else 31
    out=run(bound)
    (HERE/f'residue_clock_graph_{bound}.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='witnesses'},indent=2))
