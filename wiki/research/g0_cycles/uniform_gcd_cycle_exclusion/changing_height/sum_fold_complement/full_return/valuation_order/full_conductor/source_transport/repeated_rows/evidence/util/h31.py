"""Replay H31 and classify its sum floor with exact rational inequalities.

At the base W=1, G=3^t/2^a<2^-100 and S=(B+1)/c*(1+G)/(1-G).
At every subsequent normal state W=-Y,
S/(B+1)=(Y+2*mu/(1-G))/c, mu=3^i/2^A_i.
Use 3^3<2^5 to certify mu<1/2 except a finite exact prefix.
"""
import json
from pathlib import Path
from fractions import Fraction as F


def main():
    H=31
    B=1 << H
    c=B-1
    t=11545611
    a=23091106
    require = lambda p, m: None if p else (_ for _ in ()).throw(ArithmeticError(m))
    require(3*a > 5*t+300, 'G<2^-100')
    W, A = 1, 0
    below=1
    above=0
    ambiguous=[]
    peak=0
    peak_at=0
    prefix_max=F(0)
    max_deficit=None
    max_ell=0
    first_above=None
    for i in range(1,t+1):
        v=3*W-c
        av=abs(v)
        e=(av & -av).bit_length()-1
        W=v//2**e
        A+=e
        require(W<0, 'negative normal excursion')
        Y=-W
        if Y>peak:
            peak,peak_at=Y,i
        if i==t:
            break  # last endpoint is the un-reversed -1, not a second phase
        max_ell=max(max_ell,e)
        deficit=5*i-3*A
        max_deficit=deficit if max_deficit is None else max(max_deficit,deficit)
        # This integer comparison implies mu<1/2.  Since G<2^-100,
        # 0<2mu/(1-G)<2, and odd Y,c differ by at least 2.
        if deficit <= -3:
            pass
        elif i<=10000:
            mu=F(3**i,2**A)
            prefix_max=max(prefix_max,mu)
            require(mu < 1-F(1,2**100), 'prefix correction below 2')
        else:
            ambiguous.append((i,Y,A))
            continue
        require(Y != c, 'no equality at c for this primitive denominator')
        if Y<c:
            below+=1
        else:
            above+=1
            if first_above is None:
                first_above=dict(phase=i,Y=Y,exponent_prefix=A)
    require((W,A,e,max_ell,peak)==(-1,a,32,24,4948022932601471),'held path totals')
    require(not ambiguous and above+below==t,'complete classification')
    out=dict(H=H,t=t,a=a,phases_with_S_below_Bplus1=below,phases_with_S_above_Bplus1=above,
             first_above=first_above,peak=peak,peak_at=peak_at,max_5i_minus_3A=max_deficit,
             exact_prefix_max=str(prefix_max),final_valuation=e,earlier_max_valuation=max_ell)
    return out


if __name__ == '__main__':
    print(json.dumps(main(), indent=2))
