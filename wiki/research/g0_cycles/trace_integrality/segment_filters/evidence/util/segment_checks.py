"""Exact attacks on uniform segment substitution and its claimed extensions.

All generated data stays in the ignored evidence output directory.
The fixtures are rebuilt from words, not from cached success summaries.
"""

from checks import require
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import json
import sympy as sp

from common import rho, sig, compositions, prim_period

ROOT = Path(__file__).resolve().parents[1] / "output"
ROOT.mkdir(parents=True, exist_ok=True)
Z = sp.Symbol("Z")


def polynomial(word):
    pre = 0
    out = 0
    for i, a in enumerate(word):
        out += 2**pre * Z**(len(word)-1-i)
        pre += a
    return sp.Poly(out, Z)


def states(word, m=3, b=1):
    word = list(word)
    d = 2**sum(word) - m**len(word)
    return [F(b*rho(word[i:]+word[:i], m), d) for i in range(len(word))]


def support(e, v):
    common = sp.gcd(polynomial(e), sp.Poly(Z**len(e)-2**sum(e), Z))
    remainder = sp.rem(polynomial(v), common)
    return common.as_expr(), remainder.as_expr(), remainder.is_zero


def coefficients(word, lam=F(1)):
    a, b = lam, F(0)
    out = [(a, b)]
    for step in word:
        a, b = 3*a/2**step, (3*b + 4-2**step)/2**step
        out.append((a,b))
    return out


def dominance(p, v, lam):
    source = coefficients(p)
    target = coefficients(v, lam)
    target.append(tuple(lam*u for u in source[-1]))
    witness = []
    for a,b in target:
        good = [i for i,(u,w) in enumerate(source) if a <= u and b < w]
        require((good), 'segment_checks: good')
        witness.append(good[0])
    return witness


def uniform_checks():
    moves = {
        3: ([1,3,1,1,3,1,1], F(175,81)),
        4: ([1,1,1,3,1,3,1,1], F(121,81)),
        5: ([1,1,1,2,1,4,1,1,1], F(121,81)),
    }
    result = {}
    for r,(v,lam) in moves.items():
        p = [1]*r + [2]*4
        require((sig(v,1,3) == lam*sig(p,1,3)), 'segment_checks: sig(v, 1, 3) == lam * sig(p, 1, 3)')
        def defect(w):
            return (4-Z)*polynomial(w).as_expr()-(2**sum(w)-Z**len(w))
        gamma = sp.factor(defect(v)/defect(p))
        require((gamma.subs(Z,3) == sp.Rational(lam.numerator,lam.denominator)), 'segment_checks: gamma.subs(Z, 3) == sp.Rational(lam.numerator, lam.denominator)')
        witness = dominance(p,v,lam)
        cases = []
        for tails in [(4,5),(5,6),(7,8),(4,8,5),(7,4,8),(8,8,9)]:
            e = sum(([1]*r+[2]*t for t in tails), [])
            w = sum((v+[2]*(t-4) for t in tails), [])
            d=2**sum(e)-3**len(e)
            if d <= 0:
                continue
            b=d//gcd(d,rho(e,3))
            xs,ys=states(e,b=b),states(w,b=b)
            require((all(x.denominator == 1 for x in xs+ys)), 'segment_checks: all((x.denominator == 1 for x in xs + ys))')
            require((max(ys)<max(xs)), 'segment_checks: max(ys) < max(xs)')
            common,rem,ok=support(e,w)
            require((ok), 'segment_checks: ok')
            cases.append(dict(tails=tails,b=b,K=len(e),A=sum(e),
                              source_max=str(max(xs)),target_max=str(max(ys)),
                              missing_mode_polynomial=str(common)))
        result[r]=dict(source=p,target=v,ratio=str(lam),gamma=str(gamma),
                       domination_witness=witness,cases=cases)
    return result


def mixed_checks():
    q={4:[1,1,1,3,1,3,1,1,2,2,2],
       5:[1,1,1,2,1,4,1,1,1,2,2,2],
       6:[1,1,1,2,2,2,2,1,1,1,2,2,2]}
    lam=F(3267,16384)
    for r,v in q.items():
        p=[2]*7+[1]*r
        require((sig(v,1,3)==lam*sig(p,1,3)), 'segment_checks: sig(v, 1, 3) == lam * sig(p, 1, 3)')
        dominance(p,v,lam)
    out=[]
    for n in (2,3):
        for cores in product((4,5,6),repeat=n):
            if len(set(cores)) < 2:
                continue
            for extra in ((0,)*n, tuple(i%2 for i in range(n))):
                e=sum(([2]*7+[1]*r+[2]*t for r,t in zip(cores,extra)),[])
                v=sum((q[r]+[2]*t for r,t in zip(cores,extra)),[])
                d=2**sum(e)-3**len(e)
                if d<=0:
                    continue
                b=d//gcd(d,rho(e,3))
                xs,ys=states(e,b=b),states(v,b=b)
                require((sig(v,1,3)==lam*sig(e,1,3)), 'segment_checks: sig(v, 1, 3) == lam * sig(e, 1, 3)')
                require((all(x.denominator==1 for x in xs+ys)), 'segment_checks: all((x.denominator == 1 for x in xs + ys))')
                require(((prim_period(v),max(ys))<(prim_period(e),max(xs))), 'segment_checks: (prim_period(v), max(ys)) < (prim_period(e), max(xs))')
                common,rem,ok=support(e,v)
                out.append(dict(cores=cores,extra=extra,K=len(e),A=sum(e),
                                b=b,source_rank=[prim_period(e),str(max(xs))],
                                target_rank=[prim_period(v),str(max(ys))],
                                common=str(common),remainder=str(rem),support=bool(ok)))
    return dict(ratio=str(lam),moves=q,cases=out)


def counterexamples():
    # Last exponent never appears in rho; fixed length is not enough.
    require((rho([1,2],3)==rho([1,3],3)==5), 'segment_checks: rho([1, 2], 3) == rho([1, 3], 3) == 5')
    # Integer lambda at a rational centre is not an integrality certificate.
    e=[1,1,1,2,1,1,4]
    v=[1,1,1,1,1,1,5]
    d=2**sum(e)-3**len(e)
    c=F(2*rho(e,3)-rho(v,3),d)
    require((sig(v,c,3)==2*sig(e,c,3)), 'segment_checks: sig(v, c, 3) == 2 * sig(e, c, 3)')
    require((states(e)[0]==-17 and states(v)[0].denominator==139), 'segment_checks: states(e)[0] == -17 and states(v)[0].denominator == 139')
    # U itself does not preserve singular support, even for literal integer
    # descents at a common forcing. Find the least complete-class witness.
    singular=[1,1,1,2,1,2,2,2]
    d0=2**sum(singular)-3**len(singular)
    xs=states(singular,b=d0)
    witness=None
    for w in compositions(sum(singular),len(singular)):
        ys=states(w,b=d0)
        if prim_period(w)<=1 or not (prim_period(w),max(ys))<(prim_period(singular),max(xs)):
            continue
        common,rem,ok=support(singular,w)
        if ok:
            continue
        ratio=F(sig(w,1,3),sig(singular,1,3))
        require(((xs[0]-d0)%ratio.denominator==0), 'segment_checks: (xs[0] - d0) % ratio.denominator == 0')
        require((all(x.denominator==1 for x in xs+ys)), 'segment_checks: all((x.denominator == 1 for x in xs + ys))')
        witness=dict(source=singular,target=w,b=d0,D=d0,ratio=str(ratio),
                     source_rank=[prim_period(singular),str(max(xs))],
                     target_rank=[prim_period(w),str(max(ys))],
                     common=str(common),remainder=str(rem))
        break
    require((witness is not None), 'segment_checks: witness is not None')
    return dict(rho_injectivity=dict(P=[1,2],Q=[1,3],rho=5),
                rational_centre=dict(source=e,target=v,c=str(c),ratio=2,
                                     source_start=-17,target_start=str(states(v)[0])),
                singular_support=witness)


def main():
    out=dict(counterexamples=counterexamples(),uniform=uniform_checks(),mixed=mixed_checks())
    (ROOT/'segment_checks.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps(out['counterexamples'],indent=2))
    print('Uniform core cases',sum(len(x['cases']) for x in out['uniform'].values()))
    print('Mixed cases',len(out['mixed']['cases']),
          'unsupported',sum(not x['support'] for x in out['mixed']['cases']))


if __name__=='__main__':
    main()
