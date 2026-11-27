"""The price of the retained boundary slice and the next delayed output."""
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import json
import sys

from first_return import pairs, block, form, long_row, balanced, val2


def exceptional_row(K,w,u,v):
    k=K+4
    c=[0]*(k+1)
    for j,n in ((0,6*w),(1,-w),(2,5*w//2),(3,-w//2),
                (k-2,6*(w-1)),(k-1,-9*(w-1)),(k,2*(w-1))):
        c[j]+=n
    b=(u-(5*w-3))//2-v
    for j,n in ((1,12),(2,-18),(3,3),(4,1)):
        c[j]+=b*n
    for j,n in ((k-2,-2),(k-1,3),(k,-1)):
        c[j]-=v*n
    return c


def double_zero(y,t,c):
    e,b,q,K,k,w=block(y)
    if not (K >= 2 and t % 2):
        raise AssertionError('Failed obligation: K >= 2 and t % 2')
    ell=(w-1)*t-b*c
    s=2*(2**K-1)*ell+(2*w-1)*t
    S=2**K*ell
    D0=q*t+(2-2**K)*c
    if not (s - S == b * D0):
        raise AssertionError('Failed obligation: s - S == b * D0')
    middle=-s*q-(2**K-1)*c
    first=D0-middle-c
    cc=balanced(S,e)+[0]*(K+1)
    cc[e]+=first
    cc[e+1]+=middle
    cc[k]+=c
    return cc,dict(s=s,S=S,ell=ell,t=t,c=c)


def score(c,z,T=0):
    aT,ET,y=pairs(z,T)[-1]
    pr=pairs(y,len(c)+3)
    A,B=form(c,pr,2)
    A,B=A*aT,A*ET+2**T*B
    f=A*z+B
    if not f:
        return None
    g=gcd(A,B)
    N=val2(f)
    return dict(F2=[A,B],g=g,N=N,Q=Q(2**N*g,abs(A)+abs(B)),
                price=sum(map(abs,c)))


def main(path):
    counts=dict(boundary_price=0,delay_pullback=0,double_zero_parameter=0)
    for K in (3,9,21,39):
        k=K+4
        for w in (2,20,722):
            y=(2**k*(w-1)-2)//9
            if not (9 * y == 2 ** k * (w - 1) - 2):
                raise AssertionError('Failed obligation: 9 * y == 2 ** k * (w - 1) - 2')
            pr=pairs(y,k+2)
            for u in (-11,-1,1,3,17):
                for v in (-2*w,1-w,0,3,w):
                    cc=exceptional_row(K,w,u,v)
                    B=sum(map(abs,cc))
                    if not (form(cc, pr) == (9, -9 * y)):
                        raise AssertionError('Failed obligation: form(cc, pr) == (9, -9 * y)')
                    if not (form(cc, pr, 1) == (9 * u, 2 * u + 2 ** k * v)):
                        raise AssertionError('Failed obligation: form(cc, pr, 1) == (9 * u, 2 * u + 2 ** k * v)')
                    if not (B * (2 ** k + 2) >= 9 * y):
                        raise AssertionError('Failed obligation: B * (2 ** k + 2) >= 9 * y')
                    if not (13 * B >= w + abs(u) + abs(v)):
                        raise AssertionError('Failed obligation: 13 * B >= w + abs(u) + abs(v)')
                    if not (B <= 112 * w + 17 * abs(u) + 40 * abs(v)):
                        raise AssertionError('Failed obligation: B <= 112 * w + 17 * abs(u) + 40 * abs(v)')
                    counts['boundary_price']+=1

    cases=[]
    for z in list(range(2,150))+[703,77032]:
        for T,(aT,ET,y) in enumerate(pairs(z,55)[:-1]):
            if y%2:
                continue
            e,b,q,K,k,w=block(y)
            if K<2:
                continue
            rho,c=2*w-1,w-1
            cc=long_row(e,K,w,rho,c)
            pr=pairs(y,k+3)
            if not (form(cc, pr)[0] * y + form(cc, pr)[1] == 0):
                raise AssertionError('Failed obligation: form(cc, pr)[0] * y + form(cc, pr)[1] == 0')
            if not (form(cc, pr, 1)[0] * y + form(cc, pr, 1)[1] == 0):
                raise AssertionError('Failed obligation: form(cc, pr, 1)[0] * y + form(cc, pr, 1)[1] == 0')
            f2=form(cc,pr,2)
            r=val2(w)
            M=4*w-3
            if K>=3 and r>=2:
                U,V=2*w-3,3*(w-1)
                G=(b*U,-2**e*U+2**k*V)
                if not (f2 == (-M * G[0], -M * G[1])):
                    raise AssertionError('Failed obligation: f2 == (-M * G[0], -M * G[1])')
                pull=(G[0]*aT,G[0]*ET+2**T*G[1])
                g=gcd(*pull)
                if not (w % g == 0 and all((n == 3 for n in prime_factors(g)))):
                    raise AssertionError('Failed obligation: w % g == 0 and all((n == 3 for n in prime_factors(g)))')
                got=score(cc,z,T)
                if not (got['Q'] < 1):
                    raise AssertionError("Failed obligation: got['Q'] < 1")
                category='K>=3, exit depth>=2: Q<1'
            elif K>=3:
                U,V=8*w*w-12*w+3,(w-1)*(12*w-5)
                G=(b*U,-2**e*U+2**k*V)
                if not (f2 == (-G[0], -G[1])):
                    raise AssertionError('Failed obligation: f2 == (-G[0], -G[1])')
                pull=(G[0]*aT,G[0]*ET+2**T*G[1])
                g=gcd(*pull)
                if not (11 * (2 * w - 1) % g == 0):
                    raise AssertionError('Failed obligation: 11 * (2 * w - 1) % g == 0')
                got=score(cc,z,T)
                if not (got['N'] == T + k + 1 and got['Q'] < Q(4, w - 1)):
                    raise AssertionError("Failed obligation: got['N'] == T + k + 1 and got['Q'] < Q(4, w - 1)")
                category='K>=3, exit depth=1: Q<4/(w-1)'
            elif r>=2:
                Pk=pr[k][:2]
                if not (f2 == (-M * M * Pk[0], -M * M * Pk[1])):
                    raise AssertionError('Failed obligation: f2 == (-M * M * Pk[0], -M * M * Pk[1])')
                got=score(cc,z,T)
                at,Et,wt=pairs(z,T+k)[-1]
                g=gcd(at,Et)
                prefixQ=Q(2**(T+k+r)*g,at+Et)
                if not (wt == w and got['Q'] == prefixQ):
                    raise AssertionError("Failed obligation: wt == w and got['Q'] == prefixQ")
                category='K=2, exit depth>=2: exact ordinary prefix'
            else:
                U,V=16*w*w-18*w+3,48*w*w-62*w+17
                if not (f2 == (-b * U, -2 ** e * V)):
                    raise AssertionError('Failed obligation: f2 == (-b * U, -2 ** e * V)')
                got=score(cc,z,T)
                if not (got['g'] == 1 and got['Q'] < 1):
                    raise AssertionError("Failed obligation: got['g'] == 1 and got['Q'] < 1")
                category='K=2, exit depth=1: Q<1'
            counts['delay_pullback']+=1
            if len(cases)<20 or not any(x['category']==category for x in cases):
                got['Q']=str(got['Q'])
                cases.append(dict(z=z,T=T,y=y,e=e,K=K,w=w,category=category,
                                  coefficients=cc,**got))

    # The complete two-zero parameterization, including S != 0. A finite
    # search tests whether the selected S=0 exclusions extend to it.
    best=[]
    for y in range(2,800,2):
        e,b,q,K,k,w=block(y)
        if K<2 or e>3:
            continue
        pr=pairs(y,k+3)
        found=None
        for t in (-9,-5,-3,-1,1,3,5,9):
            for c in range(-12,13):
                cc,params=double_zero(y,t,c)
                for shift in (0,1):
                    A,B=form(cc,pr,shift)
                    if not (A * y + B == 0 and A % 2):
                        raise AssertionError('Failed obligation: A * y + B == 0 and A % 2')
                Bprice=sum(map(abs,cc))
                lower=min(Q(2**K,3**(e-1)),
                          Q((2*w-1)*(2**K*(w-1)+1),2**K-1))
                if not (Bprice >= lower):
                    raise AssertionError('Failed obligation: Bprice >= lower')
                counts['double_zero_parameter']+=1
                got=score(cc,y)
                if got and params['S'] and (found is None or got['Q']>found['Q']):
                    found=dict(y=y,e=e,K=K,w=w,coefficients=cc,**params,**got)
        if found and found['Q']>1:
            best.append(found)
    best.sort(key=lambda x:x['Q']/x['y'],reverse=True)
    best=best[:8]
    for x in best:
        x['Q']=str(x['Q'])
    Path(path).write_text(json.dumps(dict(counts=counts,selected_delay_cases=cases,
                                         mixed_head_counterexamples=best),indent=2)+'\n')
    print(json.dumps(counts,sort_keys=True))
    for x in best[:3]:
        print(json.dumps(x))
    print('PASS: price comparisons and delay case split, with mixed heads retained.')


def prime_factors(n):
    out=[]
    p=2
    while p*p<=n:
        while n%p==0:
            out.append(p)
            n//=p
        p+=1
    if n>1:
        out.append(n)
    return out


if __name__=='__main__':
    main(sys.argv[1])
