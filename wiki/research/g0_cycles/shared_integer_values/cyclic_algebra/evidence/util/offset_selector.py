"""Witness search in actual positive 3n+q integer orbits.

All reported cycles are rechecked; search cutoffs give no negative assertion
about other seeds or periods. A cycle scaled by q is a literal unit rational
cycle, with primitive word and all original shared values retained.
"""
import sys
from math import gcd
import json,time,argparse
import flint
from common import word_data,rotate_capped,cycle_values
from member_tests import canonical,norm,core
from norm_divisibility_branch import best_division


def canonical_cycle(xs):
    at=xs.index(min(xs))
    return tuple(xs[at:]+xs[:at])


def check_cycle(xs,q):
    w=[]
    for j,x in enumerate(xs):
        v=3*x+q;e=(v&-v).bit_length()-1
        if v>>e!=xs[(j+1)%len(xs)]:raise RuntimeError('literal row')
        w.append(e)
    w=rotate_capped(w);k,e,ps,D,C=word_data(w)
    reduced_q=D//gcd(D,C)
    if reduced_q!=q:raise RuntimeError('primitive forcing')
    if any(w==w[:a]*(k//a) for a in range(1,k) if k%a==0):
        raise RuntimeError('word not primitive')
    row=dict(q=q,K=k,E=e,minimum=min(xs),word=w,D=D,G=gcd(D,C))
    if gcd(k,e)==1:
        f=flint.fmpz_poly([-2]+[0]*(k-1)+[1]);v=canonical(w)
        N=norm(v,f);row['norm']=N;row['branch']=not N%D
        if row['branch']:row['best']=best_division(v,k,e,D,f)
    else:
        p=[2**ps[k-1-i] for i in range(k)]
        f=flint.fmpz_poly([-2**e]+[0]*(k-1)+[1])
        N=core(f.resultant(flint.fmpz_poly(p)))
        row['norm']=N;row['branch']=not N%D;row['full_algebra']=True
    return row


def run(qmax,seedmax,steps=1500,bits=512,maxperiod=128):
    seen_cycles=set();retained=[];count=0;truncated=0;t0=time.monotonic()
    for q in range(5,qmax+1,2):
        if q%3==0:continue
        done=set()
        for seed in range(1,seedmax+1,2):
            if gcd(seed,q)>1 or seed in done:continue
            path=[];where={};x=seed
            while x not in where and x not in done and len(path)<steps and x.bit_length()<=bits:
                where[x]=len(path);path.append(x)
                v=3*x+q;x=v//(v&-v)
            if x in where:
                cyc=canonical_cycle(path[where[x]:])
                if (q,cyc) not in seen_cycles:
                    seen_cycles.add((q,cyc));count+=1
                    if len(cyc)<=maxperiod and min(cyc)>=5*q:
                        row=check_cycle(list(cyc),q);retained.append(row)
                        print(json.dumps(dict(cycle=row)),flush=True)
            elif x not in done:truncated+=1
            done.update(path)
    return dict(qmax=qmax,seedmax=seedmax,steps=steps,bits=bits,maxperiod=maxperiod,
                cycles=count,eligible=len(retained),truncated_paths=truncated,
                coprime_branches=sum(r['branch'] and not r.get('full_algebra') for r in retained),
                full_branches=sum(r['branch'] and r.get('full_algebra',False) for r in retained),
                seconds=round(time.monotonic()-t0,3))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--qmax',type=int,default=199)
    p.add_argument('--seedmax',type=int,default=10000);a=p.parse_args()
    print(json.dumps(dict(summary=run(a.qmax,a.seedmax))),flush=True)
