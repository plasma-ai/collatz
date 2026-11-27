"""Exact mathematical helpers; invoked by the owning evidence entry point."""
import json


from math import gcd


from pathlib import Path


from word_core import comps, Cw, prim


from empty_classes import splices


def blocks(k,cap,alphabet):
    out=[(0,0,())]
    for j in range(k):
        fresh=[]
        for s,c,w in out:
            cn=3*c+2**s
            for e in range(1,min(alphabet,cap-s-(k-j-1))+1):
                fresh.append((s+e,cn,w+(e,)))
        out=fresh
    return out


def first_fold(k,a,q):
    for w in comps(a,k):
        c=Cw(w)
        if c%q==0:
            return dict(word=w,root=c//q)
    return None


def run(klo,khi,alphabet):
    rows=[]
    for k in range(klo,khi+1):
        a=k+1
        while 2**a<=3**k:
            a+=1
        if gcd(k,a)!=1:
            continue
        D0,E=2**a-3**k,2**a+3**k
        D=D0*E
        bysum={}
        for s,c,w in blocks(k,2*a-k,alphabet):
            bysum.setdefault(s,[]).append((c,w))
        seen=set()
        cache={}
        candidates=[]
        counts=dict(matches=0,primitive=0,above_b=0,foldless=0)
        for s,us in bysum.items():
            if 2*a-s not in bysum:
                continue
            index={}
            for cu,u in us:
                index.setdefault(cu%E,[]).append((cu,u))
            mul=pow(2,s-a,E)
            for cv,v in bysum[2*a-s]:
                for cu,u in index.get(mul*cv%E,[]):
                    if u==v:
                        continue
                    counts['matches']+=1
                    w=u+v
                    if prim(list(w))!=2*k:
                        continue
                    C=3**k*cu+2**s*cv
                    if C%E:
                        raise RuntimeError('join identity')
                    native_gcd=gcd(D,C)
                    b=D//native_gcd
                    nums=[]
                    n=C
                    for e in w:
                        nums.append(n)
                        n=(3*n+D)//2**e
                    if n!=C:
                        raise RuntimeError('literal seam')
                    key=(b,min(nums)//native_gcd)
                    if key in seen:
                        continue
                    seen.add(key)
                    counts['primitive']+=1
                    if min(nums)<=D:
                        continue
                    counts['above_b']+=1
                    xs=[n//native_gcd for n in nums]
                    q=D0//b
                    if q not in cache:
                        cache[q]=first_fold(k,a,q)
                    if cache[q] is not None:
                        continue
                    counts['foldless']+=1
                    hit=splices(w,xs)
                    record=dict(k=k,a=a,K=2*k,A=2*a,b=b,q=q,D0=D0,E=E,word=w,
                                phases=xs,root=xs[0],minimum=min(xs),maximum=max(xs),splices=hit)
                    candidates.append(record)
                    print('foldless join',k,a,b,min(xs),'splices',len(hit),flush=True)
                    if not hit:
                        rows.append(dict(k=k,a=a,counts=counts,candidates=candidates))
                        return dict(rows=rows,counterexample=record,stop='H refuted in native domain')
        rows.append(dict(k=k,a=a,counts=counts,candidates=candidates))
        print('join',k,a,counts,flush=True)
    return dict(rows=rows,counterexample=None,stop='declared join scope exhausted')
