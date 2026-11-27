"""Exact C-only delayed image for an arbitrary ordinary exit word."""
from fractions import Fraction as Q
from math import gcd, lcm
from pathlib import Path
import json
import sys

from first_return import pairs, block, form, val2
from long_delay import circuit


def coefficients(w,n):
    """r_i is c_(k-i+1)/rho; D is the exact root conductor."""
    pr=pairs(w,n)
    delta=[None]+[2**s*pr[s][2]-(w-1)-2**s for s in range(1,n+1)]
    L=2*w-1
    if not (delta[1] == L):
        raise AssertionError('Failed obligation: delta[1] == L')
    rr=[None]
    for i in range(1,n):
        rr.append((Q((2**i-1)*(w-1))-
                   sum(delta[s]*rr[i-s+1] for s in range(2,i+1)))/L)
    D=lcm(*(x.denominator for x in rr[1:])) if n>1 else 1
    H=Q(1+2**(n+1)*(w-1))
    for s in range(2,n+1):
        aa,EE,_=pr[s]
        deltaJ=2**(s+1)-1-aa-2*EE
        H+=deltaJ*rr[n-s+1]
    J=D*H
    if not (J.denominator == 1 and J.numerator % 2):
        raise AssertionError('Failed obligation: J.denominator == 1 and J.numerator % 2')
    return rr,D,int(J)


def canonical(e,K,w,n):
    if not (K >= n + 1):
        raise AssertionError('Failed obligation: K >= n + 1')
    k=e+K
    rr,D,J=coefficients(w,n)
    cc=[0]*(k+1)
    for i in range(1,n):
        x=D*rr[i]
        if not (x.denominator == 1):
            raise AssertionError('Failed obligation: x.denominator == 1')
        cc[k-i+1]=int(x)
    free=k-n+1
    cc[free]=-2**(n-1)*(w-1)*D-sum(2**(j-free)*cc[j] for j in range(free+1,k+1))
    R=D-sum(cc)
    cc[e]+=2*R
    cc[e+1]-=R
    if not (sum(cc) == D):
        raise AssertionError('Failed obligation: sum(cc) == D')
    if not (sum((2 ** j * cc[j] for j in range(len(cc)))) == -2 ** k * (w - 1) * D):
        raise AssertionError('Failed obligation: sum((2 ** j * cc[j] for j in range(len(cc)))) == -2 ** k * (w - 1) * D')
    return cc,D,J


def main(path):
    count=0
    lift_count=0
    rows=[]
    for n in range(1,8):
        for w in (2,6,8,14,18,20,30,38,54,80,122):
            K=n+2
            # An actual e=1 anchor requires K even for w=0 mod3,
            # and K odd for w=2 mod3. No w=1 mod3 is used.
            wanted=0 if w%3==0 else 1
            if K%2!=wanted:
                K+=1
            y=2*(2**K*(w-1)+1)//3
            e,b,q,KK,k,ww=block(y)
            if not ((e, KK, ww) == (1, K, w)):
                raise AssertionError('Failed obligation: (e, KK, ww) == (1, K, w)')
            pr=pairs(y,k+n+1)
            base,Dn,J=canonical(e,K,w,n)
            dc=circuit(e,K,n)
            for i in range(n):
                aa,bb=form(base,pr,i)
                if not (aa % 2 and aa * y + bb == 0):
                    raise AssertionError('Failed obligation: aa % 2 and aa * y + bb == 0')
                if not (form(dc, pr, i) == (0, 0)):
                    raise AssertionError('Failed obligation: form(dc, pr, i) == (0, 0)')
            a0,b0=form(base,pr,n)
            ub=a0//3
            vb=(b0+2**e*ub)//2**k
            if not ((a0, b0) == (3 * ub, -2 ** e * ub + 2 ** k * vb)):
                raise AssertionError('Failed obligation: (a0, b0) == (3 * ub, -2 ** e * ub + 2 ** k * vb)')
            if not (ub - 2 * vb == J):
                raise AssertionError('Failed obligation: ub - 2 * vb == J')
            if not (form(dc, pr, n) == (-6, 2 ** (e + 1) - 2 ** k)):
                raise AssertionError('Failed obligation: form(dc, pr, n) == (-6, 2 ** (e + 1) - 2 ** k)')
            _,Dn1,_=coefficients(w,n+1)
            if not (Dn1 == Dn * (2 * w - 1) // gcd(2 * w - 1, J)):
                raise AssertionError('Failed obligation: Dn1 == Dn * (2 * w - 1) // gcd(2 * w - 1, J)')
            if val2(w)>=n:
                if not (Dn == (2 * w - 1) ** (n - 1)):
                    raise AssertionError('Failed obligation: Dn == (2 * w - 1) ** (n - 1)')
                if not (J == (4 * w - 3) ** n):
                    raise AssertionError('Failed obligation: J == (4 * w - 3) ** n')
            for tau in (-3,1,3):
                for u in (-9,1,13):
                    alpha=(tau*ub-u)//2
                    cc=[tau*a+alpha*d for a,d in zip(base,dc)]
                    v=(u-J*tau)//2
                    if not (form(cc, pr, n) == (3 * u, -2 ** e * u + 2 ** k * v)):
                        raise AssertionError('Failed obligation: form(cc, pr, n) == (3 * u, -2 ** e * u + 2 ** k * v)')
                    for i in range(n):
                        a,b1=form(cc,pr,i)
                        if not (a % 2 and a * y + b1 == 0):
                            raise AssertionError('Failed obligation: a % 2 and a * y + b1 == 0')
                    if not (sum(map(abs, cc)) <= abs(tau) * sum(map(abs, base)) + 6 * abs(alpha)):
                        raise AssertionError('Failed obligation: sum(map(abs, cc)) <= abs(tau) * sum(map(abs, base)) + 6 * abs(alpha)')
                    if not (sum(map(abs, cc)) >= Q((2 ** K * (w - 1) + 1) * Dn * abs(tau), 2 ** K - 1)):
                        raise AssertionError('Failed obligation: sum(map(abs, cc)) >= Q((2 ** K * (w - 1) + 1) * Dn * abs(tau), 2 ** K - 1)')
                    count+=1
            # Full-source primitive directions, not just local images.
            for T in (0,3):
                z=2**T*(y-1)+1
                aT,ET,landing=pairs(z,T)[-1]
                if not (landing == y):
                    raise AssertionError('Failed obligation: landing == y')
                m,C,D=3*aT,3*ET-2**(T+e),2**(T+k)
                N=T+k+6
                A=max(1,(2**N//z)|1)
                B=2**N-z*A
                q0=(A*z+B)//D
                lam0=m//gcd(m,A)
                u0=lam0*A//m
                R=(2*w-1)*u0-2*lam0*q0
                d=gcd(abs(J),R)
                ell=abs(J)//d
                lam=lam0*ell
                tau=ell*R//J
                u=ell*u0
                alpha=(tau*ub-u)//2
                cc=[tau*a+alpha*dd for a,dd in zip(base,dc)]
                aa,bb=form(cc,pr,n)
                full=(aa*aT,aa*ET+2**T*bb)
                if not (full == (lam * A, lam * B)):
                    raise AssertionError('Failed obligation: full == (lam * A, lam * B)')
                if not (gcd(*full) == lam and val2(full[0] * z + full[1]) == N):
                    raise AssertionError('Failed obligation: gcd(*full) == lam and val2(full[0] * z + full[1]) == N')
                lift_count+=1
            if w in (2,6,8,20):
                rows.append(dict(n=n,w=w,K=K,source=y,Dn=Dn,Jn=J,
                                 base_price=sum(map(abs,base)),base_coefficients=base,
                                 next_D=Dn1))
    # A deep E exit and an EC exit have different denominator growth.
    if not (coefficients(8, 3)[1] == 15 ** 2):
        raise AssertionError('Failed obligation: coefficients(8, 3)[1] == 15 ** 2')
    if not (coefficients(6, 2)[1] == coefficients(6, 3)[1] == 11):
        raise AssertionError('Failed obligation: coefficients(6, 2)[1] == coefficients(6, 3)[1] == 11')
    Path(path).write_text(json.dumps(dict(image_checks=count,scalar_lifts=lift_count,
                                         conductor_rows=rows),indent=2)+'\n')
    print(f'PASS: {count} arbitrary-exit images and {lift_count} full-source scalar lifts.')
    print('Root-conductor boundary: w=8 gives D3=225; w=6 gives D2=D3=11.')


if __name__=='__main__':
    main(sys.argv[1])
