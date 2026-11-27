"""Paid two-coordinate slice of the original kernel crossing one C exit.

No asserted DIV occurrence or minimum-price theorem. All rows are checked
on their one ordinary source, with the complete source pullback content.
"""
from math import gcd
from fractions import Fraction as F
from pathlib import Path
import json
import sys

from prefix_arithmetic import family, orbit_pairs, v2


def row(K,w,u,v):
    if not (u % 2):
        raise AssertionError('Failed obligation: u % 2')
    k=K+4
    c=[0]*(k+1)
    for j,b in ((0,6*w),(1,-w),(2,5*w//2),(3,-w//2),
                (k-2,6*(w-1)),(k-1,-9*(w-1)),(k,2*(w-1))):
        c[j]+=b
    r=(u-(5*w-3))//2-v
    # R=U_3-6V: F_0(R)=0, F_1(R)=(18,4).
    for j,b in ((1,12),(2,-18),(3,3),(4,1)):
        c[j]+=r*b
    # S is the last CC carry: F_0(S)=0, F_1(S)=(-18,-2^k-4).
    for j,b in ((k-2,-2),(k-1,3),(k,-1)):
        c[j]-=v*b
    if not (sum(map(abs, c)) <= 27 * w - 17 + 34 * abs(r) + 6 * abs(v)):
        raise AssertionError('Failed obligation: sum(map(abs, c)) <= 27 * w - 17 + 34 * abs(r) + 6 * abs(v)')
    return c


def form(c,pr,shift):
    return tuple(sum(c[j]*pr[j+shift][i] for j in range(len(c))) for i in (0,1))


def main(out):
    count=0
    records=[]
    for K in (3,9,15,27):
        for w in (2,20,722):
            y=family(K,w)
            k=K+4
            pr=orbit_pairs(y,k+4)
            for u in (-11,-3,1,5,17,5*w-3):
                for v in (-2*w,-w+1,-1,0,1,3,w):
                    c=row(K,w,u,v)
                    if not (form(c, pr, 0) == (9, -9 * y)):
                        raise AssertionError('Failed obligation: form(c, pr, 0) == (9, -9 * y)')
                    if not (form(c, pr, 1) == (9 * u, 2 * u + 2 ** k * v)):
                        raise AssertionError('Failed obligation: form(c, pr, 1) == (9 * u, 2 * u + 2 ** k * v)')
                    B=sum(map(abs,c))
                    # Complete one-boundary formula, including its small residual.
                    s=9
                    aold=s+2*c[0]+6*c[3]
                    rr=2*(c[1]+c[2])+6*c[3]-2*sum(c[4:])
                    delta=9*rr-2*(aold-2*s)
                    if not (delta == 0):
                        raise AssertionError('Failed obligation: delta == 0')
                    if not (aold + 18 * c[k] == 9 * u):
                        raise AssertionError('Failed obligation: aold + 18 * c[k] == 9 * u')
                    if not (c[k] - 2 * (w - 1) == v):
                        raise AssertionError('Failed obligation: c[k] - 2 * (w - 1) == v')
                    # Prefixes that actually land at y; C predecessors always exist.
                    predecessors=[(y,0)]
                    for T in (1,3,7):
                        predecessors.append((2**T*(y-1)+1,T))
                    if y % 3 == 0:
                        predecessors.append((2*y//3,1))
                    for z,T in predecessors:
                        pre=orbit_pairs(z,T)
                        aT,ET,landing=pre[-1]
                        if not (landing == y):
                            raise AssertionError('Failed obligation: landing == y')
                        m,C,D=9*aT,9*ET+2**(T+1),2**(T+k)
                        A,Bc=m*u,C*u+D*v
                        h=(w-1)*u+v
                        if not (A * z + Bc == D * h):
                            raise AssertionError('Failed obligation: A * z + Bc == D * h')
                        g0=gcd(u,v)
                        u0,v0=u//g0,v//g0
                        g=g0*gcd(m,C*u0+D*v0)
                        if not (gcd(A, Bc) == g and g % 2):
                            raise AssertionError('Failed obligation: gcd(A, Bc) == g and g % 2')
                        count+=1
                        if h:
                            N=T+k+v2(h)
                            if not (v2(A * z + Bc) == N):
                                raise AssertionError('Failed obligation: v2(A * z + Bc) == N')
                            if not (h % g == 0):
                                raise AssertionError('Failed obligation: h % g == 0')
                            Q=F(2**N*g,abs(A)+abs(Bc))
                            d=abs(h)//(2**v2(h)*g)
                            if not (Q <= F(z, d)):
                                raise AssertionError('Failed obligation: Q <= F(z, d)')
                            if v == 0:
                                if not (d == w - 1):
                                    raise AssertionError('Failed obligation: d == w - 1')
                                if not (g == abs(u)):
                                    raise AssertionError('Failed obligation: g == abs(u)')
                    if (u,v) in ((1,0),(1,1-w),(5*w-3,0)):
                        if w == 2 and u == 1 and v == -1:
                            if not (B == 99):
                                raise AssertionError('Failed obligation: B == 99')
                            if not (form(c, pr, 2) == (147, 214 - 9 * 2 ** k)):
                                raise AssertionError('Failed obligation: form(c, pr, 2) == (147, 214 - 9 * 2 ** k)')
                            if not (v2(147 * y + 214 - 9 * 2 ** k) == 5):
                                raise AssertionError('Failed obligation: v2(147 * y + 214 - 9 * 2 ** k) == 5')
                            if not (gcd(147, 214 - 9 * 2 ** k) in (7, 49)):
                                raise AssertionError('Failed obligation: gcd(147, 214 - 9 * 2 ** k) in (7, 49)')
                        records.append(dict(K=K,w=w,y=str(y),u=u,v=v,c=c,price=B,
                                            F0=form(c,pr,0),F1=form(c,pr,1),
                                            F2=form(c,pr,2)))
    direction_lifts=[]
    for K,w,T,pre_kind in ((3,20,1,'E'),(9,722,3,'C'),(39,2,0,'C')):
        y=family(K,w)
        z=2*y//3 if pre_kind == 'E' else 2**T*(y-1)+1
        aT,ET,landing=orbit_pairs(z,T)[-1]
        if not (landing == y):
            raise AssertionError('Failed obligation: landing == y')
        k=K+4
        m,C,D=9*aT,9*ET+2**(T+1),2**(T+k)
        pr=orbit_pairs(y,k+3)
        for extra in (0,8,20):
            N=T+k+extra
            A=max(1,(2**N//z)|1)
            Bc=2**N-z*A
            if not (gcd(A, Bc) == 1):
                raise AssertionError('Failed obligation: gcd(A, Bc) == 1')
            t=m//gcd(m,A)
            u=t*A//m
            v=t*2**extra-(w-1)*u
            c=row(K,w,u,v)
            aa,bb=form(c,pr,1)
            actual=(aa*aT,aa*ET+2**T*bb)
            if not (actual == (t * A, t * Bc)):
                raise AssertionError('Failed obligation: actual == (t * A, t * Bc)')
            if not (form(c, pr, 0) == (9, -9 * y)):
                raise AssertionError('Failed obligation: form(c, pr, 0) == (9, -9 * y)')
            direction_lifts.append(dict(K=K,w=w,z=str(z),T=T,N=N,target=[A,Bc],
                                        scalar=t,u=u,v=v,price=sum(map(abs,c)),c=c))
    Path(out).write_text(json.dumps(dict(pullback_checks=count,rows=records,
                                       primitive_direction_lifts=direction_lifts),indent=2)+'\n')
    print(f'PASS: {count} complete content/price/precision pullbacks.')
    for r in records[:3]:
        print(json.dumps(r))


if __name__ == '__main__':
    main(sys.argv[1])
