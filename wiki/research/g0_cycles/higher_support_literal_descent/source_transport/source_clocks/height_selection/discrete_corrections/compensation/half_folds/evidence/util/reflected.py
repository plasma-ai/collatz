"""Exact mathematical helpers; invoked by the owning evidence entry point."""
import json


from fractions import Fraction as Q


from math import gcd


from pathlib import Path


from word_core import Cw, canon, prim


def need(ok,what):
    if not ok:
        raise RuntimeError(what)


def pow2(n):
    return Q(2)**n


def replay(m,b,e,x):
    for i in range(len(e)):
        need(m*x[i]+b == 2**e[i]*x[(i+1)%len(e)],'source row')
        need(x[i]>0 and x[i]%2==1,'source valuation')


def search(b,e,x,H):
    K=len(e)
    k=K//2
    a=sum(e)//2
    ds=[sum((e+e)[i:i+k])-a for i in range(k+1)]
    zs=[pow2(ds[i])*x[(i+k)%K] for i in range(k+1)]
    outputs={}
    for r0 in range(x[0],2**H*x[0]+1):
        r=r0
        rs,hs=[],[]
        for i in range(k):
            h=(r&-r).bit_length()-1
            if not 0<=h<=H or not 0<=h-ds[i]<=H:
                break
            rs.append(r)
            hs.append(h)
            num=3*r+b*2**h
            if num%2**e[i]:
                break
            r=num//2**e[i]
        else:
            if Q(r)!=pow2(-ds[0])*r0:
                continue
            whole_h=hs+[hs[i]-ds[i] for i in range(k)]
            if min(whole_h)!=0:
                continue
            endh=(r&-r).bit_length()-1
            f=[e[i]+((hs[i+1] if i+1<k else endh)-hs[i]) for i in range(k)]
            ys=[rs[i]//2**hs[i] for i in range(k)]
            replay(3,b,f,ys)
            need(sum(f)==a,'reduced exponent total')
            aa=[(Q(rs[i])-zs[i])/(x[i]-zs[i]) for i in range(k)]
            aa.append((Q(r)-zs[k])/(x[k]-zs[k]))
            need(aa[k]==1-aa[0],'reflected seam')
            for i in range(k):
                forcing=b*(aa[i+1]+(1-aa[i+1])*pow2(ds[i]))+3*(aa[i+1]-aa[i])*(x[i]-zs[i])
                need(forcing==b*2**hs[i],'variable coefficient forcing identity')
            key=canon(ys)
            if key not in outputs:
                outputs[key]=dict(r0=r0,rk=r,H=H,d=ds,r=rs,h=hs,target=ys,word=f,
                                  rank=[prim(f),max(ys)],alpha=[str(v) for v in aa],
                                  outside_convex=any(v<0 or v>1 for v in aa))
    return list(outputs.values())
