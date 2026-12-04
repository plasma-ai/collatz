"""Actual repeated blocks, exhaustive cyclic windows and literal lifts."""
from pathlib import Path
import json
import time
import gmpy2
from gmpy2 import mpz, mpq
from util.source import need, source_seed, stream


def candidates(w,H,p=3,c=1,expanding_only=True,full_periodic=False):
    K=len(w); ww=w*3; out={}
    for h in range(1,min(H,K-1 if full_periodic else K//2)+1):
        match=0
        for i in range(2*K-1 if full_periodic else 2*K-h-1,-1,-1):
            match=match+1 if ww[i]==ww[i+h] else 0
            if i>=K:continue
            r=1+min(match,K-1)//h if full_periodic else min(K//h,1+match//h)
            if r<2:continue
            word=tuple(ww[i:i+h]); P=mpz(p)**h; a=sum(word); Q=mpz(1)<<a
            if expanding_only and P<=Q:continue
            CB=mpz(0); ee=0
            for e in word: CB=p*CB+c*(mpz(1)<<ee);ee+=e
            out.setdefault(i,[]).append((h,a,r,P,Q,CB))
    return out


def compile_literal(w,i,h,a,r,P,Q,C,p=3,c=1):
    PP=P**r; QQ=mpz(1)<<(a*r)
    alpha=gmpy2.invert(PP,QQ)
    if alpha>QQ//2:alpha-=QQ
    beta=(1-alpha*PP)//QQ
    need(alpha*PP+beta*QQ==1,'Bezout')
    d=P-Q; coeff={}
    def add(j,z):coeff[j]=coeff.get(j,mpz(0))+z
    add(i,d*beta);add((i+h*r)%len(w),d*alpha)
    u=w.index(min(w));g=C*(alpha+beta)
    add(u,-c*p*g);add((u+1)%len(w),c*(mpz(1)<<w[u])*g)
    coeff={j:z for j,z in coeff.items() if z}
    need(sum(coeff.values())%2==0,'even sum')
    return coeff,QQ


def analyse(name,w,H=16,p=3,c=1,verbose=True,expanding_only=True,full_periodic=False):
    tick=time.monotonic(); D,N=source_seed(w,p,c);signed_D=D
    if D<0:D,N=-D,-N
    cands=candidates(w,H,p,c,expanding_only,full_periodic);count=zeros=hits=0;best=None;minimum=None
    for i,n in stream(w,D,N,p,c):
        if minimum is None or n<minimum:minimum=n
        for h,a,rmax,P,Q,C in cands.get(i,[]):
            y=(P-Q)*n+C*D;count+=1
            if name.startswith('native'):
                need(y%(D<<(a*rmax+1))==0,'native repeated-window image not an even integer')
            if y==0:zeros+=1;continue
            if abs(y)>=(D<<(a*rmax+1)):continue
            hits+=1
            # Use the least successful repetition count for this occurrence.
            r=max(2,(abs(y).bit_length()-D.bit_length()-1)//a)
            while abs(y)>=(D<<(a*r+1)):r+=1
            need(r<=rmax,'minimal repetition selection')
            key=(a*r,h,r,i)
            if best is None or key<best[0]:best=(key,i,h,a,r,P,Q,C,y)
    cert=None
    if best:
        _,i,h,a,r,P,Q,C,y=best
        co,QQ=compile_literal(w,i,h,a,r,P,Q,C,p,c)
        vals={j:n for j,n in stream(w,D,N,p,c) if j in co}
        num=sum(z*vals[j] for j,z in co.items())
        need(QQ*num==y,'literal identity')
        need(0<abs(num)<2*D,'literal strictness')
        cert=dict(start=i,period=h,repeats=r,block=w[i:i+h] if i+h<=len(w) else (w+w)[i:i+h],
            coefficients={str(j):str(z) for j,z in co.items()},
            mass=str(sum(map(abs,co.values()))),height=str(max(map(abs,co.values()))),support=len(co),
            numerator=str(num),conductor=str(D),value=float(mpq(num,D)))
    row=dict(name=name,p=p,c=c,K=len(w),A=sum(w),period_cap=min(H,len(w)-1 if full_periodic else len(w)//2),
             full_periodic=full_periodic,
             candidates=count,zero_fibre=zeros,strict_candidates=hits,certificate=cert,
             minimum=float(mpq(minimum,D)),seconds=round(time.monotonic()-tick,3))
    if verbose:print(json.dumps({k:v for k,v in row.items() if k!='certificate'}),flush=True)
    return row
