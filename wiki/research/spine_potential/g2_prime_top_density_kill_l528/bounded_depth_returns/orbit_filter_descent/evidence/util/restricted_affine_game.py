"""First test of a source-conditioned profile repair: bounded 5-runs."""
from collections import defaultdict, deque
from math import gcd
import json
import time
from .adaptive_affine_game import graph, paid, residues, slopes, verify_edge, words



def trim(adj,maxrun):
    reverse=defaultdict(list)
    for source in adj:
        for d in (2,5):
            for target in adj[source].get(d,{}):
                reverse[target].append((source,d))
    states={(v,h) for v in adj for h in range(maxrun+1)}
    allowed={h:(2,5) if h<maxrun else (2,) for h in range(maxrun+1)}
    counts={(v,h,d):len(adj[v].get(d,{})) for v,h in states for d in allowed[h]}
    dead={(v,h) for v,h in states if any(counts[v,h,d]==0 for d in allowed[h])}
    queue=deque(dead)
    while queue:
        vertex,h=queue.popleft()
        for source,d in reverse[vertex]:
            source_h=range(maxrun+1) if d==2 and h==0 else ([h-1] if d==5 and h else [])
            for prev in source_h:
                counts[source,prev,d]-=1
                if (source,prev) not in dead and counts[source,prev,d]==0:
                    dead.add((source,prev))
                    queue.append((source,prev))
    return states-dead


def run(q,maxrun,bound=64,offset_bound=20,verbose=False):
    start=time.monotonic()
    rows=[]
    coverage={r:set() for r in (2,5)}
    total_live=0
    for core in range(1,bound*q+1):
        if gcd(core,6)!=1:
            continue
        ps=slopes(core,bound*q)
        _,adj,_=graph(q,(2,5),ps,-offset_bound*q,-q)
        live=trim(adj,maxrun)
        total_live+=len(live)
        initial=[]
        for (p,b),h in sorted(live):
            previous=2 if h==0 else (5 if h==1 else None)
            if previous is not None and paid(q,p,b,previous):
                rr=residues(q,p,b)
                coverage[previous].update(rr)
                initial.append(dict(state=[p,b],run=h,previous=previous,residues=rr))
        if initial:
            reachable={(tuple(row['state']),row['run']) for row in initial}
            queue=deque(reachable)
            strategy={}
            while queue:
                state,h=queue.popleft()
                row={}
                for d in ((2,5) if h<maxrun else (2,)):
                    hh=0 if d==2 else h+1
                    target=next(v for v in adj[state][d] if (v,hh) in live)
                    counts=adj[state][d][target]
                    verify_edge(q,d,state,target,counts)
                    row[str(d)]=dict(target=[target,hh],word=words(counts[0],counts[1])[counts[2]])
                    if (target,hh) not in reachable:
                        reachable.add((target,hh))
                        queue.append((target,hh))
                strategy[str((state,h))]=row
            rows.append(dict(core=core,live=len(live),initial=initial,strategy=strategy))
            if verbose:
                print(json.dumps(dict(core=core,live=len(live),paid=len(initial),
                                      reachable=len(reachable),coverage={str(k):sorted(v) for k,v in coverage.items()})),flush=True)
    return dict(q=q,maxrun=maxrun,bound=bound,offset_bound=offset_bound,
                live=total_live,coverage={str(k):sorted(v) for k,v in coverage.items()},
                rows=rows,seconds=time.monotonic()-start)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--q',type=int,default=17)
    ap.add_argument('--maxrun',type=int,default=1)
    ap.add_argument('--bound',type=int,default=64)
    ap.add_argument('--offset-bound',type=int,default=20)
    args=ap.parse_args()
    out=run(args.q,args.maxrun,args.bound,args.offset_bound)
    path=HERE/f'restricted_q{args.q}_run{args.maxrun}_a{args.bound}_b{args.offset_bound}.json'
    path.write_text(json.dumps(out,indent=2)+'\n')
    if verbose:
        print(json.dumps({k:v for k,v in out.items() if k!='rows'},indent=2))
