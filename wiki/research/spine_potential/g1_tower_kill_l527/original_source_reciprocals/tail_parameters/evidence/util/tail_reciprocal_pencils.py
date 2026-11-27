"""Full original-source tail-reciprocal pencils; exploratory exact tests."""
from pathlib import Path

OUTPUT=Path(__file__).resolve().parents[1]/'output'
OUTPUT.mkdir(exist_ok=True)
from fractions import Fraction as F
from math import gcd,lcm,log2
import json,os
import positive_hankel as h
from flint import fmpz_poly


def run(name,n,L,mode='sliding',a=1,custom=None):
    end=a+2*n-2
    cut={k:(k+L if mode=='sliding' else end+L) for k in range(a,end+1)}
    if custom is not None:cut={k:custom[k-a] for k in range(a,end+1)}
    fs,E,heads=h.sequence(name,max(cut.values())+1)
    affine={}
    gaps={}
    for k in range(a,end+1):
        g=heads[cut[k]]-heads[k]
        h.require(g>0,'positive complete finite tail')
        gaps[k]=g
        affine[k]=(27/g,(35+h.bank*heads[k])/g)
    ratios=[]
    for k in range(a+1,end):
        for X in (0,1):
            A=lambda j:affine[j][0]*X+affine[j][1]
            ratio=A(k-1)*A(k+1)/A(k)**2
            ratios.append(ratio)
            h.require(ratio>F(41,10),'strict complete real positivity margin')
    rows=[];clear=1
    for i in range(n):
        linear=[affine[a+i+j] for j in range(n)]
        d=lcm(*(x.denominator for p in linear for x in p));clear*=d
        rows.append([fmpz_poly([int(d*b),int(d*u)]) for u,b in linear])
    raw=h.det_bareiss(rows)
    coeff=[int(x) for x in raw.coeffs()]
    h.require(len(coeff)==n+1 and all(x>0 for x in coeff),'degree and full coefficient positivity')
    g=gcd(*coeff);P=fmpz_poly([x//g for x in coeff]);norm=int(P(1))
    for X in (0,1):
        D=h.exact_det([[affine[a+i+j][0]*X+affine[a+i+j][1] for j in range(n)] for i in range(n)])
        h.require(F(int(raw(X)),clear)==D,'independent original determinant evaluation')
    precision=2*norm.bit_length()+1024
    xi,terms=h.source(name,precision);mod=2**precision
    val=0
    for c in reversed(list(P.coeffs())):val=(val*xi+int(c))%mod
    h.require(val!=0,'exact source valuation resolved')
    V=h.v2(val)
    facinfo={}
    if mode=='common' and custom is None:
        J=end+L
        z=F(35,1)+h.bank*heads[J]
        den=z.denominator
        lin=fmpz_poly([int(den*z),27*den]);lin=lin//gcd(*map(int,lin.coeffs()))
        q,rem=divmod(P,lin**(n-1))
        h.require(rem.is_zero() and q.degree()==1,'common terminal power factorization')
        h.require(all(int(x)>0 for x in q.coeffs()),'remaining factor has negative root')
        vv=0
        for x in reversed(list(lin.coeffs())):vv=(vv*xi+int(x))%mod
        lv=h.v2(vv)
        qq=0
        for x in reversed(list(q.coeffs())):qq=(qq*xi+int(x))%mod
        qv=h.v2(qq)
        h.require(V==(n-1)*lv+qv,'source valuations add after complete content')
        h.require(norm==int(lin(1))**(n-1)*int(q(1)),'positive factors exact norm product')
        facinfo=dict(J=J,linear_gain=lv-log2(int(lin(1))),remainder_gain=qv-log2(int(q(1))),linear_precision=lv,remainder_precision=qv)
    row=dict(name=name,N=n,L=L,mode=mode,start=a,cutoffs=list(cut.values()),V=V,norm_bits=norm.bit_length(),gain=(V-log2(norm))/n,content_v2=h.v2(g),coefficient_bits=[int(x).bit_length() for x in P.coeffs()],polynomial=list(map(str,P.coeffs())),source_precision=precision,source_terms=terms,**facinfo)
    print(json.dumps({k:v for k,v in row.items() if k!='polynomial'}),flush=True)
    return row


def main():

    margin=(h.r/h.q)*(1-2*h.z1*h.q)*(1-2*h.z1*h.q**3)*F(175,179)
    h.require(margin>F(41,10),'uniform arbitrary-cutoff positive pencil margin')
    t=F(41,10)
    h.require(t**3-5*t*t+4*t-1>0,'chosen margin exceeds published root')
    rows=[]
    for n in (2,4,6):
        for L in (1,2,4):
            for mode in ('common','sliding'):
                rows.append(run('thue',n,L,mode))
    for name in ('constant','alternating','sturmian','rudin'):
        for mode in ('common','sliding'):
            rows.append(run(name,4,3,mode))
    out=dict(checks=h.CHECKS,uniform_margin=str(margin),rows=rows)
    (OUTPUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
    print('PASS',h.CHECKS,'complete reciprocal-tail checks',flush=True)

if __name__=='__main__':main()
