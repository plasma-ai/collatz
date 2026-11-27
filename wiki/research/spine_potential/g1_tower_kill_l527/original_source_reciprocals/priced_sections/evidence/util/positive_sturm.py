"""Signed Euclidean repair of the complete positive Hankel pencils.

The input pair is nested, at the same starting index and the same complete
defect word. Every rational remainder is cleared and made primitive before
its actual original-source value and norm are measured.
"""
from fractions import Fraction as F
from math import gcd,lcm,log2
from pathlib import Path

OUTPUT=Path(__file__).resolve().parents[1]/'output'
OUTPUT.mkdir(exist_ok=True)
from functools import lru_cache
import json,os
from flint import fmpq_poly
import positive_hankel as h

cached_source=lru_cache(maxsize=32)(h.source)

def primitive(p):
    qs=[F(int(x.p),int(x.q)) for x in p.coeffs()]
    den=lcm(*(x.denominator for x in qs))
    cs=[int(den*x) for x in qs]
    g=gcd(*cs)
    if cs[-1]<0:g=-g
    return [x//g for x in cs],den,g

def evaluate(name,cs):
    degree=len(cs)-1
    if not degree:
        h.require(cs==[1],'primitive constant endpoint')
        return dict(degree=0,precision=0,norm_bits=1,gain=None)
    h.require(all(x>0 for x in cs),'finite remainder has positive coefficients')
    norm=sum(cs)
    precision=4096
    while True:
        xi,_=cached_source(name,precision)
        value=0;mod=2**precision
        for c in reversed(cs):value=(value*xi+c)%mod
        if value:break
        precision*=2
        if precision>1048576:raise RuntimeError('Source value undecided in the finite test')
    V=h.v2(value)
    return dict(degree=degree,precision=V,norm_bits=norm.bit_length(),
                gain=(V-log2(norm))/degree,
                leading_v2=h.v2(cs[-1]),polynomial=list(map(str,cs)))

def run(name,N):
    left=h.run(name,N);right=h.run(name,N+1)
    a=fmpq_poly(list(map(int,right['polynomial'])))
    b=fmpq_poly(list(map(int,left['polynomial'])))
    rows=[]
    while b.degree()>0:
        quotient,rem=divmod(a,b)
        h.require(a==quotient*b+rem,'complete exact Euclidean relation')
        if rem.is_zero():
            rows.append(dict(common_factor_degree=b.degree()));break
        cs,den,g=primitive(-rem)
        h.require(g>0,'signed remainder already has positive leading coefficient')
        row=evaluate(name,cs)
        row.update(clearing_v2=h.v2(den),content_v2=h.v2(g))
        rows.append(row)
        print(json.dumps(dict(name=name,N=N,**{k:v for k,v in row.items() if k!='polynomial'})),flush=True)
        a,b=b,fmpq_poly(cs)
    return dict(name=name,N=N,inputs=[left,right],remainders=rows)

def main():
    rows=[]
    for name,N in (('constant',6),('thue',6),('thue',10),('sturmian',10)):
        rows.append(run(name,N))
    (OUTPUT/(Path(__file__).stem+'.json')).write_text(json.dumps(dict(checks=h.CHECKS,rows=rows),indent=2)+'\n')
    print('PASS',h.CHECKS,'complete signed-remainder checks',flush=True)

if __name__=='__main__':main()
