"""Small exact controls for the logical corrections and resonance repair."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
from math import isqrt
import json
import sys

OUT=Path(__file__).resolve().parents[1] / 'output'
sys.path.insert(0,str(Path(__file__).resolve().parent))
from checks import averaging,canonical,conductor,oddstep,orbit,primitive,require


def graph_control():
    w=(1,1,1,2,1,1,4); X=tuple(map(int,orbit(w,3,-1))); k=len(w)
    nodes=set()
    for i,x in enumerate(X):
        lo=(x+2)//3; hi=5*x//3
        for a in range(3,isqrt(hi)+1,2):
            for b in range(a,hi//a+1,2):
                if lo<=a*b<=hi: nodes.add((i,a,b))
    nxt={}
    for i,a,b in nodes:
        ap=oddstep(a,3,-1)[0]; bp=oddstep(b,3,-1)[0]
        u,v=sorted((ap,bp)); node=((i+2)%k,u,v)
        if node in nodes: nxt[(i,a,b)]=node
    cycles=[]; seen=set()
    for v in nodes:
        path=[]; local={}; x=v
        while x in nxt and x not in seen:
            seen.add(x); local[x]=len(path); path.append(x); x=nxt[x]
        if x in local: cycles.append(path[local[x]:])
    require(len(nodes)==140 and len(nxt)==23 and not cycles,'closed product graph control')
    # A lower actual cycle exists despite this empty closed graph.
    require(oddstep(5,3,-1)[0]==7 and oddstep(7,3,-1)[0]==5,'lower control cycle')
    return dict(vertices=len(nodes),edges=len(nxt),cycles=cycles,lower_cycle=[5,7])


def noncyclotomic():
    w=(1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5)
    X=tuple(map(int,orbit(w,3,5)))
    require(len(set(X))==17,'original primitive period')
    require(min(X)==187 and max(X)==2773,'native source')
    D=conductor(w); Dp=conductor((1,1,3))
    require(D==5077565 and Dp==5 and D%Dp==0,'noncyclotomic determinant divisibility')
    hits=[]
    for i,j in combinations(range(17),2):
        raw=abs(X[i]-X[j]); z=raw//(raw&-raw)
        path=[]; seen={}; n=z
        for step in range(200):
            if n in seen:
                cyc=path[seen[n]:]
                if len(cyc)==3:
                    hits.append(dict(i=i,j=j,xi=X[i],xj=X[j],seed=z,
                                     divisor=raw//z,transient=seen[n],cycle=cyc))
                break
            seen[n]=len(path); path.append(n); n=oddstep(n,3,5)[0]
    require(hits,'literal cross-count pair transfer')
    return dict(word=w,forcing=5,D=D,target_D=Dp,source_period=17,
                first_pair=hits[0],all_period3_pairs=len(hits))


def resonance():
    positions={0,6,13}; w=tuple(5 if i in positions else 1 for i in range(20))
    f,X,Y=averaging(w,2); d=X[0].denominator
    XX=tuple(int(d*x) for x in X); YY=tuple(d*y for y in Y)
    require(len(primitive(w))==20 and min(XX)>3*d,'primitive guarded native source')
    require(all((XX[(i+1)%20]+d+XX[i]+d)%5==0 for i in range(20)),
            'alternating residue defect')
    require(all((x+d)%5!=0 for x in XX),'nonzero residue defect')
    require(all(y.denominator==5 for y in YY),'whole target fails five cancellation')
    require(not any(sum((w+w)[i:i+10])==16 for i in range(20)), 'no equal half')
    repairs=[]
    for r in (1,2,3):
        gamma0=Q(2**r-1,30); gamma1=Q(32-2**(r+1),30)
        ff=tuple(w[j-1]+r*(int(w[j]==5)-int(w[j-1]==5)) for j in range(20))
        vals=tuple((gamma0*2**w[j-1]*XX[j]+gamma1*XX[j-1])/
                   (gamma0*2**w[j-1]+gamma1) for j in range(20))
        require(vals==orbit(ff,3,d),'repaired two-tap literal rows')
        require(all(v.denominator==5 for v in vals),'all three nontrivial repairs fail at five')
        repairs.append(dict(r=r,target=ff,gamma=[str(gamma0),str(gamma1)],
                            denominator=5,maximum=str(max(vals))))
    return dict(word=w,K=20,A=32,d=d,D=conductor(w),
                minimum=min(XX),maximum=max(XX),minimum_over_d=str(min(X)),
                source=XX,target_word=f,target=[str(y) for y in YY],
                defect=[(x+d)%5 for x in XX],equal_half=False,other_two_tap_repairs=repairs)


def twisted():
    count=0
    for d1 in (1,-1,5,7,-5):
        for d2 in (1,-1,5,11):
            for x in range(1,40,2):
                for y in range(1,40,2):
                    if 3*x+d1==0 or 3*y+d2==0: continue
                    z=3*x*y+d2*x+d1*y
                    require(oddstep(z,3,d1*d2)[0]==oddstep(x,3,d1)[0]*oddstep(y,3,d2)[0],
                            'signed twisted product')
                    count+=1
    return dict(rows=count)


def main():
    result={name:fn() for name,fn in [('product_graph',graph_control),('noncyclotomic',noncyclotomic),
                                     ('resonance',resonance),('twisted',twisted)]}
    (OUT/'structural.json').write_text(json.dumps(result,indent=2)+'\n')
    for name,row in result.items():
        print(name,json.dumps(row),flush=True)


if __name__=='__main__': main()
