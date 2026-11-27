"""Certify the first auxiliary length using rational logarithm enclosures."""
from fractions import Fraction as F
from closed_source_tests import OUT,require
import json


def atanh_log(x,n=80):
    lo=2*sum((x**(2*j+1)/F(2*j+1) for j in range(n)),F(0))
    tail=2*x**(2*n+1)/(F(2*n+1)*(1-x*x))
    return lo,lo+tail


def main():
    l2,u2=atanh_log(F(1,3))
    l3,u3=atanh_log(F(1,2))
    alpha_lo,alpha_hi=l3/u2,u3/l2
    Bmin=20000000001
    t=F(17,3*Bmin)
    ln_lo=t+t*t/2
    ln_hi=ln_lo+t**3/(3*(1-t))
    beta_lo,beta_hi=ln_lo/u2,ln_hi/l2
    require(222404*beta_hi<1,'unique possible A for every K')
    candidates=0
    first=None
    for k in range(4,222405,4):
        alo=k*alpha_lo
        ahi=k*alpha_hi
        a=alo.numerator//alo.denominator
        require(a==ahi.numerator//ahi.denominator,'certified floor')
        if (a-k)%2 or (2*a-3*k)%16 or 2*a-3*k<48:
            continue
        candidates+=1
        if alo-a>k*beta_hi:
            continue
        require(ahi-a<k*beta_lo,'decisive admissibility interval')
        first=dict(K=k,A=a,blocks=(a-k)//2,delta=2*a-3*k,
                   gap_interval=[str(alo-a),str(ahi-a)],
                   bound_interval=[str(k*beta_lo),str(k*beta_hi)])
        break
    require(first is not None and first['K']==222404,'first admissible K')
    require(222404*(alpha_lo-beta_hi-1)/2>65048,
            'all later lengths have at least 65049 blocks')
    require(222404*(2*(alpha_lo-beta_hi)-3)>37776,
            'all later defects, multiples of 16, are at least 37792')
    data=dict(Bmin=Bmin,candidates_tested=candidates,first=first,
              method='80-term atanh log intervals and rational cubic tail bound')
    (OUT/'window_exact.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({k:v for k,v in data.items() if k!='first'}))
    print(json.dumps({k:v for k,v in first.items() if 'interval' not in k}))


if __name__=='__main__':
    main()
