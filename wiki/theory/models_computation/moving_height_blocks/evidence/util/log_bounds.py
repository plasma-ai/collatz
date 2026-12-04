"""Rational enclosure of the model entropy threshold, not a native count."""
from fractions import Fraction as F
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]/'output'/'construction'
import json


def require(ok,message):
    if not ok:
        raise ValueError(message)


def ln_bounds(q,N=20):
    z=(q-1)/(q+1)
    s=sum((2*z**(2*j+1)/F(2*j+1) for j in range(N)),F(0))
    tail=2*abs(z)**(2*N+1)/(F(2*N+1)*(1-z*z))
    return (s,s+tail) if z>=0 else (s-tail,s)


def E_bounds(p):
    a,b=ln_bounds(p)
    c,d=ln_bounds(1-p)
    return p*a+(1-p)*c,p*b+(1-p)*d


def interval(a,b,digits=12):
    scale=10**digits
    return [str(F((a*scale).__floor__(),scale)),
            str(F((b*scale).__ceil__(),scale))]


def main():
    l2,u2=ln_bounds(F(2))
    l3,u3=ln_bounds(F(3))
    pl,pu=l2/u3,u2/l3
    require(F(1,2)<pl<pu<1,'monotone entropy domain')
    el,_=E_bounds(pl)
    _,eu=E_bounds(pu)
    il,iu=1+el/l2,1+eu/u2
    require(F(1,20)<il<iu<F(1,19),'exact entropy threshold')
    result=dict(I=interval(il,iu),reciprocal=interval(1/iu,1/il),
                coefficient_20=interval(1-20*iu,1-20*il),
                coefficient_21=interval(1-21*iu,1-21*il),
                first_integer_negative_linear_exponent=20)
    (OUT/'log_bounds.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
