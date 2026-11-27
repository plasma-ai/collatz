"""Exact unconstrained source lift for an independently certified direction."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd,lcm,log2
import json,sys
sys.set_int_max_str_digits(0)


def endpoint_lift(data, output, check):
    a,n=data['a'],data['n']
    f=list(map(int,data['source']));u,v=map(int,data['primitive'])
    s0=F(f[0]);sn=sum(F(f[j]*2**j,a**j) for j in range(n+1))
    if not sn>s0:raise RuntimeError('positive nonconstant partial source')
    x0=(v-s0*u)/(sn-s0)
    xn=(sn*u-v)/(sn-s0)
    P0=x0/a**n;Pn=xn/2**n
    b=lcm(P0.denominator,Pn.denominator)
    P=[0]*(n+1);P[0]=int(b*P0);P[n]=int(b*Pn)
    raw=[P[0]*a**n+P[n]*2**n,
         sum(P[0]*f[j]*2**j*a**(n-j) for j in range(n+1))+P[n]*f[0]*2**n]
    if raw!=[b*u,b*v] or gcd(*raw)!=b:raise RuntimeError('complete-content endpoint image')
    norm=abs(x0)+abs(xn)
    oldnorm=F(data['normalized_source_norm']);price=F(data['source_price'])
    if norm>oldnorm:raise RuntimeError('endpoint lift is no dearer')
    e=data['effective_precision']
    if norm*price>=2**e:raise RuntimeError('strict certificate persists')
    out=dict(a=a,n=n,e=e,endpoint_normalized_norm=str(norm),
             old_normalized_norm=str(oldnorm),price=str(price),
             endpoint_margin=e-log2(norm)-log2(price),
             raw_P=list(map(str,P)),raw_image=list(map(str,raw)),complete_gcd=str(b),
             primitive=[str(u),str(v)],contact_retained=False,
             source_precision='independent full parity prefix in direct-congruence witness')
    (output/'endpoint_lift.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:out[k] for k in ('a','n','e','endpoint_margin','contact_retained')}))

    check(norm*price*2**70<2**e, 'endpoint lift retains seventy paid bits')
    return out
