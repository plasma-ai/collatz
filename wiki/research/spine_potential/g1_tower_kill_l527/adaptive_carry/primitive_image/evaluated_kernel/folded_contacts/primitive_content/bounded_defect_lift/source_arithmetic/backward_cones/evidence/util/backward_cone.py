"""Positive backward affine forms and their exact primitive original images.

The finite basis grid gives upper bounds for attainable height, never a
universal lower bound. Positive coefficients provide a guard directly.
"""
import json
import math
import sys
import time
from pathlib import Path
from proof_checks import checker
OUTPUT=Path(__file__).resolve().parents[1]/"output"
OUTPUT.mkdir(exist_ok=True)

ROOT=next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').exists())
sys.path.insert(0,str(ROOT/'wiki/theory/g1_tower/L3987_gaussian_derivative_divisors/evidence/util'))
from fast_source import source

if hasattr(sys,'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)


def require(condition,message):
    if not checker.check(message, bool(condition)):
        raise AssertionError(message)


def gauss(b1,b2):
    while True:
        n1=sum(x*x for x in b1)
        n2=sum(x*x for x in b2)
        if n2<n1:
            b1,b2=b2,b1
            n1,n2=n2,n1
        dot=sum(x*y for x,y in zip(b1,b2))
        if 2*abs(dot)<=n1:
            return b1,b2
        q=(2*dot+n1)//(2*n1)
        b2=tuple(y-q*x for x,y in zip(b1,b2))


def prefix(k):
    c,s,t=19,3,4
    for i in range(2*k):
        d=7+5*i+i.bit_count()%2
        h=5+i
        slope=3**(d+3*h)
        deposit=27**h*(3**d-2**d)+2**(d+1)*23*((32**h-27**h)//5)
        c=slope*c+2**t*deposit
        s+=d+3*h
        t+=d+1+5*h
    require(s==16*k*k+37*k+3,"original odd count")
    require(t==20*k*k+57*k+4,"original time")
    return c,s,t


def run(k):
    start=time.monotonic()
    c,s,t=prefix(k)
    D=3**s
    r=c*pow(2**t,-1,D)%D
    b1,b2=gauss((D,0),(-r,1)) # (endpoint constant,endpoint slope)
    require(abs(b1[0]*b2[1]-b1[1]*b2[0])==D,"exact lattice basis")
    n1=sum(z*z for z in b1)
    n2=sum(z*z for z in b2)
    require(n1<=n2 and 2*abs(sum(x*y for x,y in zip(b1,b2)))<=n1,"Gauss basis certifies first minimum")
    denominator=D+c+2**t
    cone_lower=t+0.5*math.log2(n1)-math.log2(denominator)-math.log2(6)
    cone_floor=math.floor(cone_lower)
    # Exact squared comparison certifies the displayed lower bound.
    lhs=n1*2**(2*t)
    rhs=36*denominator**2
    while (lhs<=rhs*2**(2*cone_floor) if cone_floor>=0 else lhs*2**(-2*cone_floor)<=rhs):
        cone_floor-=1
    candidates=[]
    for u in range(-5,6):
        for v in range(-5,6):
            b,a=(u*b1[j]+v*b2[j] for j in range(2))
            if a<=0 or b<=0:
                continue
            numerator=a*c+b*2**t
            require(numerator%D==0,"backward residue condition")
            intercept=numerator//D
            g=math.gcd(a,intercept)
            pp=(intercept//g,a//g)
            require(math.gcd(*pp)==1 and all(z>0 for z in pp),"full original primitive positive form")
            candidates.append((sum(pp),pp,a,b,g,u,v))
    require(candidates,"finite cone test has a candidate")
    norm,pp,a,b,g,u,v=min(candidates)
    bits=max(t+512,norm.bit_length()+512)
    rho=source(bits)
    value=(pp[0]+pp[1]*rho)%(2**bits)
    require(value!=0,"actual value precision resolved")
    H=(value&-value).bit_length()-1
    rho2=source(bits+127)
    value2=(pp[0]+pp[1]*rho2)%(2**(bits+127))
    require(value2 and (value2&-value2).bit_length()-1==H,"longer source precision agrees")
    require(rho2%(2**bits)==rho,"same original source")
    # Parity words give a positive finite realizer; this is not a fixed orbit.
    realizer=rho or 2**bits
    require(pp[0]+pp[1]*realizer>0,"positive integer guard")
    require((pp[0]+pp[1]*realizer)%(2**H)==0,"literal finite certificate")
    return dict(k=k,t=t,s=s,endpoint_coefficients=[str(b),str(a)],
                original_coefficients=[str(z) for z in pp],full_original_gcd=str(g),
                grid=[u,v],basis=[[str(z) for z in w] for w in (b1,b2)],
                H=H,norm_bits=math.log2(norm),gain=H-math.log2(norm),
                positive_gain=(norm<2**H),positive_coefficients=True,
                degree=1,source_bits=bits,first_minimum_squared=str(n1),
                guaranteed_cone_gain_lower=cone_lower,guaranteed_cone_gain_floor=cone_floor,
                seconds=time.monotonic()-start)


if __name__=='__main__':
    rows=[]
    for k in (4,6,10,18,34):
        row=run(k)
        rows.append(row)
        print(json.dumps({k:v for k,v in row.items() if k not in
              ('endpoint_coefficients','original_coefficients','full_original_gcd','basis','first_minimum_squared')}),flush=True)
        (OUTPUT / (Path(__file__).stem+'.json')).write_text(json.dumps(rows,indent=2)+'\n')
