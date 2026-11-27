"""Complete positive-cone test, followed by signed repairs on the same words.

Every nonzero coefficient of a positive filter contributes a shifted virtual
zero set to the target ones. Enumerate all unions of such translates having
exactly 2B positions. This is complete without a support-size or coefficient
bound. Regularity supplies the unique full polynomial for each word. Record
signed solutions too: failure of positive coefficients is not failure of
the signed source-transport frame.
"""

from checks import require
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
import json
import sympy as sp

from common import rho,prim_period
from segment_checks import Z,polynomial,states
from virtual_binomial import prefixes

ROOT = Path(__file__).resolve().parents[1] / "output"
ROOT.mkdir(parents=True, exist_ok=True)


def test(tails):
    e=sum(([1,1]+[2]*t for t in tails),[])
    K,A=len(e),sum(e);D=2**A-3**K
    b=D//gcd(D,rho(e,3));xs=states(e,b=b)
    require((D>0 and prim_period(e)==K), 'positive_cone: D > 0 and prim_period(e) == K')
    require((b%2 and all(x>0 and x.denominator==1 and x.numerator%2 for x in xs)), 'positive_cone: b % 2 and all((x > 0 and x.denominator == 1 and x.numerator % 2 for x in xs))')
    require((all(3*xs[i]+b==2**e[i]*xs[(i+1)%K] for i in range(K))), 'positive_cone: all((3 * xs[i] + b == 2 ** e[i] * xs[(i + 1) % K] for i in range(K)))')
    zeros=set();j=0
    for t in tails:zeros.add(j+1);j+=t+2
    B=len(zeros)
    S=prefixes(e);h=[int(i in zeros) for i in range(K)]
    f=[e[i]+h[(i+1)%K]-h[i] for i in range(K)]
    T=[s+x for s,x in zip(S,h)]
    U=[2**x for x in T]
    Jstates=[F(3*x-b,5) if i in zeros else F(6*x-b,5) for i,x in enumerate(xs)]
    J=[a*y for a,y in zip(U,Jstates)]
    G=sp.Poly(Z**K-2**A,Z,domain=sp.QQ)
    PU=polynomial(f).set_domain(sp.QQ)
    require((sp.gcd(PU,G).degree()==0), 'positive_cone: sp.gcd(PU, G).degree() == 0')
    inverse=sp.invert(PU,G)
    masks=[sum(1<<i for i in range(K) if (i+s)%K in zeros) for s in range(K)]
    seen={masks[0]};todo=[masks[0]];unions=set()
    while todo:
        mask=todo.pop()
        if mask.bit_count()==2*B:
            unions.add(mask);continue
        for m in masks:
            n=mask|m
            if n.bit_count()<=2*B and n not in seen:
                seen.add(n);todo.append(n)
    print('unions',tails,'partial',len(seen),'complete',len(unions),flush=True)
    def shift(v):return v[1:]+[2**A*v[0]]
    rows=[];counts=dict(positive=0,positive_safe_strict=0,signed_safe_strict=0,
                        signed_integral_strict=0)
    for mask in sorted(unions):
        v=[1 if (mask>>i)&1 else 2 for i in range(K)]
        Q=sp.rem(polynomial(v)*inverse,G)
        coeff=[F(Q.nth(i)) for i in range(K)]
        positive=all(c>=0 for c in coeff)
        # Anchor 0 is sufficient up to a rotation for the positive cone.
        # Do not impose that restriction on the signed extension: every
        # union-derived word must receive its certificate/rank test.
        if positive and coeff[0]==0:continue
        if positive:counts['positive']+=1
        atminus=sum(c*(-2)**i for i,c in enumerate(coeff))
        den=lcm(*(c.denominator for c in coeff),(atminus/5).denominator)
        safe=gcd(D,den)==1
        ys=states(v,b=b)
        admitted=all(y.denominator==1 for y in ys)
        require((all(3*ys[i]+b==2**v[i]*ys[(i+1)%K] for i in range(K))), 'positive_cone: all((3 * ys[i] + b == 2 ** v[i] * ys[(i + 1) % K] for i in range(K)))')
        if admitted:require((all(y>0 and y.numerator%2 for y in ys)), 'positive_cone: all((y > 0 and y.numerator % 2 for y in ys))')
        if safe:require((admitted), 'positive_cone: admitted')
        strict=(prim_period(v),max(ys))<(K,max(xs)) and prim_period(v)>1
        if positive:require((max(ys)<=max(xs)), 'positive_cone: max(ys) <= max(xs)')
        if not positive and admitted and strict:counts['signed_integral_strict']+=1
        if safe and strict:counts['positive_safe_strict' if positive else 'signed_safe_strict']+=1
        if positive or (safe and strict):
            VV=[F(0)]*K;HH=[F(0)]*K;Us=list(U);Js=list(J)
            for c in coeff:
                VV=[x+c*z for x,z in zip(VV,Us)]
                HH=[x+c*z for x,z in zip(HH,Js)]
                Us=shift(Us);Js=shift(Js)
            require((VV==[2**a for a in prefixes(v)]), 'positive_cone: VV == [2 ** a for a in prefixes(v)]')
            require((HH==[a*z for a,z in zip(VV,ys)]), 'positive_cone: HH == [a * z for a, z in zip(VV, ys)]')
            rows.append(dict(word=v,coefficients=list(map(str,coeff)),positive=positive,
                             support=sum(c!=0 for c in coeff),negative=sum(c<0 for c in coeff),
                             full_D_safe=safe,admitted=admitted,strict_rank=strict,
                             gcd_with_D=gcd(D,den),target_rank=[prim_period(v),str(max(ys))]))
    print('cone',tails,counts,flush=True)
    return dict(tails=tails,K=K,A=A,D=D,b=b,E=D//gcd(D,b),
                source_rank=[K,str(max(xs))],virtual_denominators=sorted({y.denominator for y in Jstates}),
                partial_unions=len(seen),complete_unions=len(unions),counts=counts,filters=rows)


def main():
    out=[test([2,3,3,4,4]),test([2]*5+[5]*2),test([2,3,4,5,6])]
    (ROOT/'positive_cone.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
