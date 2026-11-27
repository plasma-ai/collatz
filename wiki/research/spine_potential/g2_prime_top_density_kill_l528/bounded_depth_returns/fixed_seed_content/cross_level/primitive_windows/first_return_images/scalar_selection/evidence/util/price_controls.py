"""Independent bounded ECCE enumeration and short-C phase counterfamily."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sys

from scalar_prices import minimum, history, data, combine
from paid_lifts import short_lift
from span_controls import need, quality


def brute_ecce(z,budget):
    H=history(z,12)
    D=data(H,0)
    need(D['e']==1 and D['k']==2, 'price_controls: invariant at source line 16')
    y=[H[i][0] for i in range(4)]
    found={}
    for a in range(-budget//8-1,budget//8+1):
        for b in range(-budget//4-1,budget//4+1):
            rem=budget-8*abs(a)-4*abs(b)
            if rem<1: continue
            for c in range(-rem//2-1,rem//2+1):
                num=-(a*y[0]+b*y[1]+c*y[2])
                if num%y[3]: continue
                d=num//y[3]
                price=8*abs(a)+4*abs(b)+2*abs(c)+abs(d)
                if d%2==0 or price>budget: continue
                row=combine(H,0,3,[a,b,c,d],1)
                if row[0]*z+row[1]==0: continue
                g=gcd(*row)
                p,q=row[0]//g,row[1]//g
                if p<0: p,q=-p,-q
                need((p*z+q)%16==0, 'price_controls: invariant at source line 34')
                n=(p*z+q)//16
                key=(p,n)
                if key not in found or found[key]>price: found[key]=price
    for (p,n),price in found.items():
        r=minimum(H,0,p,n)
        need(r['price']==price, (z,p,n,price,r))
    return dict(z=z,budget=budget,primitive_directions=len(found))


def short_phases():
    out=[]
    z=2
    for r in range(1,9):
        T=2*r
        H=history(z,T+10)
        m=3**(r+1)
        L=T+4
        N=1+2*3**r
        need(N>=L, 'price_controls: invariant at source line 53')
        k=(2**(N-1)-1)//m
        E=2**(N-L)
        need(k%2 and m*k==2**(N-1)-1, 'price_controls: invariant at source line 56')
        conductor=5
        lift=short_lift(H,T,conductor*k,conductor*E)
        row=(conductor*m*k,2*conductor)
        need(tuple(lift['row'])==row, 'price_controls: invariant at source line 60')
        q=quality(z,row)
        eps=1-q['Q']/z
        gamma=F(m*z,2**L)
        mu=F(5,16)
        proposed=F(conductor*z)*(1+abs(gamma-mu))/eps
        price=lift['price']
        # No gigantic decimal expansion: exact stored invariant suffices.
        out.append(dict(r=r,T=T,L=L,N=N,m=m,price_bits=price.bit_length(),
                        row_constant=2,primitive_precision=q['precision'],
                        actual_over_claimed=float(F(price)/proposed),
                        scaled_by_m=float(F(m*price)/proposed)))
    return out


out=dict(ecce=[brute_ecce(z,41) for z in (14,62,94)],short_phase_family=short_phases())
Path(sys.argv[1]).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
