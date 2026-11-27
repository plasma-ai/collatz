"""First test of prefix payment once, with a changing finite affine state.

States (p,B) represent y=(p*v+B)/q. Slopes connected by edges differ
by a 2,3-unit. Input depths are adversarial; output successor is chosen
after the next depth is known. Every state in the greatest safe set has
one legal output word for each input depth. Only initial states must pay
the original odd prefix and contract its source. The later states may
have slopes above 32. This is a bounded construction test, not a complete
nonexistence theorem.
"""
from bisect import bisect_left, bisect_right
from collections import defaultdict, deque
from fractions import Fraction as F
from functools import lru_cache
from math import gcd
import json
import time

from .residue_clock_graph import profile, words



def ceildiv(a,b):
    return -((-a)//b)


@lru_cache(None)
def ordered_words(length,odds):
    return sorted(words(length,odds))


def slopes(core,bound):
    result=[]
    two=core
    while two<=bound:
        value=two
        while value<=bound:
            result.append(value)
            value*=3
        two*=2
    return sorted(result)


def residues(q,p,b):
    common=gcd(p,q)
    if b%common:
        return []
    reduced=q//common
    first=(-b//common*pow(p//common,-1,reduced))%reduced
    return [first+j*reduced for j in range(common)]


def graph(q,depths,ps,low,high):
    vertices={(p,b) for p in ps for b in range(low,high+1) if b%gcd(p,q)==0}
    adj={v:{} for v in vertices}
    reverse=defaultdict(list)
    edge_count=0
    for p in ps:
        for depth in depths:
            for pp in ps:
                counts=profile(p,pp,depth)
                if counts is None:
                    continue
                length,odds=counts
                two,three=2**length,3**odds
                shift=F(pp*(2**(depth-2)-3**(depth-2))*two,2**(depth+1))
                if shift.denominator!=1:
                    continue
                shift=int(shift)
                carries=ordered_words(length,odds)
                for b in range(low,high+1):
                    if (p,b) not in vertices:
                        continue
                    lo=ceildiv(two*low-three*b+shift,q)
                    hi=(two*high-three*b+shift)//q
                    for carry in carries[bisect_left(carries,lo):bisect_right(carries,hi)]:
                        numerator=three*b+q*carry-shift
                        if numerator%two:
                            continue
                        bb=numerator//two
                        source=(p,b)
                        target=(pp,bb)
                        if target not in adj[source].setdefault(depth,{}):
                            adj[source][depth][target]=(length,odds,carry)
                            reverse[target].append((source,depth))
                            edge_count+=1
    counts={(v,d):len(adj[v].get(d,{})) for v in vertices for d in depths}
    dead={v for v in vertices if any(counts[v,d]==0 for d in depths)}
    queue=deque(dead)
    while queue:
        vertex=queue.popleft()
        for source,depth in reverse[vertex]:
            counts[source,depth]-=1
            if source not in dead and counts[source,depth]==0:
                dead.add(source)
                queue.append(source)
    live=vertices-dead
    return live,adj,edge_count


def paid(q,p,b,previous):
    if not 0<p<32*q:
        return False
    h=previous-2
    if (p+8*b+8*q)%3**h:
        return False
    slope=F(p,32*q)
    beta=slope-1+F(2,3)**h*(F(p,8*q)+F(b,q)+1)
    return (slope-1)*(2**previous-1)+beta<0


def verify_edge(q,depth,source,target,counts):
    p,b=source
    pp,bb=target
    length,odds,carry=counts
    if F(pp,p)*F(3**depth,2**(depth+1)) != F(3**odds,2**length):
        raise RuntimeError('multiplier equality')
    expected=2**length*(F(pp*(2**(depth-2)-3**(depth-2)),2**(depth+1))+bb)-3**odds*b
    if expected!=q*carry or carry not in words(length,odds):
        raise RuntimeError('literal carry equality')


def run(q=17,depths=(2,5),bound=64,offset_bound=20,core_filter=None,time_limit=120,verbose=False):
    start=time.monotonic()
    pmax=bound*q
    low,high=-offset_bound*q,-q
    rows=[]
    coverage={r:set() for r in depths}
    total_states=total_edges=total_live=0
    cores=[c for c in range(1,pmax+1) if gcd(c,6)==1]
    if core_filter is not None:
        cores=[core_filter]
    completed=True
    for core in cores:
        ps=slopes(core,pmax)
        live,adj,edges=graph(q,depths,ps,low,high)
        total_states+=len(adj)
        total_edges+=edges
        total_live+=len(live)
        initial=[]
        for p,b in sorted(live):
            for previous in depths:
                if paid(q,p,b,previous):
                    rr=residues(q,p,b)
                    initial.append(dict(state=[p,b],previous=previous,residues=rr))
                    coverage[previous].update(rr)
        if live:
            strategy={}
            for state in sorted(live):
                strategy[str(state)]={}
                for depth in depths:
                    target=next(v for v in adj[state][depth] if v in live)
                    counts=adj[state][depth][target]
                    verify_edge(q,depth,state,target,counts)
                    strategy[str(state)][str(depth)]=dict(target=target,
                        word=words(counts[0],counts[1])[counts[2]])
            row=dict(core=core,slopes=ps,live=len(live),paid=initial,strategy=strategy)
            rows.append(row)
            if verbose:
                print(json.dumps(dict(core=core,live=len(live),paid=len(initial),
                                      coverage={str(k):sorted(v) for k,v in coverage.items()})),flush=True)
        if time.monotonic()-start>time_limit:
            completed=False
            break
    out=dict(q=q,depths=depths,bound=bound,offset_bound=offset_bound,
             completed=completed,last_core=core,states=total_states,edges=total_edges,
             live=total_live,coverage={str(k):sorted(v) for k,v in coverage.items()},
             rows=rows,seconds=time.monotonic()-start)
    return out


def offline(q=17,depths=(2,5),bound=64,offset_bound=20,limit=4096,verbose=False):
    """Finite-universality first test: the initial map may see the future.

    Exact breadth-first search seeks a killing word for each initial
    residue/prefix class. A cap leaves UNKNOWN, never an absence claim.
    """
    start=time.monotonic()
    pmax=bound*q
    low,high=-offset_bound*q,-q
    adj={}
    initial={(r,s):set() for r in depths for s in range(q)}
    for core in range(1,pmax+1):
        if gcd(core,6)!=1:
            continue
        ps=slopes(core,pmax)
        _,part,_=graph(q,depths,ps,low,high)
        adj.update(part)
        for p,b in part:
            for previous in depths:
                if paid(q,p,b,previous):
                    for residue in residues(q,p,b):
                        initial[previous,residue].add((p,b))
    result=[]
    for key,first in initial.items():
        queue=deque([(frozenset(first),())])
        seen={frozenset(first)}
        killed=None
        while queue and len(seen)<=limit:
            subset,word=queue.popleft()
            if not subset:
                killed=word
                break
            for depth in depths:
                target=frozenset(t for source in subset for t in adj[source].get(depth,{}))
                if target not in seen:
                    seen.add(target)
                    queue.append((target,word+(depth,)))
        row=dict(previous=key[0],residue=key[1],initial=len(first),subsets=len(seen),
                 status='killed' if killed is not None else ('universal' if not queue else 'unknown'),
                 killing_word=killed)
        if killed is not None:
            subset=set(first)
            counts=[len(subset)]
            for depth in killed:
                subset={t for source in subset for t in adj[source].get(depth,{})}
                counts.append(len(subset))
            if subset:
                raise RuntimeError('independent killing-word replay')
            row['survivor_counts']=counts
        result.append(row)
        if verbose:
            print(json.dumps(row),flush=True)
    return dict(q=q,depths=depths,bound=bound,offset_bound=offset_bound,limit=limit,
                states=len(adj),rows=result,seconds=time.monotonic()-start)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--q',type=int,default=17)
    ap.add_argument('--depths',default='2,5')
    ap.add_argument('--bound',type=int,default=64)
    ap.add_argument('--offset-bound',type=int,default=20)
    ap.add_argument('--core',type=int)
    ap.add_argument('--time-limit',type=float,default=120)
    ap.add_argument('--offline',action='store_true')
    ap.add_argument('--subset-limit',type=int,default=4096)
    args=ap.parse_args()
    if args.offline:
        out=offline(args.q,tuple(map(int,args.depths.split(','))),args.bound,args.offset_bound,args.subset_limit)
    else:
        out=run(args.q,tuple(map(int,args.depths.split(','))),args.bound,args.offset_bound,args.core,args.time_limit)
    filename=f'adaptive_q{args.q}_d{args.depths.replace(",", "")}_a{args.bound}_b{args.offset_bound}_c{args.core}_offline{args.offline}.json'
    (HERE/filename).write_text(json.dumps(out,indent=2)+'\n')
    if verbose:
        print(json.dumps({k:v for k,v in out.items() if k!='rows'},indent=2))
