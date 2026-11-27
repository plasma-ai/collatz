"""Zero-preserving boundary circuits and the long-exit delay ladder."""
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import json
import sys

from first_return import pairs, block, form, val2, long_row
from second_zero import score


def circuit(e,K,n):
    k=e+K
    if not (K >= n + 1):
        raise AssertionError('Failed obligation: K >= n + 1')
    cc=[0]*(k+1)
    for j,c in ((k-n-1,-2),(k-n,3),(k-n+1,-1)):
        cc[j]=c
    return cc


def base_row(e,K,w,n,tau=1):
    if not (n >= 2 and K >= n + 1 and tau % 2):
        raise AssertionError('Failed obligation: n >= 2 and K >= n + 1 and tau % 2')
    k=e+K
    L,M=2*w-1,4*w-3
    rho=L**(n-1)*tau
    R={k:rho}
    for i in range(n-1):
        R[k-i-1]=w*M**i*L**(n-2-i)*tau
    R[k-n]=w*M**(n-1)*tau
    cc=[0]*(k+1)
    cc[e]=2*R[k-n]
    cc[e+1]=-R[k-n]
    for j in range(k-n+1,k+1):
        cc[j]=R[j]-R[j-1]
    if not (sum(cc) == rho):
        raise AssertionError('Failed obligation: sum(cc) == rho')
    if not (sum(map(abs, cc)) == (4 * w * M ** (n - 1) - L ** (n - 2)) * abs(tau)):
        raise AssertionError('Failed obligation: sum(map(abs, cc)) == (4 * w * M ** (n - 1) - L ** (n - 2)) * abs(tau)')
    return cc


def main(path):
    # A first test of the best repair of the selected-row Q<1 result.
    y=38
    e,b,q,K,k,w=block(y)
    cc=long_row(e,K,w,2*w-1,w-1)
    dc=circuit(e,K,2)
    theta=-464
    repaired=[a+theta*d for a,d in zip(cc,dc)]
    pr=pairs(y,k+3)
    if not (form(dc, pr) == form(dc, pr, 1) == (0, 0)):
        raise AssertionError('Failed obligation: form(dc, pr) == form(dc, pr, 1) == (0, 0)')
    if not (form(dc, pr, 2) == (-2 * b, 2 ** (e + 1) - 2 ** k)):
        raise AssertionError('Failed obligation: form(dc, pr, 2) == (-2 * b, 2 ** (e + 1) - 2 ** k)')
    if not (form(repaired, pr) == (45, -1710)):
        raise AssertionError('Failed obligation: form(repaired, pr) == (45, -1710)')
    if not (form(repaired, pr, 1) == (87, -3306)):
        raise AssertionError('Failed obligation: form(repaired, pr, 1) == (87, -3306)')
    if not (form(repaired, pr, 2) == (1653, -3422)):
        raise AssertionError('Failed obligation: form(repaired, pr, 2) == (1653, -3422)')
    got=score(repaired,y)
    if not (got['g'] == 29 and got['Q'] == Q(2048, 175) and (got['price'] == 3263)):
        raise AssertionError("Failed obligation: got['g'] == 29 and got['Q'] == Q(2048, 175) and (got['price'] == 3263)")
    got['Q']=str(got['Q'])
    witness=dict(z=y,K=K,w=w,theta=theta,coefficients=repaired,**got)

    counts=dict(ladder=0,source_lift=0,control_identity=0)
    records=[]
    for n in range(2,9):
        for r in (n,n+2):
            K=2*n+2
            e=1
            w=3*2**r
            y=2*(2**K*(w-1)+1)//3
            if not (block(y) == (e, 3, y // 2, K, e + K, w)):
                raise AssertionError('Failed obligation: block(y) == (e, 3, y // 2, K, e + K, w)')
            k=e+K
            L,M=2*w-1,4*w-3
            pr=pairs(y,k+n+2)
            dc=circuit(e,K,n)
            for i in range(n):
                if not (form(dc, pr, i) == (0, 0)):
                    raise AssertionError('Failed obligation: form(dc, pr, i) == (0, 0)')
            if not (form(dc, pr, n) == (-6, 2 ** (e + 1) - 2 ** k)):
                raise AssertionError('Failed obligation: form(dc, pr, n) == (-6, 2 ** (e + 1) - 2 ** k)')
            base=base_row(e,K,w,n)
            for i in range(n):
                if not (form(base, pr, i) == (3 * M ** i * L ** (n - 1 - i), -3 * y * M ** i * L ** (n - 1 - i))):
                    raise AssertionError('Failed obligation: form(base, pr, i) == (3 * M ** i * L ** (n - 1 - i), -3 * y * M ** i * L ** (n - 1 - i))')
            G=(3*(2*w-3),-2**e*(2*w-3)+3*2**k*(w-1))
            if not (form(base, pr, n) == tuple((-M ** (n - 1) * x for x in G))):
                raise AssertionError('Failed obligation: form(base, pr, n) == tuple((-M ** (n - 1) * x for x in G))')
            for tau in (-3,1,3):
                for u in (-11,1,9):
                    ub=-M**(n-1)*(2*w-3)*tau
                    alpha=(ub-u)//2
                    cc=[tau*a+alpha*d for a,d in zip(base,dc)]
                    v=(u-M**n*tau)//2
                    if not (form(cc, pr, n) == (3 * u, -2 ** e * u + 2 ** k * v)):
                        raise AssertionError('Failed obligation: form(cc, pr, n) == (3 * u, -2 ** e * u + 2 ** k * v)')
                    for i in range(n):
                        aa,bb=form(cc,pr,i)
                        if not (aa % 2 and aa * y + bb == 0):
                            raise AssertionError('Failed obligation: aa % 2 and aa * y + bb == 0')
                    if not (sum(map(abs, cc)) >= Q((2 ** K * (w - 1) + 1) * L ** (n - 1) * abs(tau), 2 ** K - 1)):
                        raise AssertionError('Failed obligation: sum(map(abs, cc)) >= Q((2 ** K * (w - 1) + 1) * L ** (n - 1) * abs(tau), 2 ** K - 1)')
                    counts['ladder']+=1
            # Every primitive precision direction has an explicitly paid
            # odd scalar, including the entire original prefix.
            for T in (0,3):
                z=2**T*(y-1)+1
                aT,ET,landing=pairs(z,T)[-1]
                if not (landing == y):
                    raise AssertionError('Failed obligation: landing == y')
                m,C,D=3*aT,3*ET-2**(T+e),2**(T+k)
                for extra in (0,6):
                    N=T+k+extra
                    A=max(1,(2**N//z)|1)
                    B=2**N-z*A
                    lam0=m//gcd(m,A)
                    u0=lam0*A//m
                    q0=(A*z+B)//D
                    R=L*u0-2*lam0*q0
                    d=gcd(M**n,R)
                    ell=M**n//d
                    lam,tau=lam0*ell,R//d
                    u=ell*u0
                    ub=-M**(n-1)*(2*w-3)*tau
                    alpha=(ub-u)//2
                    cc=[tau*a+alpha*dd for a,dd in zip(base,dc)]
                    aa,bb=form(cc,pr,n)
                    full=(aa*aT,aa*ET+2**T*bb)
                    if not (full == (lam * A, lam * B)):
                        raise AssertionError('Failed obligation: full == (lam * A, lam * B)')
                    if not (gcd(*full) == lam and val2(full[0] * z + full[1]) == N):
                        raise AssertionError('Failed obligation: gcd(*full) == lam and val2(full[0] * z + full[1]) == N')
                    if not (sum(map(abs, cc)) <= abs(tau) * sum(map(abs, base)) + 6 * abs(alpha)):
                        raise AssertionError('Failed obligation: sum(map(abs, cc)) <= abs(tau) * sum(map(abs, base)) + 6 * abs(alpha)')
                    counts['source_lift']+=1
                    if T==0 and extra==6:
                        records.append(dict(n=n,r=r,K=K,z=z,w=w,target=[A,B],
                                            scalar=lam,tau=tau,alpha=alpha,
                                            price=sum(map(abs,cc)),
                                            coefficients=cc))

    # The recurrence itself has different ternary/quinary conductors.
    control_rows=[]
    for p,beta in ((3,1),(3,-1),(5,1)):
        for y in range(2,300,2):
            if p==5 and y%3!=1:
                continue
            e,b,q,K,k,w=block(y,p,beta)
            if K<2 or w==0:
                continue
            pr=pairs(y,k+4,p,beta)
            r=val2(w)
            for j in range(e,k+r):
                # Normalize P_j=(b*u,-beta*2^e*u+2^k*v).
                a0,B0,_=pr[j] if j<len(pr) else pairs(y,j,p,beta)[-1]
                a1,B1,_=pr[j+1] if j+1<len(pr) else pairs(y,j+1,p,beta)[-1]
                u0=Q(a0,b); v0=Q(B0+beta*2**e*u0,2**k)
                u1=Q(a1,b); v1=Q(B1+beta*2**e*u1,2**k)
                if not (beta * (p - 2) * u1 - (p - 1) * v1 == beta * (p - 2) * u0 - 2 * (p - 1) * v0):
                    raise AssertionError('Failed obligation: beta * (p - 2) * u1 - (p - 1) * v1 == beta * (p - 2) * u0 - 2 * (p - 1) * v0')
                counts['control_identity']+=1
            L=(p-1)*w-beta
            M=2*(p-1)*w-beta*p
            if p==3:
                if not (gcd(L, M) == 1):
                    raise AssertionError('Failed obligation: gcd(L, M) == 1')
            else:
                if not (gcd(L, M) == 3):
                    raise AssertionError('Failed obligation: gcd(L, M) == 3')
            if len([x for x in control_rows if x['p']==p and x['beta']==beta])<3:
                control_rows.append(dict(p=p,beta=beta,y=y,w=w,L=L,M=M,
                                         conductor_gcd=gcd(L,M)))
    Path(path).write_text(json.dumps(dict(counts=counts,formal_circuit_repair=witness,
                                         scalar_lifts=records,controls=control_rows),indent=2)+'\n')
    print(json.dumps(counts,sort_keys=True))
    print(json.dumps(witness))
    print('PASS: arbitrary finite delay image in the long-C/long-E slice.')


if __name__=='__main__':
    main(sys.argv[1])
