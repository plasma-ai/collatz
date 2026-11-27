"""Exact mathematical helpers; invoked by the owning evidence entry point."""
import json


from fractions import Fraction as Q


from math import gcd


from pathlib import Path


from itertools import product


from word_core import comps,Cw,prim


def need(ok,what):
    if not ok:
        raise RuntimeError(what)


def fold(m,b,e,x,H):
    K=len(e); k=K//2; a=sum(e)//2
    d=[sum((e+e)[i:i+k])-a for i in range(K)]
    need(all(abs(t)==H for t in d),'constant absolute half height')
    q=2**H+1
    y=[Q(x[i]+2**H*x[(i+k)%K],q) if d[i]>0 else
       Q(2**H*x[i]+x[(i+k)%K],q) for i in range(K)]
    f=[(e[i]+e[(i+k)%K])//2 for i in range(k)]
    need(all(e[i]+e[i+k]==2*f[i] and f[i]>=1 for i in range(k)),'positive integer f')
    need(y[k:]==y[:k],'literal shorter seam')
    need(sum(f)==a,'shorter exponent total')
    D0=2**a-m**k
    for i in range(k):
        need(m*y[i]+b==2**f[i]*y[(i+1)%k],'literal target row')
        need(gcd(q,abs(D0))%y[i].denominator==0,'target conductor bound')
        if y[i].denominator==1:
            need(y[i].numerator%2==1,'exact target valuation')
    return d,y[:k],f,D0



def check_family():
    counts=dict(primitive_sources=0,coprime_normalizer=0,nonintegral=0,m3=0,m5=0,minus=0)
    witnesses=[]
    for m in (3,5):
      for k in range(2,5):
       for a in range(k,3*k+1):
        for v in comps(a,k):
         for H in range(1,4):
          for ss in product((-1,1),repeat=k-1):
            sig=[1,*ss,-1]
            de=[H*(sig[i+1]-sig[i])//2 for i in range(k)]
            e=[v[i]-de[i] for i in range(k)]+[v[i]+de[i] for i in range(k)]
            if min(e)<1 or prim(e)!=2*k:
                continue
            D=2**sum(e)-m**len(e)
            C=Cw(e,m); G=gcd(abs(D),C);b=D//G
            x=[Cw(e[i:]+e[:i],m)//G for i in range(len(e))]
            for i in range(len(e)):
                need(m*x[i]+b==2**e[i]*x[(i+1)%len(e)],'source row')
            d,y,f,D0=fold(m,b,e,x,H)
            co=gcd(2**H+1,abs(D0))==1
            need(not co or all(z.denominator==1 for z in y),'coprime integrality')
            counts['primitive_sources']+=1
            counts['coprime_normalizer']+=co
            counts['nonintegral']+=any(z.denominator!=1 for z in y)
            counts[f'm{m}']+=1
            counts['minus']+=b<0
            if (m,b,tuple(e),H) in [(3,295,(1,2,3,1,2,1),1),(3,59,(1,1,5,1,1,1),2)]:
                witnesses.append(dict(m=m,b=b,e=e,x=x,H=H,d=d,y=[str(z) for z in y],f=f,D0=D0))
    result=dict(counts=counts,witnesses=witnesses)
    return result
