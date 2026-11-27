"""Exact signed-identity tests for L6004, including both control maps.

From repository root: uv run --no-sync python <this file>.
Full and quick test (N,t,H,a,c)=(16,6,17,3,1),(4,3,14,3,-1),
(8,5,14,5,1), using all original starts and exact rational branches.
Also checks the 27 versus 91 lift distinction. Runtime normally seconds;
dependencies are standard library and tools harness. These tests establish
finite identities only; the proof supplies the general telescope and iff.
"""
import sys
from fractions import Fraction as F
from functools import lru_cache
from tools import Checker, evidence_parser


def require(ok,message):
    if not ok:
        raise RuntimeError(message)


@lru_cache(maxsize=200000)
def p(x,m,L,a,c):
    if x<m:
        return F(0)
    if L==0:
        return F(1)
    return (p(x/2,m,L-1,a,c)+p((a*x+c)/2,m,L-1,a,c))/2


def one(N,t,H,a,c):
    xs,tau={},{}
    for m in range(N+1,2*N+1):
        rows=[m]
        for _ in range(H):
            x=rows[-1]
            rows.append((a*x+c)//2 if x&1 else x//2)
        xs[m]=rows
        tau[m]=next((s for s,x in enumerate(rows[1:],1) if x<m),H+1)
    mu=sum((p(F(xs[m][t]),m,H-t,a,c) for m in xs if tau[m]>t),F(0))
    J=F(0)
    for u in range(t,H):
        for m in xs:
            if tau[m]<=u:
                continue
            x=xs[m][u]
            D=p(F(a*x+c,2),m,H-u-1,a,c)-p(F(x,2),m,H-u-1,a,c)
            require(0<=D<=1,'ordered branch advantage')
            J+=(F(x&1)-F(1,2))*D
    S=sum(tau[m]>H for m in xs)
    require(S==mu+J,'exact signed telescope')
    return S,mu,J


def main():
    evidence_parser('Verify L6004 finite identities; full coverage in either mode.').parse_args()
    check=Checker()
    cases=[((16,6,17,3,1),(2,F(79,128),F(177,128))),
           ((4,3,14,3,-1),(1,F(49,1024),F(975,1024))),
           ((8,5,14,5,1),(2,F(203,128),F(53,128)))]
    for args,expected in cases:
        check.check(f'signed identity and expected values for {args}',one(*args)==expected)
    residue=(-287*pow(243,-1,128))%128
    check.check('wrong even branch keeps rational ceiling but leaves fixed annulus',
                F(107,2)>=27 and residue==91 and not 16<residue<=32)
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
