"""Finite split-return graphs and the unit-forcing repetition obstruction."""
from itertools import product
from math import gcd
from pathlib import Path
from profile_locations import ROOT, OUTPUT
import json

def need(ok,msg):
    if not ok:raise ValueError(msg)

def rho(w,a=3):
    z=b=0
    for e in w:z=a*z+(1<<b);b+=e
    return z

def source(w,a=3,forcing=None):
    D=(1<<sum(w))-a**len(w);n=rho(w,a)
    if forcing is None:
        if D<=0:return None
        forcing=D//gcd(D,n)
    if forcing*n%D:return None
    x=forcing*n//D
    if x<=0:return None
    xs=[]
    for e in w:
        xs.append(x);z=a*x+forcing
        if z%(1<<e):return None
        x=z>>e
        if x<=0 or x%2==0:return None
    need(x==xs[0],'source closure')
    p=xs.index(min(xs))
    return w[p:]+w[:p],xs[p:]+xs[:p],forcing

def graph(w,xs,c,a=3):
    edges={};masks={}
    for initial in range(xs[0]+1):
        current=initial;mask=[]
        for j,e in enumerate(w):
            h=current%2;v=a*current+c*h
            if v%(1<<e):break
            current=v>>e;mask.append(h)
            need(0<=current<=xs[(j+1)%len(w)],'split stays inside source')
        else:edges[initial]=current;masks[initial]=mask
    found=[];visited=set()
    for initial in edges:
        if initial in visited:continue
        path=[];at={};u=initial
        while u in edges and u not in visited and u not in at:
            at[u]=len(path);path.append(u);u=edges[u]
        if u in at:found.append(path[at[u]:])
        visited.update(path)
    if abs(c)==1:
        dom=sorted(edges)
        need(all(edges[x]<edges[y] for x,y in zip(dom,dom[1:])),
             'unit-forcing return map strictly increasing')
        need(all(len(cy)==1 for cy in found),'unit-forcing no longer split periods')
    return edges,masks,found

def main():
    fixtures=[(3,1,[2]),(3,7,[2]),(3,-1,[1,2]),(3,-1,[1,1,1,2,1,1,4]),
              (5,1,[1,1,5]),(5,1,[1,3,3])]
    controls=[]
    for a,c,w in fixtures:
        ww,xs,c=source(w,a,c);ed,hm,cy=graph(ww,xs,c,a)
        controls.append(dict(multiplier=a,forcing=c,word=ww,source=xs,
                             edges=ed,cycles=cy))
        if a==3 and c==7:
            need([3,4] in cy,'fixed-forcing seven has a genuine two-lap split')
    seen=set();tested=0;nonmonotone=0;long=[]
    for K in range(2,10):
        for tup in product([1,2,3],repeat=K):
            w=list(tup)
            if sum(w)>2*K+1:continue
            s=source(w)
            if s is None:continue
            ww,xs,c=s
            if xs[0]>500 or c>10000 or tuple(ww) in seen:continue
            seen.add(tuple(ww));tested+=1
            ed,hm,cy=graph(ww,xs,c)
            dd=sorted(ed)
            if any(ed[x]>=ed[y] for x,y in zip(dd,dd[1:])):nonmonotone+=1
            for cycle in cy:
                if len(cycle)>1 and len(long)<6:
                    fullmask=[v for u in cycle for v in hm[u]]
                    need(len(fullmask)==len(cycle)*K,'full repeated profile')
                    long.append(dict(word=ww,source=xs,forcing=c,
                                     return_cycle=cycle,mask=fullmask))
        if long and K>=6:break
    out=dict(controls=controls,native_sources=tested,nonmonotone_returns=nonmonotone,
             longer_native_split_cycles=long)
    (OUTPUT / (Path(__file__).stem + '.json')).write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
