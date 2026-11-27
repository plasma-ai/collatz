"""Exact cyclic Green-matrix cubic minors and normalized algebraic norm.

Integer matrix entries are dyadic/triadic scalings of actual shifted labels.
All determinants are raw, degree three, with their scaling retained.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import argparse
import itertools
import json
import sys

sys.set_int_max_str_digits(20000)

from common import cycle_of, rotate_to_min, req
from common import fixtures, norm, core6

HERE=Path(__file__).resolve().parent
PERMS=[(p,(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3)))
       for p in itertools.permutations(range(3))]


def det3(m):
    return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])
            -m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
            +m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))


def green_test(word, mu=3, c=1, adaptive=False):
    word,_=rotate_to_min(list(word),mu,c)
    k,a=len(word),sum(word)
    d,s,x=cycle_of(word,mu,c)
    q=x[0].denominator
    b=[0];ps=[0]
    for e in word:
        ps.append(mu*ps[-1]+(1<<b[-1]));b.append(b[-1]+e)
    cn,ca,cb,desc=[0]*a,[F(0)]*a,[F(0)]*a,[None]*a
    for i in range(k):
        for r in range(b[i],b[i+1]):
            phase=(i+1)%k
            exponent=b[i+1]-r-1
            scale=mu**(k-1-i)*(1<<exponent)
            cn[r]=int(q*scale*x[phase])
            ca[r]=F(scale*mu**phase,1<<b[phase])
            cb[r]=F(scale*ps[phase],1<<b[phase])
            desc[r]={"phase":phase,"power_mu":k-1-i,"power2":exponent}
    def entry(i,j):
        r=(i-j)%a
        fac=mu**k if i<j else 1
        return (fac*cn[r],fac*ca[r],c*fac*cb[r],desc[r]|{"wrap_power_mu":k if i<j else 0})
    def polynomial(entries):
        result=[F(0)]*4
        for p,sign in PERMS:
            pol=[F(sign)]
            for i in range(3):
                _,aa,bb,_=entries[i][p[i]]
                new=[F(0)]*(len(pol)+1)
                for j,v in enumerate(pol):new[j]+=bb*v;new[j+1]+=aa*v
                pol=new
            result=[u+v for u,v in zip(result,pol)]
        return result
    best=None; zeros=nonzero=subunit=0
    gaps=[h for h in (1,2,3,5,8) if 2*h<a]
    if adaptive:
        offsets=[(0,u,v) for u,v in itertools.combinations(range(1,min(13,a)),2)]
        bases=sorted(set(j%a for j in range(-12,13)))
        choices=((list(ro),[(j+z)%a for z in co]) for ro in offsets for co in offsets for j in bases)
    else:
        choices=(([0,h,2*h],[j,(j+ell)%a,(j+2*ell)%a]) for h,ell in itertools.product(gaps,repeat=2) for j in range(a))
    for rows,cols in choices:
            entries=[[entry(rr,cc) for cc in cols] for rr in rows]
            num=det3([[z[0] for z in row] for row in entries])
            if not num:zeros+=1;continue
            nonzero+=1
            nn=F(core6(num),core6(q**3))
            subunit+=nn<1
            if best is not None and nn>=best[0]:continue
            pp=polynomial(entries)
            req(sum(v*x[0]**j for j,v in enumerate(pp))==F(num,q**3),"cubic polynomial evaluation")
            best=(nn,{"rows":rows,"columns":cols,"norm":nn,"value":F(num,q**3),
                      "polynomial":pp,"degree":max(j for j,v in enumerate(pp) if v),
                      "entries":[[z[3] for z in row] for row in entries],"cleared_norm":core6(num),"q":q})
    if q==1:req(best is None or best[0]>=1,"native Green norm floor")
    return {"K":k,"A":a,"m":x[0],"gaps":gaps,"adaptive":adaptive,"zeros":zeros,"nonzero":nonzero,
            "subunit":subunit,"best":None if best is None else best[1]}


def algebraic_norm(word):
    from flint import fmpz_poly
    word,_=rotate_to_min(list(word))
    k,a=len(word),sum(word)
    d,s,x=cycle_of(word)
    b=[0]
    for e in word:b.append(b[-1]+e)
    if gcd(k,a)==1:
        di=[k*b[i]-a*i for i in range(k)]
        least=min(di)
        coeff=[0]*a
        for z in di:
            quo,rem=divmod(z-least,a)
            coeff[rem]+=3**quo
        p=fmpz_poly(coeff)
        f=fmpz_poly([-3]+[0]*(a-1)+[1])
        raw=abs(int(f.resultant(p)))
        method="alpha-normalized full field"
    else:
        coeff=[0]*a
        for i in range(k):coeff[b[i]]=3**(k-1-i)
        p=fmpz_poly(coeff)
        f=fmpz_poly([-3**k]+[0]*(a-1)+[1])
        raw=abs(int(f.resultant(p)))
        method="full beta quotient algebra"
    value=F(core6(raw),d)
    return {"K":k,"A":a,"root":x[0],"method":method,
            "resultant_bits":raw.bit_length(),"core_bits":core6(raw).bit_length(),
            "D_bits":d.bit_length(),"norm6_of_algebra_norm":value,"subunit":0<value<1}


def first_contraction_test(bound=200000):
    counter=[];max_j=(0,0);unresolved=[]
    for n in range(3,bound,2):
        x=n;p=1;b=0;word=[]
        for j in range(1,2001):
            z=3*x+1;e=(z&-z).bit_length()-1
            x=z>>e;p*=3;b+=e;word.append(e)
            if (1<<b)>p:break
        else:
            unresolved.append(n);continue
        if j>max_j[0]:max_j=(j,n)
        if x>=n:
            counter.append({"n":n,"j":j,"B":b,"end":x,"word":word})
            if len(counter)>=5:break
    return {"bound":bound,"counterexamples":counter,"max_first_contraction":max_j,"cap_unresolved":unresolved}
