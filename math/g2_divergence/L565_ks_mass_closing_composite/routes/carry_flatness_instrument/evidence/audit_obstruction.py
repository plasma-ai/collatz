#!/usr/bin/env python3
"""Refutation-first finite audit of PREFIX_COLLISION_OBSTRUCTION.md."""
import argparse, itertools, json, math, pathlib, time
from collections import defaultdict

def compositions(total,length,prefix=()):
    if length==1:
        yield prefix+(total,); return
    for x in range(1,total-length+2):
        yield from compositions(total-x,length-1,prefix+(x,))

def admissible(w):
    V=0
    for t,v in enumerate(w[:-1],1):
        V+=v
        if V<(3**t).bit_length(): return False
    return True

def address(w):
    g=len(w);E=sum(w);M=1<<(E+1);c=0;V=0
    for v in w:
        c=(3*c+(1<<V))%M;V+=v
    return (((1<<E)-c)*pow(3**g,-1,M))%M

def clipped(w,d):
    rem=d; out=[]
    for v in w:
        if v>=rem:
            out.append(rem); break
        out.append(v); rem-=v
    return tuple(out)

def partition(items,key):
    z=defaultdict(list)
    for i,w in enumerate(items):z[key(w)].append(i)
    return sorted(sorted(x) for x in z.values())

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--max-g',type=int,default=10);ap.add_argument('--max-seconds',type=float,default=180)
    a=ap.parse_args();assert a.max_g==10;start=time.monotonic();rows=[];mutation_hits=0
    for g in range(2,a.max_g+1):
        E=(3**g).bit_length();allw=list(compositions(E,g));good=[w for w in allw if admissible(w)]
        # Every composition has a barrier-good cyclic rotation.
        for w in allw:
            assert any(admissible(w[r:]+w[:r]) for r in range(g)),(g,w)
        assert len(good)*g>=len(allw)
        addrs=[address(w) for w in good];assert len(set(addrs))==len(good)
        for d in range(2,E+1):
            za=defaultdict(list);zc=defaultdict(list);zm=defaultdict(list)
            for i,w in enumerate(good):
                za[addrs[i]&((1<<d)-1)].append(i);zc[clipped(w,d)].append(i)
                zm[clipped(w,max(1,d-1))].append(i)
            assert sorted(sorted(x) for x in za.values())==sorted(sorted(x) for x in zc.values())
            mutation_hits+=int(sorted(sorted(x) for x in za.values())!=sorted(sorted(x) for x in zm.values()))
            occ=len(za);n=d-2;kmin=max(0,g+n+1-E)
            M=sum(math.comb(n,k) for k in range(kmin,min(g-1,n)+1))
            assert occ<=M
            P=sum(len(x)**2 for x in za.values());assert P*M>=len(good)**2
        rows.append({'g':g,'E':E,'all_compositions':len(allw),'K':len(good),'cycle_bound':len(allw)/g})
        if time.monotonic()-start>a.max_seconds:raise TimeoutError
    assert mutation_hits>0
    out={'audit':'PASS','rows':rows,'wrong_clip_depth_mutation_rejections':mutation_hits,'elapsed_seconds':time.monotonic()-start}
    here=pathlib.Path(__file__).resolve().parent;(here/'audit_verdict.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()
