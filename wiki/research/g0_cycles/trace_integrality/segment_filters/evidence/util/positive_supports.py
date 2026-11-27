"""Complete positive-filter support tests on the retained paired fixtures.

The virtual word has letters 0 and 2. Positivity of coefficients forces
each target letter to be 1 or 2. Its ones are exactly the union of shifted
virtual-zero sets, which must have cardinality twice the original zero
count. This determines the target word from the support before solving any
coefficient or target integrality condition. Regularity makes each linear
kernel at most one-dimensional; no coefficient range is imposed.
"""

from checks import require
from fractions import Fraction as F
from itertools import combinations
from math import gcd,lcm
from pathlib import Path
import json
import sympy as sp

from common import rho,prim_period
from segment_checks import Z,polynomial,states
from virtual_binomial import prefixes

ROOT = Path(__file__).resolve().parents[1] / "output"
ROOT.mkdir(parents=True, exist_ok=True)


def test(tails,max_support=4):
    e=sum(([1,1]+[2]*t for t in tails),[])
    K,A=len(e),sum(e);D=2**A-3**K
    require((D>0 and prim_period(e)==K), 'positive_supports: D > 0 and prim_period(e) == K')
    b=D//gcd(D,rho(e,3));xs=states(e,b=b)
    S=prefixes(e);zeros=set();i=0
    for t in tails:zeros.add(i+1);i+=t+2
    h=[int(i in zeros) for i in range(K)]
    T=[s+x for s,x in zip(S,h)]
    f=[e[i]+h[(i+1)%K]-h[i] for i in range(K)]
    require((set(f)=={0,2}), 'positive_supports: set(f) == {0, 2}')
    require((sp.gcd(polynomial(f),sp.Poly(Z**K-2**A,Z)).degree()==0), 'positive_supports: sp.gcd(polynomial(f), sp.Poly(Z ** K - 2 ** A, Z)).degree() == 0')
    Cstates=[F(3*x-b,5) if i in zeros else F(6*x-b,5) for i,x in enumerate(xs)]
    def height(i):q,r=divmod(i,K);return T[r]+q*A
    columns=[[2**(height(i+s)-T[s]) for i in range(K+1)] for s in range(K)]
    masks=[sum(1<<i for i in range(K) if (i+s)%K in zeros) for s in range(K)]
    counters={};rows=[]
    for width in range(2,max_support+1):
        count=dict(supports=0,correct_union=0,kernel=0,positive=0,full_D_safe=0,
                   actually_integral=0,strict_rank=0)
        for rest in combinations(range(1,K),width-1):
            support=(0,)+rest;count['supports']+=1
            union=0
            for s in support:union|=masks[s]
            if union.bit_count()!=2*len(zeros):continue
            count['correct_union']+=1
            v=[1 if (union>>i)&1 else 2 for i in range(K)]
            require((sum(v)==A), 'positive_supports: sum(v) == A')
            M=sp.Matrix([[columns[s][i+1]-2**v[i]*columns[s][i]
                          for s in support] for i in range(K)])
            kernel=M.nullspace()
            require((len(kernel)<=1), 'positive_supports: len(kernel) <= 1')
            if not kernel:continue
            count['kernel']+=1
            bb=[F(x) for x in kernel[0]]
            if all(x<0 for x in bb):bb=[-x for x in bb]
            if not all(x>0 for x in bb):continue
            count['positive']+=1
            total=sum(bb)
            weights=[x/total for x in bb]
            coeff=[x/2**T[s] for s,x in zip(support,weights)]
            Fminus2=sum(c*(-2)**s for s,c in zip(support,coeff))
            q=lcm(*(c.denominator for c in coeff),(Fminus2/5).denominator)
            safe=gcd(q,D)==1
            count['full_D_safe']+=safe
            powers=[sum(x*columns[s][i] for s,x in zip(support,weights)) for i in range(K)]
            require((powers==[2**a for a in prefixes(v)]), 'positive_supports: powers == [2 ** a for a in prefixes(v)]')
            H=[sum(x*columns[s][i]*Cstates[(i+s)%K]
                   for s,x in zip(support,weights)) for i in range(K)]
            ys=[c/w for c,w in zip(H,powers)]
            require((ys==states(v,b=b)), 'positive_supports: ys == states(v, b=b)')
            admitted=all(y.denominator==1 for y in ys)
            if safe:require((admitted), 'positive_supports: admitted')
            count['actually_integral']+=admitted
            # Literal positivity forces exactly 0 or 1/3 peak mass.
            for i in range(K):
                peak=sum(x*columns[s][i] for s,x in zip(support,weights)
                         if (i+s-1)%K in zeros)/powers[i]
                require((peak in (0,F(1,3))), 'positive_supports: peak in (0, F(1, 3))')
            require((max(ys)<=max(xs)), 'positive_supports: max(ys) <= max(xs)')
            strict=(prim_period(v),max(ys))<(K,max(xs))
            count['strict_rank']+=strict
            if width>=3:require((max(ys)<max(xs)), 'positive_supports: max(ys) < max(xs)')
            rows.append(dict(support=support,weights=list(map(str,weights)),
                             polynomial_coefficients=list(map(str,coeff)),
                             value_at_minus_two=str(Fminus2),certificate_denominator=q,
                             gcd_with_D=gcd(q,D),full_D_safe=safe,word=v,
                             admitted=admitted,strict_rank=strict,
                             target_rank=[prim_period(v),str(max(ys))]))
        counters[width]=count
        print('positive',tails,'width',width,count,flush=True)
    out=dict(tails=tails,K=K,A=A,D=D,b=b,E=D//gcd(D,b),
             counters=counters,source_rank=[K,str(max(xs))],filters=rows)
    return out


def main():
    out=[test([2,3,3,4,4]),test([2]*5+[5]*2),test([2,6]),test([2,3,4,5,6])]
    (ROOT/'positive_supports.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
