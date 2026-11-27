"""Complete finite source-band maximum increments with rational enclosures.

Every ordinary prefix through each renewal is included, also after cycle
entry. These are finite-horizon counterexamples to a one-step gain bound,
not a global estimate or a proof that later increments vanish.
"""
from fractions import Fraction
from math import isqrt
import json

import max_envelope as me

ETA=Fraction(32,27)
D=2**128
def sqrt_interval(q):
    lo=isqrt((q.numerator*D*D)//q.denominator)
    me.need(lo*lo*q.denominator<=q.numerator*D*D<(lo+1)**2*q.denominator,
            'sqrt enclosure')
    return Fraction(lo,D),Fraction(lo+1,D)

def square_price_coeff(n):
    if (n+1)%3==0:return Fraction(0),Fraction(0)
    a=0;z=n+1
    while z%2==0:a+=1;z//=2
    A=sum(ETA**(r//2) for r in range(0,a+1,2))
    B=sum(ETA**(r//2) for r in range(1,a+1,2))
    return A*A+ETA*B*B,2*A*B

def term_interval(n,lam):
    A,B=square_price_coeff(n)
    q=lam/Fraction((n+1)**5)
    x,y=sqrt_interval(q);xx,yy=sqrt_interval(ETA*q)
    return A*x+B*xx,A*y+B*yy

def run():
    results=[]
    for k in (3,4,5,6):
        sources=list(range(2**k,2**(k+1)))
        states={n:(n,Fraction(1)) for n in sources}
        env={}
        def offer(n,x,lam):
            lo,hi=term_interval(n,lam)
            old=env.get(x,(Fraction(0),Fraction(0)))
            env[x]=(max(old[0],lo),max(old[1],hi))
        for n in sources:offer(n,n,Fraction(1))
        masses=[(sum(v[0] for v in env.values()),sum(v[1] for v in env.values()))]
        for j in range(1,17):
            for n,(x,lam) in states.items():
                tau=max(1,x.bit_length()-1)
                for _ in range(tau):
                    lam*=Fraction(3,2) if x&1 else Fraction(1,2)
                    x=(3*x+1)//2 if x&1 else x//2
                    offer(n,x,lam)
                states[n]=x,lam
            masses.append((sum(v[0] for v in env.values()),sum(v[1] for v in env.values())))
        gains=[(masses[j+1][0]-masses[j][1],masses[j+1][1]-masses[j][0]) for j in range(16)]
        for j in range(1,16):
            if gains[j][0]>gains[j-1][1] and gains[j][0]>0:
                row=dict(k=k,previous_increment=j,next_increment=j+1,
                   previous_upper=str(gains[j-1][1]),next_lower=str(gains[j][0]),
                   previous_diagnostic=float(gains[j-1][1]),next_diagnostic=float(gains[j][0]))
                results.append(row)
                print(json.dumps(row),flush=True)
        print(json.dumps(dict(k=k,masses_diagnostic=[float(x[0]) for x in masses])),flush=True)
    me.need(any(r['k']==4 and r['previous_increment']>=3 for r in results),
            'declared growth after the initial three renewals')
    fixed=next(r for r in results if r['k']==4 and r['previous_increment']==3)
    me.need(Fraction(fixed['previous_upper'])<Fraction(176,1000) and
            Fraction(fixed['next_lower'])>Fraction(289,1000),
            'displayed rational enclosure of growing squared-mass gains')
    return results

if __name__=='__main__':run()
