"""First test of source-residue states in the 25-balanced fiber.

All edges have common slope 22/25. Source S_n=11 2^n with n=4m+h.
Targets R Z^m Q have the same counts. Coefficient matching derives the
input/output translations, rather than selecting residues independently.
"""
from collections import Counter,defaultdict
from math import lcm
from .literal import N,D,F,cell,decode,require


def check_adaptive():
    lam=F(22,25)
    zs=[(1,2,3,2)[i:]+(1,2,3,2)[:i] for i in range(4)]
    edges=[];seen=set()
    for h in range(8):
     for rq in cell(h+2,2*h+2):
      for s in range(len(rq)+1):
       r,q=rq[:s],rq[s:]
       for z in zs:
        y=F(N(z),D(z));cp=2**sum(r)*(3**len(q)*y+N(q));cn=3**len(q)*(N(r)-2**sum(r)*y)
        bo=25*(cp/(4*4**h)-lam);bi=25*(lam-cn/3**h)/9
        if bi.denominator!=1 or bo.denominator!=1:continue
        bi,bo=int(bi),int(bo);j=h%4;key=(bi,bo,j)
        if key in seen:continue
        seen.add(key)
        ci=-bi*pow(22,-1,25)%25;co=-bo*pow(22,-1,25)%25
        require(co==(1+pow(7,j,25)*(21*ci+19))%25,'actual whole-source residue transport')
        for m in (0,1,2,5):
            n=4*m+h;u=(1,1)+(2,)*n;t=r+z*m+q
            require(N(t)==lam*N(u)+F(bo,25)*2**sum(u)-F(bi,25)*3**len(u),'exact affine edge')
        small={};threshold=h
        for n in range(j or 4,h,4):
            u=(1,1)+(2,)*n
            t=decode(lam*N(u)+F(bo,25)*2**sum(u)-F(bi,25)*3**len(u),len(u),sum(u))
            if t is None:break
            small[n]=t
        else:threshold=j or 4
        edges.append(dict(input=bi,output=bo,residue=j,h=h,R=r,Z=z,Q=q,source_class=ci,target_class=co,threshold=threshold,small=small))

    counts=Counter((e['residue'],e['threshold']) for e in edges)
    states=set(e['input'] for e in edges)|set(e['output'] for e in edges)
    require({e['input'] for e in edges}&{e['output'] for e in edges}=={-3},'only possible cyclic translation')
    require(all(e['residue']==0 for e in edges if e['input']==e['output']==-3),'only four-divisible-tail loop')
    active=set(states);rounds=[]
    while True:
        good={(e['input'],e['residue']) for e in edges if e['input'] in active and e['output'] in active and e['threshold']==(e['residue'] or 4)}
        new={b for b in active if all((b,j) in good for j in range(4))}
        rounds.append(len(new))
        if new==active:break
        active=new

    out=dict(counts={str(k):v for k,v in counts.items()},states=len(states),active=sorted(active),pruning_rounds=rounds,edges=edges)
    return out
