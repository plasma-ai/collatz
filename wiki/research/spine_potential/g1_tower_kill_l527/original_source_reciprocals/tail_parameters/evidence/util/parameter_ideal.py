"""Full homogeneous parameter pencil, coefficient ideal and primitive prices.

The parameters S,T are coprime nonnegative integers, not new source seeds.
All row denominators and the gcd of every specialized X coefficient are paid.
"""
from pathlib import Path

OUTPUT=Path(__file__).resolve().parents[1]/'output'
OUTPUT.mkdir(exist_ok=True)
from fractions import Fraction as F
from math import gcd,lcm,log2
import json,os,time
from flint import fmpz_poly,fmpq_poly
import positive_hankel as h


def vp(x,p):
    x=abs(int(x));h.require(x!=0,'nonzero valuation input');v=0
    while x%p==0:x//=p;v+=1
    return v,x


def interpolate(vals):
    vals=list(map(int,vals));p=fmpq_poly(0);basis=fmpq_poly(1)
    for k in range(len(vals)):
        p+=vals[0]*basis
        vals=[b-a for a,b in zip(vals,vals[1:])]
        basis=basis*fmpq_poly([-k,1])/(k+1)
    h.require(all(int(x.q)==1 for x in p.coeffs()),'integer parameter coefficients')
    return [int(x) for x in p.coeffs()]


def build(name,n,a=1):
    started=time.monotonic();end=a+2*n-2
    fs,E,heads=h.sequence(name,end+1);b=F(32,27)
    affine={k:(27*h.q**(-h.choose2(k))*h.r**(-E[k]),
               (35+h.bank*heads[k])*h.q**(-h.choose2(k))*h.r**(-E[k]))
            for k in range(a,end+1)}
    rows=[];clear=1
    for i in range(n):
        z=[(u,v,u*b**(a+i+j),v*b**(a+i+j))
           for j in range(n) for u,v in [affine[a+i+j]]]
        d=lcm(*(x.denominator for z0 in z for x in z0));clear*=d
        rows.append([(fmpz_poly([int(d*v),int(d*u)]),
                      fmpz_poly([int(d*vb),int(d*ub)])) for u,v,ub,vb in z])
    at=[]
    for t in range(n+1):
        at.append(h.det_bareiss([[p+t*q for p,q in row] for row in rows]))
    cs=[interpolate([p[j] for p in at]) for j in range(n+1)]
    cs=[row+[0]*(n+1-len(row)) for row in cs]
    generic=gcd(*(x for row in cs for x in row));cs=[[x//generic for x in row] for row in cs]
    h.require(all(x>0 for row in cs for x in row),'all bivariate coefficients strictly positive')
    polys=list(map(fmpz_poly,cs));cg=fmpq_poly(polys[0])
    for p in polys[1:]:cg=cg.gcd(fmpq_poly(p))
    h.require(cg.degree()==0,'coefficient forms have no common affine algebraic zero')
    h.require(all(row[n]>0 for row in cs),'no common projective zero at infinity')
    # Each nonzero homogeneous resultant bounds the specialized content for
    # coprime S,T. Gcd bounds are kept exactly, with no prime truncation.
    resultants=[];bound=0
    for j in range(n):
        result=int(polys[n].resultant(polys[j]))
        resultants.append(result)
        bound=gcd(bound,abs(result))
    h.require(bound>0,'a nonzero homogeneous resultant bound exists')
    g2,odd=vp(bound,2);g3,other=vp(odd,3)
    for s,t in ((1,0),(0,1),(1,1),(2,3),(3,2),(7,11)):
        coeff=[sum(row[l]*s**(n-l)*t**l for l in range(n+1)) for row in cs]
        raw=h.det_bareiss([[s*p+t*q for p,q in row] for row in rows])
        h.require(list(map(int,raw.coeffs()))==[generic*x for x in coeff],'homogeneous interpolation agrees at independent parameter')
        g=gcd(*coeff);h.require(bound%g==0,'complete specialized content divides resultant bound')
        for X in (0,1):
            direct=h.exact_det([[(affine[a+i+j][0]*X+affine[a+i+j][1])*(s+t*b**(a+i+j)) for j in range(n)] for i in range(n)])
            h.require(F(int(raw(X)),clear)==direct,'independent original rational determinant')
    result=dict(name=name,N=n,start=a,coefficient_matrix=[[str(x) for x in row] for row in cs],
                generic_content=str(generic),row_clear=str(clear),resultants=list(map(str,resultants)),
                resultant_bound=str(bound),bound_v2=g2,bound_v3=g3,bound_other=str(other),
                bound_other_bits=other.bit_length(),elapsed=time.monotonic()-started)
    print(json.dumps({k:v for k,v in result.items() if k not in ('coefficient_matrix','generic_content','row_clear','resultants','resultant_bound','bound_other')}),flush=True)
    return result


def specialize(record,s,t,precision=None):
    n=record['N'];h.require(s>=0 and t>=0 and gcd(s,t)==1,'primitive positive parameter direction')
    cs=[[int(x) for x in row] for row in record['coefficient_matrix']]
    coeff=[sum(row[l]*s**(n-l)*t**l for l in range(n+1)) for row in cs]
    g=gcd(*coeff);P=[x//g for x in coeff];norm=sum(P)
    h.require(int(record['resultant_bound'])%g==0,'all specialized content within uniform bound')
    bits=precision or (2*norm.bit_length()+1024);xi,terms=h.source(record['name'],bits);mod=1<<bits
    val=0
    for x in reversed(P):val=(val*xi+x)%mod
    h.require(val!=0,'complete actual source valuation resolved')
    v=h.v2(val);g2,odd=vp(g,2);g3,other=vp(odd,3)
    return dict(S=str(s),T=str(t),V=v,norm_bits=norm.bit_length(),gain=(v-log2(norm))/n,
                content_v2=g2,content_v3=g3,content_other=str(other),polynomial=list(map(str,P)),
                source_precision=bits,source_terms=terms)


def main():

    records=[]
    for n in (2,4,6,8):
        record=build('thue',n)
        beta=h.c1/abs(h.c0)
        dirs=[(1,0),(0,1),(1,1),(2,1),(1,2),(beta.denominator,beta.numerator)]
        record['tests']=[specialize(record,s,t) for s,t in dirs]
        print(json.dumps(dict(N=n,tests=[{k:v for k,v in r.items() if k!='polynomial'} for r in record['tests']])),flush=True)
        records.append(record)
        (OUTPUT/(Path(__file__).stem+'.json')).write_text(json.dumps(dict(checks=h.CHECKS,records=records),indent=2)+'\n')
    print('PASS',h.CHECKS,'homogeneous parameter ideal checks',flush=True)

if __name__=='__main__':main()
