"""Exact mathematical helpers; invoked by the owning evidence entry point."""
import json


from math import gcd


from pathlib import Path


from word_core import canon, prim, Cw


def blocks(k):
    out=[(0,0,0)]
    for j in range(k):
        fresh=[]
        for s,c,mask in out:
            cn=3*c+2**s
            fresh.append((s+1,cn,mask))
            fresh.append((s+2,cn,mask|(1<<j)))
        out=fresh
    return out


def decode(k,mask):
    return [1+((mask>>i)&1) for i in range(k)]


def run():
    results=[]
    for k in range(2,19):
        a=k+1
        while 2**a<=3**k:
            a+=1
        if gcd(k,a)!=1:
            continue
        D0,E=2**a-3**k,2**a+3**k
        D=D0*E
        bs=blocks(k)
        bysum={}
        for s,c,m in bs:
            bysum.setdefault(s,[]).append((c,m))
        seen=set()
        sources=[]
        pairs=0
        for s,us in bysum.items():
            if 2*a-s not in bysum:
                continue
            index={}
            for c,m in us:
                index.setdefault(c%E,[]).append(m)
            mul=pow(2,s-a,E)
            for cv,mv in bysum[2*a-s]:
                for mu in index.get(mul*cv%E,[]):
                    if mu==mv:
                        continue
                    pairs+=1
                    w=decode(k,mu)+decode(k,mv)
                    if prim(w)!=2*k:
                        continue
                    key=canon(w)
                    if key in seen:
                        continue
                    seen.add(key)
                    C=Cw(key)
                    if C%E:
                        raise RuntimeError('two-half congruence failed')
                    b=D//gcd(D,C)
                    if D0%b or gcd(b,E)!=1:
                        raise RuntimeError('source hypotheses failed')
                    qs=D0//b
                    target=None
                    for ct,mt in bysum[a]:
                        if ct%qs==0:
                            target=decode(k,mt)
                            break
                    source_x=[b*Cw(list(key[i:]+key[:i]))//D for i in range(2*k)]
                    if min(source_x)<=b:
                        raise RuntimeError('binary above-fixed-point proof failed')
                    row=dict(k=k,a=a,b=b,q=qs,word=key,phases=source_x,E=E,D0=D0,
                             binary_fold=target)
                    sources.append(row)
        row=dict(k=k,a=a,blocks=len(bs),offdiagonal_pairs=pairs,sources=sources)
        results.append(row)
        print(k,a,'pairs',pairs,'primitive',len(sources),
              'without binary fold',sum(s['binary_fold'] is None for s in sources),flush=True)
    return results
