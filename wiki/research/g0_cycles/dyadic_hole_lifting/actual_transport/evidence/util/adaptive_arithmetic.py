"""Adaptive expansion of actual primitive coefficients at delta=1/8 for tests."""
from fractions import Fraction as F
import residual_arithmetic as p

def power_bits(c):
    sg=1 if c>0 else -1
    n=abs(c)
    return [F(sg*(1<<j)) for j in range(n.bit_length()) if n>>j&1]


def expand(f1,f2,xs,w,h,denom=8):
    a=min(f1['coeff'].keys()|f2['coeff'].keys())
    last=max(f1['coeff'].keys()|f2['coeff'].keys())
    mu={a:F(1)}
    for i in range(a,last):mu[i+1]=3*mu[i]/2**w[i]
    large=[f['g']**denom>=2**h and f['g']>1 for f in (f1,f2)]
    effective=[1 if b else f['g'] for b,f in zip(large,(f1,f2))]
    G=effective[0]*effective[1]
    terms=[]
    tags=[]
    for j,(sg,f) in enumerate(zip([1,-1],(f1,f2))):
        if large[j]:
            pcs=[(i,c) for i,v in f['coeff'].items() for c in power_bits(v)]
            dg=(f['g']+1).bit_length()-1
            width=max(p.lg(xs[i]) for i in f['coeff'])-min(p.lg(xs[i]) for i in f['coeff'])
            p.require(len(pcs)<=3*(width//dg+1),'bounded geometric quotient term count')
        else:pcs=f['terms']
        other=effective[1-j]
        multipliers=[F(1)] if other==1 else [F(other+1),F(-1)]
        for i,c in pcs:
            for v in multipliers:
                z=sg*f['u']*v*c*mu[i]
                terms.append(z)
                tags.append(dict(label=i,coefficient=str(sg*f['u']*v*c)))
    d=p.detail(f1,f2,xs,w)
    p.require(sum(terms)==G*F(d['R']),'adaptive primitive identity')
    p.require(all(p.unit(t) for t in terms),'pure 2,3 units')
    U=max(2**f['s']*3**f['t'] for f in (f1,f2))
    p.require(all(abs(t)>=F(1,8*U) for t in terms),'every term has an absolute floor')
    p.require(G**denom<=2**(2*h),'only small divisors remain')
    if not sum(terms):
        p.require(F(d['gap'])==0 or abs(F(d['gap']))>=2,'exact alias spacing')
        return dict(labels=d['labels'],primitive_divisors=d['divisors'],large=large,
                    effective_divisor=G,h=h,delta=f'1/{denom}',terms=list(map(str,terms)),
                    tags=tags,optimal=None,offset_ratio=None,surviving_floor_ratio=None,detail=d)
    # Selected examples have small geometric quotients. No exponential search
    # is attempted when a general adaptive expansion has many coordinates.
    p.require(len(terms)<=26,'declared exact subset-test size')
    opt=p.optimal_residual(list(map(str,terms)))
    B=max(abs(F(t)) for t in opt['residual'])/G
    p.require(B>=F(1,8*G*U),'surviving floor independent of deletion loss')
    return dict(labels=d['labels'],primitive_divisors=d['divisors'],large=large,
                effective_divisor=G,h=h,delta=f'1/{denom}',terms=list(map(str,terms)),
                tags=tags,optimal=opt,offset_ratio=str(abs(F(d['C']))/B),
                surviving_floor_ratio=str(8*G*U*B),detail=d)
