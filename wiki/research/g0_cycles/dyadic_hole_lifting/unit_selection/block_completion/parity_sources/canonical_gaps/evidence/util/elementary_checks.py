"""Adversarial small-source replay of D0, NG0, NG1, and NG2a, including wrapped references."""
from fractions import Fraction as F
from itertools import product
from random import Random
import json
from pathlib import Path
rng=Random(12851203);count=0;aliases=0;close=0

def need(x,msg):
    if not x:raise ArithmeticError(msg)
def val(n,p):
    n=abs(n);e=0
    need(n!=0,'valuation nonzero')
    while n%p==0:e+=1;n//=p
    return e

def source(w,q=3,c=1):
    K=len(w);E=sum(w);delta=2**E-q**K;D=abs(delta);S=0;A=0
    for a in w:S=q*S+2**A;A+=a
    n0=c*S*(1 if delta>0 else -1);ns=[n0]
    for a in w:
        z=q*ns[-1]+c*D;need(z%2**a==0,'literal recurrence');ns.append(z//2**a)
    need(ns.pop()==n0,'closure');return D,ns

def test(w,q=3,c=1):
    global count,aliases,close
    K=len(w);D,n=source(w,q,c);xs=[F(t,D) for t in n]
    vectors=[]
    for _ in range(4):
        cs=[rng.randrange(-3,4) for i in range(K-1)];cs+=[-sum(cs)]
        T=sum((a*x for a,x in zip(cs,xs)),F(0))
        if T:
            z=int(T*D);s,t=val(z,2),val(z,q);u=F(1 if z>0 else -1,2**s*q**t);m=int(u*T*D)
            need(m>0 and m%2 and m%q,'normalization');vectors.append((cs,T,s,t,u,m))
    for aa,bb in zip(vectors,vectors[1:]):
        ga=[aa[4]*a-bb[4]*b for a,b in zip(aa[0],bb[0])];dm=aa[5]-bb[5];Z=F(dm,D)
        if dm and abs(dm)<2*D:
            z=abs(dm)//(2**val(dm,2)*q**val(dm,q));need(z<D,'NG0');close+=1
        for r in range(K):
            R=C=F(0);P=F(1);B=F(0);A=0;allA={}
            for off in range(K):
                i=(r+off)%K;allA[i]=A;R+=ga[i]*P;C+=ga[i]*B
                need(xs[i]==P*xs[r]+B,'D0 unrolled reference')
                P=q*P/2**w[i];B=(q*B+c)/2**w[i];A+=w[i]
            need(Z==R*xs[r]+C,'D0 form')
            if not R:
                need(dm%(2*D)==0,'NG1 including signed and control maps');aliases+=1
            if dm and abs(dm)<2*D and xs[r]>0:
                need(R!=0,'NG1 close corollary')
                Bden=2**(max(allA[i] for i,a in enumerate(ga) if a)+max(aa[2],bb[2]))*q**max(aa[3],bb[3])
                need((R*Bden).denominator==1,'NG2a denominator')
                need(xs[r]<=Bden*(abs(C)+2),'NG2a bound')
            count+=1

for K in range(3,7):
    for w in product([1,2,3],repeat=K):
        if 2**sum(w)>3**K:test(w)
controls=[(3,-1,[1,2],5),(3,-1,[1,1,1,2,1,1,4],17),(5,1,[1,1,5],13),(5,1,[1,3,3],17)]
for q,c,w,start in controls:
    D,n=source(w,q,c);need(F(n[0],D)==start,'literal control start');test(w,q,c)
print(json.dumps(dict(form_reference_checks=count,alias_checks=aliases,close_events=close,controls=len(controls))))
