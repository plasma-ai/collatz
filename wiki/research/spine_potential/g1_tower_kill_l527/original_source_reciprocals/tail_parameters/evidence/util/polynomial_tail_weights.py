"""Neumann tail weights: full original denominators, content and norm."""
from pathlib import Path

OUTPUT=Path(__file__).resolve().parents[1]/'output'
OUTPUT.mkdir(exist_ok=True)
from fractions import Fraction as F
from math import gcd,lcm,log2
import json,os
from flint import fmpz_poly
import positive_hankel as h


def run(name,n,L,m,a=1,parameter=1):
    end=a+2*n-2
    fs,E,heads=h.sequence(name,end+L+1)
    affine={};weights={}
    for k in range(a,end+1):
        lead=h.c0*h.r**E[k]*h.q**h.choose2(k)*h.z0**k
        tail=heads[k+L]-heads[k]
        u=tail/lead-1
        h.require(u<-1,'complete finite tail divided by negative first branch')
        s=sum((-u)**j for j in range(m+1)) if m!=1 else 1-parameter*u
        w=-s/lead
        h.require(w>0,'positive finite reciprocal polynomial weight')
        h.require((1+u)*s==1-(-u)**(m+1) if m!=1 else (1+u)*s==1+(1-parameter)*u-parameter*u*u,'exact finite reciprocal identity')
        weights[k]=w
        affine[k]=(27*w,(35+h.bank*heads[k])*w)
    min_ratio=None
    for k in range(a+1,end):
        for X in (0,1):
            A=lambda j:affine[j][0]*X+affine[j][1]
            ratio=A(k-1)*A(k+1)/A(k)**2
            min_ratio=ratio if min_ratio is None else min(min_ratio,ratio)
            h.require(ratio>F(41,10),'tested complete leading/constant positivity margin')
    rows=[];clear=1
    for i in range(n):
        linear=[affine[a+i+j] for j in range(n)]
        d=lcm(*(x.denominator for p in linear for x in p));clear*=d
        rows.append([fmpz_poly([int(d*b),int(d*u)]) for u,b in linear])
    raw=h.det_bareiss(rows);coeff=[int(x) for x in raw.coeffs()]
    h.require(len(coeff)==n+1 and all(x>0 for x in coeff),'positive full degree pencil')
    g=gcd(*coeff);P=fmpz_poly([x//g for x in coeff]);norm=int(P(1))
    for X in (0,1):
        D=h.exact_det([[affine[a+i+j][0]*X+affine[a+i+j][1] for j in range(n)] for i in range(n)])
        h.require(F(int(raw(X)),clear)==D,'independent complete determinant')
    bits=2*norm.bit_length()+1024;xi,terms=h.source(name,bits);mod=2**bits
    val=0
    for x in reversed(list(P.coeffs())):val=(val*xi+int(x))%mod
    h.require(val!=0,'actual full source valuation resolved')
    V=h.v2(val)
    row=dict(name=name,N=n,L=L,m=m,parameter=str(parameter),start=a,V=V,norm_bits=norm.bit_length(),gain=(V-log2(norm))/n,content_v2=h.v2(g),polynomial=list(map(str,P.coeffs())),source_precision=bits,source_terms=terms)
    print(json.dumps({k:v for k,v in row.items() if k!='polynomial'}),flush=True)
    return row


def main():

    rows=[]
    for n in (2,4,6):
        for L,m in ((1,0),(1,1),(1,3),(1,7),(2,1),(2,3),(3,5),(4,7)):
            rows.append(run('thue',n,L,m))
    for name in ('constant','alternating','sturmian','rudin'):
        rows.append(run(name,4,2,3))
    (OUTPUT/(Path(__file__).stem+'.json')).write_text(json.dumps(dict(checks=h.CHECKS,rows=rows),indent=2)+'\n')
    print('PASS',h.CHECKS,'complete polynomial-tail checks',flush=True)

if __name__=='__main__':main()
