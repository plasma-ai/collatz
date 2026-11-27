"""Exact unit-gcd dual and structured five-term mean-switch first test."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json

from core import need, source, row, rank

HERE = Path(__file__).resolve().parent.parent


def cycles_on(nodes,c,xs):
    image={};es={}
    for y in nodes:
        z,a=row(y,c);image[y]=z if z in nodes else None;es[y]=a
    done=set();cycles=[]
    for y in nodes:
        if y in done:continue
        path=[];seen={};z=y
        while z is not None and z not in done and z not in seen:
            seen[z]=len(path);path.append(z);z=image[z]
        if z is not None and z in seen:
            loop=path[seen[z]:];word=[es[v] for v in loop]
            cycles.append(dict(length=len(loop),rank=rank(word),
                               minimum=min(loop),source=set(loop)==set(xs)))
        done.update(path)
    return dict(nodes=len(nodes),immediate_exits=sum(v is None for v in image.values()),
                cycles=sorted(cycles,key=lambda v:(v['rank'],v['minimum'])))


def dual(word,eps):
    # Solve 2^e_i z_i - 3 z_(i+1)=eps_(i+1), one full lap.
    p=F(1);b=F(0);K=len(word)
    for i,e in enumerate(word):
        p=p*(1<<e)/3;b=(b*(1<<e)-eps[(i+1)%K])/3
    z0=-b/(p-1);zs=[];z=z0
    for i,e in enumerate(word):
        zs.append(z);z=(z*(1<<e)-eps[(i+1)%K])/3
    need(z==z0,'dual seam')
    return zs


def main():
    data=json.loads((HERE/'assets'/'words.json').read_text())
    w=data['graph306'];c,xs,D,G=source(w);K=len(w)
    need(G==1 and len(set(xs))==K,'primitive unit-gcd source')
    ones=[i for i,a in enumerate(w) if a==1]
    candidates=[]
    for i,j in combinations(ones,2):
        left=3*xs[i]+2*xs[(j+1)%K]
        right=3*xs[j]+2*xs[(i+1)%K]
        need(left==right,'five-term row difference identity')
        eps=[0]*K
        for k,s in [(i,3),((j+1)%K,2),(j,-3),((i+1)%K,-2)]:eps[k]+=s
        need(sum(eps)==sum(e*x for e,x in zip(eps,xs))==0,'balanced five-term relation')
        need(sum(e for e in eps if e>0)==5,'sharp five-term positive mass')
        if left%5==0:candidates.append((i,j,left//5,eps))
    need(candidates,'integral five-term switch')
    i,j,y,eps=candidates[0]
    example_indices=[i,j]
    zs=dual(w,eps)
    need(all(v.denominator==1 for v in zs) and sum(zs)==0,'integer zero-sum dual')
    need(sorted(v for v in zs if v)==[-1,1],'sharp dual witness')
    print('five-term identities',len(ones)*(len(ones)-1)//2,
          'integral means',len(candidates),flush=True)
    nodes=set(xs);counts={};results=[]
    for r in [3,5,7,9]:
        before=len(nodes)
        for i in range(K):
            for j in range(i+1,K):
                for p in range(1,r):
                    s=p*xs[i]+(r-p)*xs[j]
                    if s%r==0:nodes.add(s//r)
        counts[r]=len(nodes)-before
        result=cycles_on(nodes,c,xs);result['denominators_through']=r
        results.append(result)
        print('weighted two-point means through',r,result,flush=True)
    need(all(t[2] in nodes for t in candidates),'all integer universal switches included')
    # The same formal switch retains the prescribed control cycles.
    c5,x5,_,g5=source([1,1,3])
    need(c5==5 and g5==1 and x5==[19,31,49],'small sharp five-term source')
    need(3*x5[0]+2*x5[2]==5*x5[1],'sharp five-term collision')
    controls=[dict(multiplier=3,c=c5,source=x5,mean=31,cardinality=5)]
    for mult,cc,start in [(3,-1,17),(5,1,13)]:
        vals=[start];letters=[];z=start
        while True:
            z,a=row(z,cc,mult);letters.append(a)
            if z==start:break
            vals.append(z);need(len(vals)<100,'control closes')
        need(letters[:2]==[1,1],'control first rows')
        left=mult*vals[0]+2*vals[2]
        right=mult*vals[1]+2*vals[1]
        need(left==right and left==(mult+2)*vals[1],'control mean is source phase')
        controls.append(dict(multiplier=mult,c=cc,source=vals,
                             mean=vals[1],cardinality=mult+2))
    out=dict(source_word=w,c=c,G=G,one_phases=len(ones),
             five_identities=len(ones)*(len(ones)-1)//2,
             integral_five_means=len(candidates),
             distinct_five_means=len({t[2] for t in candidates}),
             nonsource_five_means=len({t[2] for t in candidates}-set(xs)),
             example=dict(indices=example_indices,mean=y,
                          epsilon=[(k,e) for k,e in enumerate(eps) if e],
                          dual=[(k,int(v)) for k,v in enumerate(zs) if v]),
             increments=counts,graphs=results,controls=controls)
    return out
