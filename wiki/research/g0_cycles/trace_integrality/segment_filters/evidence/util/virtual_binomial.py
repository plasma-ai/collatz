"""Balanced virtual-zero windows supply full-algebra literal descent.

For paired sources let U=6*(Y+2)^(-1)W. Its virtual letters are 20 2^t.
A two-term positive average is a literal word exactly under the tested
zero-window count and positive-adjacency conditions. Source integrality is
inherited before target integrality, via 5J and (Y+2)J integral.
"""

from checks import require
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sympy as sp

from common import rho,prim_period
from segment_checks import states

ROOT = Path(__file__).resolve().parents[1] / "output"
ROOT.mkdir(parents=True, exist_ok=True)


def shift(v,A):
    return list(v[1:])+[2**A*v[0]]


def power(v,n,A):
    q,r=divmod(n,len(v))
    z=list(v)
    for _ in range(r):z=shift(z,A)
    return [2**(q*A)*x for x in z]


def prefixes(e):
    out=[];s=0
    for a in e:out.append(s);s+=a
    return out


def conditions(tails):
    e=sum(([1,1]+[2]*t for t in tails),[])
    K,A=len(e),sum(e)
    if prim_period(e)!=K:return None
    zero=set();i=0
    for t in tails:zero.add(i+1);i+=t+2
    data=[]
    for n in range(2,K-1):
        counts=[sum((i+j)%K in zero for j in range(n)) for i in range(K)]
        r=min(counts)
        if max(counts)!=r+1:continue
        if any((i+n)%K in zero for i in zero):continue
        j=2*n-2*r-1
        denominator_safe=(3**n+2**j)%5==0
        data.append(dict(n=n,r=r,j=j,fifth_removed=denominator_safe))
    return e,zero,data


def fixture(tails):
    info=conditions(tails)
    require((info is not None), 'virtual_binomial: info is not None')
    e,zero,possible=info
    K,A=len(e),sum(e);D=2**A-3**K
    require((D>0), 'virtual_binomial: D > 0')
    b=D//gcd(D,rho(e,3))
    xs=states(e,b=b)
    require((all(x.denominator==1 for x in xs)), 'virtual_binomial: all((x.denominator == 1 for x in xs))')
    S=prefixes(e)
    h=[int(i in zero) for i in range(K)]
    U=[2**(s+t) for s,t in zip(S,h)]
    f=[e[i]+h[(i+1)%K]-h[i] for i in range(K)]
    require((set(f)=={0,2}), 'virtual_binomial: set(f) == {0, 2}')
    Jstates=[F(3*x-b,5) if i in zero else F(6*x-b,5) for i,x in enumerate(xs)]
    J=[a*x for a,x in zip(U,Jstates)]
    W=[2**s for s in S]
    C=[a*x for a,x in zip(W,xs)]
    require(([a+2*z for a,z in zip(shift(U,A),U)]==[6*x for x in W]), 'virtual_binomial: [a + 2 * z for a, z in zip(shift(U, A), U)] == [6 * x for x in W]')
    require(([a+2*z for a,z in zip(shift(J,A),J)]==[6*x for x in C]), 'virtual_binomial: [a + 2 * z for a, z in zip(shift(J, A), J)] == [6 * x for x in C]')
    require(([a-3*z for a,z in zip(shift(J,A),J)]==[b*x for x in U]), 'virtual_binomial: [a - 3 * z for a, z in zip(shift(J, A), J)] == [b * x for x in U]')
    require((all((5*x).denominator==1 for x in J)), 'virtual_binomial: all(((5 * x).denominator == 1 for x in J))')
    results=[]
    for row in possible:
        n,r,j=row['n'],row['r'],row['j']
        UU=power(U,n,A);JJ=power(J,n,A)
        # The sole odd normalization is 3. All other factors are powers 2.
        V=[F(a+2**j*z,3) for a,z in zip(UU,U)]
        H=[F(a+2**j*z,3) for a,z in zip(JJ,J)]
        require((all(v.denominator==1 and v.numerator&(v.numerator-1)==0 for v in V)), 'virtual_binomial: all((v.denominator == 1 and v.numerator & v.numerator - 1 == 0 for v in V))')
        hh=[int(v).bit_length()-1 for v in V]
        v=[hh[(i+1)%K]+(A if i==K-1 else 0)-hh[i] for i in range(K)]
        require((min(v)>=1), 'virtual_binomial: min(v) >= 1')
        zz=[a/z for a,z in zip(H,V)]
        require((zz==states(v,b=b)), 'virtual_binomial: zz == states(v, b=b)')
        require((max(zz)<max(xs)), 'virtual_binomial: max(zz) < max(xs)')
        admitted=all(x.denominator==1 for x in zz)
        if row['fifth_removed'] or D%5:
            require((admitted), 'virtual_binomial: admitted')
        require(((prim_period(v),max(zz))<(K,max(xs))), 'virtual_binomial: (prim_period(v), max(zz)) < (K, max(xs))')
        results.append(dict(**row,word=v,target_rank=[prim_period(v),str(max(zz))],
                            admitted=admitted,max_ratio=str(max(zz)/max(xs))))
    out=dict(tails=tails,K=K,A=A,D=D,b=b,E=D//gcd(D,b),source_rank=[K,str(max(xs))],
             zero_positions=sorted(zero),possible=results,
             safe_count=sum(r['fifth_removed'] or D%5!=0 for r in results))
    print('virtual binomial',tails,'K,A',K,A,'E',out['E'],
          'legal',len(results),'full-safe',out['safe_count'],flush=True)
    return out


def main():
    # Full symbolic two-tail formula and the third-tail compatibility.
    from segment_checks import polynomial,Z
    gamma=(Z**7+2048)/(64*Z**2*(Z+2))
    delta=(Z**6+2*Z**5+4*Z**4+16*Z**3-128*Z-512)/(64*Z**2*(Z+2))
    moves={2:[1,2,2,1],3:[2,1,2,1,2],4:[2,2,1,1,2,2]}
    for t,q in moves.items():
        p=[1,1]+[2]*t
        require((sp.cancel(polynomial(q).as_expr()-gamma*polynomial(p).as_expr()
                         -delta*(2**sum(p)-Z**len(p)))==0), 'virtual_binomial: sp.cancel(polynomial(q).as_expr() - gamma * polynomial(p).as_expr() - delta * (2 ** sum(p) - Z ** len(p))) == 0')
    specs=[[2,4],[3,4],[2,3,3,4,4],[2]+[3]*6,[2,2,2]+[3]*15,
           [2]*5+[5]*2,[2,5,2,5,2,2,2],
           [2,2,5,2,2,5,2],
           [2,6],[2,2,6],[2,2,2,6,6],[2,3,4,5,6]]
    out=[]
    for ts in specs:
        ee=sum(([1,1]+[2]*t for t in ts),[])
        if 2**sum(ee)>3**len(ee) and prim_period(ee)==len(ee):out.append(fixture(ts))
    (ROOT/'virtual_binomial.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
