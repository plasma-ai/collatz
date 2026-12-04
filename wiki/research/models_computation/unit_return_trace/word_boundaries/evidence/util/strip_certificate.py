"""Finite exact upper bound for range-constrained words, using a covering grid.

Integer powers determine every floor, so no floating-point comparison certifies
admissibility. Bound log rates in output are descriptive; inequalities use ints.
"""
from checks import require
from fractions import Fraction as F
import json
import math
from pathlib import Path


def grid_counts(width, n, eta=F(1,256)):
    require(width/eta == int(width/eta), 'width/eta == int(width/eta)')
    q=eta.denominator
    require(eta.numerator==1 and (width*q).denominator==1, 'eta.numerator==1 and (width*q).denominator==1')
    width_n=int(width*q)
    # floor(q*j*log2(3)); powers here are exact integers.
    logfloors=[(3**(q*j)).bit_length()-1 for j in range(n+1)]
    total=[0]*(n+1)
    for t in range(width_n+1):
        cur={0:1}
        total[0]+=1
        for j in range(1,n+1):
            # W_j=j*s-A_j is in [-t/q,(width_n+1-t)/q].
            lo=(logfloors[j]-width_n-1+t)//q+1
            hi=(logfloors[j]+t)//q
            nxt={b:sum(v for a,v in cur.items() if a<b)
                 for b in range(lo,hi+1)}
            cur={b:v for b,v in nxt.items() if v}
            total[j]+=sum(cur.values())
    return total


def brute(width, n):
    # Exact range by comparisons of powers, including irrational endpoints.
    from itertools import product
    count=0
    for word in product(range(1,math.ceil(float(width))+2),repeat=n):
        w=[F(1)]
        for a in word:
            w.append(w[-1]*3/2**a)
        ratio=max(w)/min(w)
        if ratio.numerator**width.denominator <= (
            2**width.numerator*ratio.denominator**width.denominator):
            count+=1
    return count


def main():
    rows=[]
    for width,mu in [(F(17,16),14),(F(9,8),8),(F(5,4),5),
                     (F(11,8),4),(F(3,2),3),(F(7,4),2),(F(2),2)]:
        n=512
        U=grid_counts(width,n)
        for k in range(1,6):
            require(brute(width,k)<=U[k], 'brute(width,k)<=U[k]')
        rows.append({'width':str(width),'mu':mu,'n':n,'eta':'1/256',
                     'upper_N':str(U[-1]), 'K':str(max(U[:-1])),
                     'beta_upper_diagnostic':math.log(U[-1])/(n*math.log(3)),
                     'mu_beta_below_one':U[-1]**mu<3**n,
                     'small_brute':[brute(width,k) for k in range(1,6)]})
    (Path(__file__).resolve().parents[1] / 'output' / 'strip_certificate.json').write_text(json.dumps(rows,indent=2)+'\n')
    print(json.dumps(rows,indent=2))


if __name__=='__main__':
    main()
