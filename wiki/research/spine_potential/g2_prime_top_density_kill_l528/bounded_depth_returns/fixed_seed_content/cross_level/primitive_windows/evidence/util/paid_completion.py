"""Paid full-odd completion using the actual delayed source-zero module.

Two choices are compared: its least-price odd zero vector and its least
positive image multiplier, constructed by integral Bezout coefficients. The
construction reports every original prefix coefficient and actual price.
"""
from pathlib import Path
from evidence_paths import output_path
from fractions import Fraction
from math import gcd
import json
import linear_exits as al
import adaptive_kernels as ad
ker, ar = al.ker, al.ar


def completion(z, bank, H, J, w, zero, square=False):
    rows = ker.rows(z,bank,H,J) if square else al.rows(bank,H,J)
    rho = [sum(map(abs,ker.coeff(e,z) if square else al.coeff(e))) for e in bank]
    aa = [e['a']**2 if square else e['a'] for e in bank]
    F = ker.mix(w,rows); G=ker.mix(zero,rows)
    ev=ker.val(F,z)
    if ev<0:
        w=tuple(-x for x in w); F=tuple(-x for x in F); ev=-ev
    if G[0]<0:
        zero=tuple(-x for x in zero); G=tuple(-x for x in G)
    # Square rows have common dyadic content 2^d. Work in its exact quotient.
    d=ar.v2(z) if square else 0
    al.need(ar.v2(F[0])==d and ar.v2(G[0])==d,'odd leading coordinates after common dyadic factor')
    a=F[0]//2**d; lam=G[0]//2**d; ev//=2**d
    al.need(ker.val(G,z)==0 and lam>0,'genuine actual source-zero image')
    M=ar.v2(ev); q=ev//2**M
    s=lam//gcd(lam,a)
    mod=s*q; h=gcd(lam,mod); P=mod//h
    al.need((s*a)%h==0 and P%2==1,'integral odd completion modulus')
    t0=(-(s*a//h)*pow(lam//h,-1,P))%P if P>1 else 0
    if t0%2:
        t0+=P
    a0=(s*a+lam*t0)//mod; step=2*lam//h
    target=(Fraction(2**M,z)-a0)/step
    b=target.numerator//target.denominator
    cand=[]
    for m in (b,b+1):
        t=t0+2*P*m
        ww=tuple(s*u+t*v for u,v in zip(w,zero))
        gg=0
        for x in ww:
            gg=gcd(gg,x)
        al.need(gg%2==1,'raw common divisor is odd')
        ww=tuple(x//gg for x in ww)
        FF=ker.mix(ww,rows); g=gcd(*FF); prim=tuple(x//g for x in FF)
        al.need(ker.val(prim,z)==2**M,'full primitive evaluation is a pure power')
        al.need(ad.dot(ww,aa)%2==1,'genuine odd initial multiplier retained')
        for j in range(J):
            rr=ker.rows(z,bank,H,j) if square else al.rows(bank,H,j)
            al.need(ker.val(ker.mix(ww,rr),z)==0,'same first-failure time retained')
        cost=sum(abs(x)*r for x,r in zip(ww,rho))
        cand.append((sum(map(abs,prim)),cost,ww,FF,prim,t))
    height,cost,ww,FF,prim,t=min(cand)
    return dict(Q=Fraction(2**M,height),price=cost,weights=ww,row=FF,primitive=prim,
                precision=M,scale=s,zero_weight=t,primitive_leading_step=step,
                zero_multiplier=lam)


def least_zero_image(z,bank,H,R,J,square):
    if square:
        ns=[e['a']*z+e['b'] for e in bank]
        C=[[n*n for n in ns],[e['a']*n for e,n in zip(bank,ns)]]
        rr=lambda j:ker.rows(z,bank,H,j)
    else:
        C=[]; rr=lambda j:al.rows(bank,H,j)
    C += [[ker.val(F,z) for F in rr(j)] for j in range(1,J+1)]
    K=ad.saturated(C,len(bank))
    RR=rr(J)
    image=[ker.mix(w,RR)[0] for w in K]
    g=0; w=[0]*len(bank)
    for u,a in zip(K,image):
        h,s,t=ar.egcd(g,a)
        w=[s*x+t*y for x,y in zip(w,u)]
        g=h
    if g<0:
        g=-g; w=[-x for x in w]
    al.need(ker.mix(w,RR)==(g,-z*g),'least zero image from exact Bezout construction')
    return w


def main():
    data=json.loads(output_path('adaptive_kernels.json').read_text())
    records=[]
    for rec in data:
        if rec.get('verdict') or rec['R'] not in (1,2):
            continue
        z=rec['z']; H=ker.generalized_history(z,1500,3,1,False)
        byT={e['T']:e for e in ker.generalized_exits(z,H)}
        bank=[byT[t] for t in rec['times']]
        w=rec['nonzero']['weights']; zero=rec['zero'].get('weights')
        if not zero:
            continue
        least=least_zero_image(z,bank,H,rec['R'],rec['J'],rec['square'])
        r=dict(z=z,R=rec['R'],N=rec['N'],square=rec['square'],before=rec['nonzero']['Q'],
               cheapest_zero=completion(z,bank,H,rec['J'],w,zero,rec['square']),
               least_image=completion(z,bank,H,rec['J'],w,least,rec['square']))
        records.append(r)
    output_path(Path(__file__).stem + '.json').write_text(json.dumps(records,indent=2,default=str)+'\n')
    for rec in records:
        print(json.dumps({k:v for k,v in rec.items() if k not in ('cheapest_zero','least_image')} |
                         {k:{a:rec[k][a] for a in ('Q','price','primitive_leading_step','zero_multiplier')}
                          for k in ('cheapest_zero','least_image')},default=str))


if __name__=='__main__':
    main()
