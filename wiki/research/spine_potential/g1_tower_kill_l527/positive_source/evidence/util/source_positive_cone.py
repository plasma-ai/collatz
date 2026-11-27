"""Exact positive interval lattice minimum using Euclidean floor sums."""
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import json

from source_moments import CHECKER, OUTPUT, ramp_nodes, burst_nodes, orbit_nodes, check, val, bits
from source_weighted_quadratic import source_residue


def floorsum(n,m,a,b):
    """sum_{j=0}^{n-1} floor((a*j+b)/m), including signed a,b."""
    total=0
    while True:
        qa,a=divmod(a,m); qb,b=divmod(b,m)
        total+=(n-1)*n*qa//2+n*qb
        y=a*n+b
        if y<m:
            return total
        n,b=divmod(y,m)
        m,a=a,m


def intervalsum(lo,hi,m,a,b):
    if lo>hi:
        return 0
    return floorsum(hi-lo+1,m,a,a*lo+b)


def count_pairs(x,M,F,C,lo=1,hi=None):
    """Count B>=1, A>=0, A<=F*B, A+B<=C, A=x*B mod M."""
    hi=min(C,C if hi is None else hi)
    lo=max(lo,1)
    if lo>hi:
        return 0
    p,q=F.numerator,F.denominator
    split=C*q//(p+q)
    total=intervalsum(lo,hi,M,x,0)+(hi-lo+1)
    # k ranges from ceil((x*B-upper)/M) to floor(x*B/M).
    h=min(hi,split)
    if lo<=h:
        total-=intervalsum(lo,h,q*M,q*x-p,q*M-1)
    l=max(lo,split+1)
    if l<=hi:
        total-=intervalsum(l,hi,M,x+1,M-1-C)
    return total


def minimum_pair(x,M,F):
    lo,hi=0,M//gcd(x,M)
    check(count_pairs(x,M,F,hi)>0,'zero-numerator upper bound')
    while hi-lo>1:
        mid=(hi+lo)//2
        if count_pairs(x,M,F,mid):
            hi=mid
        else:
            lo=mid
    C=hi
    low,high=1,C
    while low<high:
        mid=(low+high)//2
        if count_pairs(x,M,F,C,low,mid):
            high=mid
        else:
            low=mid+1
    B=low; A=x*B%M
    check(A+B==C and 0<=A<=F*B,'recovered exact cone minimum')
    check(count_pairs(x,M,F,C-1)==0,'optimality floor-sum certificate')
    return A,B


def selftest():
    for n in range(12):
        for m in range(1,12):
            for a in range(-12,13):
                for b in (-13,-1,0,7,15):
                    check(floorsum(n,m,a,b)==sum((a*j+b)//m for j in range(n)),'signed Euclidean floor sum')
    tests=0
    for M in (2,4,8,16,32,64):
        for x in range(M):
            for F in (Q(1,9),Q(1,2),Q(1),Q(7,3),Q(10)):
                A,B=minimum_pair(x,M,F)
                brute=min((x*b%M+b,x*b%M,b) for b in range(1,M+1) if x*b%M<=F*b)
                check(A+B==brute[0],'exhaustive finite cone comparator')
                tests+=1
    return tests


def main():
    tests=selftest()
    records=[]
    cases=[('ramp',ramp_nodes(50),3,None,1),('curved',burst_nodes(160),3,None,1),
           ('seed27',orbit_nodes(27,160),3,27,1),('seed7',orbit_nodes(7,160),3,7,1),
           ('minus5',orbit_nodes(5,160,3,-1),3,5,-1),
           ('quinary7',orbit_nodes(7,160,5,1),5,7,1)]
    for name,rows,p,seed,sign in cases:
        cap=rows[-1][0]+rows[-1][1]
        full=source_residue(rows,cap,p)
        for L in (3,5,7,10,14,20,30):
            F=sum((c*Q(2,p)**s for s,e,c in rows[:L]),Q(0))
            H=rows[L][0]+rows[L][1]
            x=full%(2**H)
            A,B=minimum_pair(x,2**H,F)
            g=gcd(A,B)
            check(g&(g-1)==0,'minimum pair has no odd common content')
            a,b=A//g,B//g
            observed=(a-b*full)%(2**cap)
            V=cap if observed==0 else val(observed,2)
            check(V>=H-val(g,2),'full-content precision payment')
            if seed is not None:
                Y=(p-2)*seed+sign
                check((b*Y+sign*a)%2**V==0,'original source value, controls included')
                if sign==1:
                    check(0<b*Y+a<=Y*(a+b),'positive original integer ceiling')
            r=dict(name=name,L=L,H=H,V=V,minimum_height=str(A+B),
                   height_bits=bits(a+b),gain_bits=V-bits(a+b),
                   fixed_H_gain_bits=H-bits(A+B),image=[str(b),str(sign*a)],
                   root_parameter=str(Q(a,b)),F=str(F),content=str(g))
            records.append(r)
            print(json.dumps({k:v for k,v in r.items() if k not in ('F','minimum_height','image','content')}),flush=True)
    (OUTPUT / (Path(__file__).stem + '.json')).write_text(json.dumps(records,indent=2)+'\n')
    print('PASS:',tests,'exhaustive small cone minima and',len(records),'source optima')


if __name__=='__main__':
    main()

if __name__ == '__main__':
    raise SystemExit(CHECKER.finish())
