"""Complete original-source Hankel pencils with a real positive-root guard.

Author evidence. Every determinant retains the whole source head,
both rational clearing factors, full polynomial content, and actual 2-adic
source value. Finite positive realizers are not infinite integer orbits.
"""
from fractions import Fraction as F
from math import gcd, lcm, isqrt, log2
from pathlib import Path

OUTPUT=Path(__file__).resolve().parents[1]/'output'
OUTPUT.mkdir(exist_ok=True)
import json
import os
import sys
from flint import fmpz_poly, fmpq_mat, fmpq

sys.set_int_max_str_digits(0)

CHECKS=0
r=F(2,3)
q=F(2**10,3**8)
z0=F(2**38,3**27)
z1=z0*F(32,27)
c0=F(-51,5)
c1=F(56,5)*F(32,27)**5
bank=16*r**7

def require(ok,why):
    global CHECKS
    CHECKS+=1
    if not ok:raise AssertionError(why)

def choose2(k):return k*(k-1)//2

def v2(z):
    z=abs(int(z))
    require(z!=0,'finite two-adic valuation')
    return (z&-z).bit_length()-1

def eps(name,k):
    if name=='constant':return 0
    if name=='alternating':return k%2
    if name=='thue':return k.bit_count()%2
    if name=='sturmian':return isqrt(2*(k+1)**2)-isqrt(2*k*k)-1
    if name=='rudin':return (k&(k>>1)).bit_count()%2
    raise ValueError(name)

def sequence(name,end):
    f=[];E=[];s=0
    for k in range(end+1):
        s+=eps(name,k);E.append(s)
        f.append(r**s*q**choose2(k)*(c0*z0**k+c1*z1**k))
        require(f[-1]>0,'complete source deposit positive')
        require(v2(f[-1].numerator)==10*choose2(k)+38*k+s,
                'exact deposit valuation')
        require(f[-1].denominator%2==1,'odd source denominator')
    heads=[F(0)]
    for t in f:heads.append(heads[-1]+t)
    return f,E,heads

def frac_mod(z,mod):return (z.numerator*pow(z.denominator,-1,mod))%mod

def source(name,precision):
    mod=2**precision;s=0;total=0;k=0
    while True:
        s+=eps(name,k)
        t=10*choose2(k)+38*k+s
        if t>=precision:break
        term=(-51*pow(2,t,mod)*pow(5,-1,mod)*
              pow(3,-(8*choose2(k)+27*k+s),mod))%mod
        term+=(7*pow(2,t+28+5*k,mod)*pow(5,-1,mod)*
               pow(3,-(8*choose2(k)+30*k+s+15),mod))%mod
        total=(total+term)%mod;k+=1
    xi=(-(35+frac_mod(bank,mod)*total)*pow(27,-1,mod))%mod
    require((27*xi+35+frac_mod(bank,mod)*total)%mod==0,
            'one full original source relation')
    return xi,k

def det_polynomial(rows):
    n=len(rows);dp={0:fmpz_poly([1])}
    for i in range(n):
        nd={}
        for mask,p in dp.items():
            for j in range(n):
                if mask&(1<<j):continue
                sign=-1 if (mask>>(j+1)).bit_count()%2 else 1
                new=mask|(1<<j)
                value=p*rows[i][j]
                nd[new]=nd.get(new,fmpz_poly([]))+sign*value
        dp=nd
    return dp[(1<<n)-1]

def det_bareiss(rows):
    a=[list(row) for row in rows]
    n=len(a);previous=fmpz_poly([1])
    for k in range(n-1):
        pivot=a[k][k]
        require(not pivot.is_zero(),'positive principal pivot is nonzero')
        for i in range(k+1,n):
            for j in range(k+1,n):
                numerator=pivot*a[i][j]-a[i][k]*a[k][j]
                quotient,remainder=divmod(numerator,previous)
                require(remainder.is_zero(),'fraction-free polynomial division is exact')
                a[i][j]=quotient
        for i in range(k+1,n):a[i][k]=fmpz_poly([])
        previous=pivot
    return a[-1][-1]

def exact_det(rows):
    z=fmpq_mat([[fmpq(x.numerator,x.denominator) for x in row]
               for row in rows]).det()
    return F(int(z.p),int(z.q))

def run(name,n,a=1,algorithm='subset'):
    end=a+2*(n-1)
    fs,E,heads=sequence(name,end+2)
    weights=[q**(-choose2(k))*r**(-E[k]) for k in range(end+1)]
    affine=[(27*weights[k],weights[k]*(35+bank*heads[k])) for k in range(end+1)]
    # A rational bound certifies the complete pencils on every X>=0,
    # without substituting a finite source for that quantifier.
    for k in range(2,end):
        z=[35+bank*heads[j] for j in (k-1,k,k+1)]
        ratio=(weights[k-1]*weights[k+1]/weights[k]**2)*z[0]*z[2]/z[1]**2
        require(ratio>F(25,6),'constant pencil has the published total-positivity margin')
        require(weights[k-1]*weights[k+1]/weights[k]**2>F(25,6),
                'leading pencil has the total-positivity margin')
    rows=[];clear=1
    for i in range(n):
        linear=[affine[a+i+j] for j in range(n)]
        d=lcm(*(x.denominator for p in linear for x in p));clear*=d
        rows.append([fmpz_poly([int(d*b),int(d*u)]) for u,b in linear])
    if algorithm=='bareiss':
        raw=det_bareiss(rows)
        if n<=4:require(raw==det_polynomial(rows),'independent subset determinant agrees')
    else:raw=det_polynomial(rows)
    coeff=[int(x) for x in raw.coeffs()]
    require(len(coeff)==n+1,'full polynomial degree retained')
    require(all(x>0 for x in coeff),'positive pencil gives positive coefficients in the test')
    content=gcd(*coeff)
    primitive=[x//content for x in coeff]
    norm=sum(primitive)
    # Two independent exact determinant substitutions check polynomial algebra.
    for M in (0,1):
        direct=exact_det([[affine[a+i+j][0]*M+affine[a+i+j][1]
                           for j in range(n)] for i in range(n)])
        require(F(int(raw(M)),clear)==direct,'literal cleared original determinant')
        require(direct>0,'nonzero positive real source control')
    bits=max(x.bit_length() for x in primitive)
    precision=2*bits+512
    xi,terms=source(name,precision)
    modulus=2**precision
    value=0
    for c in reversed(primitive):value=(value*xi+c)%modulus
    require(value!=0,'actual specialized value decided at retained precision')
    V=v2(value)
    require(V<precision,'valuation is exact, not a truncated zero')
    require(pow(2,V)<=pow(xi,n)*norm,'finite original integer consumer')
    # The primitive polynomial and exact residue suffice to reproduce the test.
    odd=content//2**v2(content)
    odd_other=odd;ternary=0
    while odd_other%3==0:odd_other//=3;ternary+=1
    row=dict(name=name,N=n,start=a,degree=n,precision=V,norm_bits=norm.bit_length(),
             gain=(V-log2(norm))/n,content_v2=v2(content),odd_content_bits=odd.bit_length(),
             odd_content_v3=ternary,other_odd_content_bits=odd_other.bit_length(),
             odd_content=str(odd),other_odd_content=str(odd_other),
             source_precision=precision,source_terms=terms,
             coefficient_bits=[x.bit_length() for x in primitive],
             polynomial=list(map(str,primitive)))
    print(json.dumps({k:v for k,v in row.items() if k not in
                      ('polynomial','odd_content','other_odd_content')}),flush=True)
    return row

def main():
    f1=q**choose2(1)*(c0*z0+c1*z1)
    require(f1<F(4,5),'uniform tail increment bound')
    require(bank<1,'original bank factor')
    lower=(r/q)*F(175,179)
    require(lower>F(25,6),'uniform all-source curvature threshold')
    c=F(25,6)
    require(c**3-5*c*c+4*c-1>0,'published threshold is below the chosen rational margin')
    rows=[]
    for n in (2,4,6,8):
        for name in ('constant','alternating','thue','sturmian','rudin'):
            rows.append(run(name,n))
    (OUTPUT/(Path(__file__).stem+'.json')).write_text(json.dumps(dict(checks=CHECKS,rows=rows),indent=2)+'\n')
    print('PASS',CHECKS,'complete positive Hankel pencil checks',flush=True)

if __name__=='__main__':main()
