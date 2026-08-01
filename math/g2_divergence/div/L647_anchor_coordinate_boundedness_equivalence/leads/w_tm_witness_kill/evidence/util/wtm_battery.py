#!/usr/bin/env python3
"""Exact finite battery for the W_TM arithmetic composition.

Bounded domains: 13 macro-prefix welds; moduli 2^256, 2^512, 2^768,
2^1024; 256 block-prefix A1 identities; 512 formal coefficients.
Expected runtime: under one second with CPython.  Stdlib integers only.
"""
from math import gcd

A=(2,1); B=(3,1)

def tm(n:int)->int:
    return n.bit_count() & 1

def append(c:int,D:int,N:int,block:tuple[int,int]):
    d,g=block
    return 3**d*c + 2**N*(3**d-2**d), D+d, N+d+g

def carry(blocks):
    c=D=N=0
    for b in blocks:
        c,D,N=append(c,D,N,b)
    return c,D,N

def blocks_for_macros(L:int):
    out=[]
    for m in range(L):
        out.extend((A,B) if tm(m)==0 else (B,A))
    return out

def f_residue(M:int)->int:
    mod=1<<M
    x=128*pow(243,-1,mod)%mod
    # Terms m with 7m >= M vanish; two spare terms make the bound manifest.
    F=0
    xp=1
    for m in range((M+6)//7+2):
        if tm(m): F=(F+xp)%mod
        xp=xp*x%mod
    return F

def formula_residue(M:int)->int:
    mod=1<<M
    F=f_residue(M)
    bracket=(287*243*pow(115,-1,mod)-36*F)%mod
    return (-bracket*pow(243,-1,mod))%mod

def cylinder_residue(blocks,M=None):
    c,D,N=carry(blocks)
    if M is None: M=N
    return (-c*pow(3,-D,1<<M))%(1<<M),c,D,N

# Macro carries.
assert carry([A,B]) == (287,5,7)
assert carry([B,A]) == (251,5,7)
print('PASS macro carries: a_AB=287, a_BA=251, totals (D,N)=(5,7)')

# Thirteen successive welds at their natural moduli.
for L in range(1,14):
    r,c,D,N=cylinder_residue(blocks_for_macros(L))
    assert N==7*L and D==5*L
    assert r==formula_residue(N), (L,r,formula_residue(N))
print('PASS 13/13 natural-prefix cylinder/formula welds')

# Deep congruence welds; enough macros make the omitted tail 0 mod 2^M.
for M in (256,512,768,1024):
    L=(M+6)//7
    r,_,_,_=cylinder_residue(blocks_for_macros(L),M)
    assert r==formula_residue(M), M
print('PASS four independent-depth welds through 2^1024')

# A1/storage identity at 256 block endpoints.
blocks=blocks_for_macros(128)
c=D=N=0
for i,b in enumerate(blocks,1):
    c,D,N=append(c,D,N,b)
    R=(-c*pow(3,-D,1<<N))%(1<<N)
    rep=(c*pow(2,-N,3**D))%(3**D)
    if rep==0: rep=3**D
    assert rep*(1<<N)==3**D*R+c, i
print('PASS 256/256 exact prefix A1 identities')

# Coefficient form of z-(1-z^2)F(z)+(1-z^2)(1-z)F(z^2)=0.
K=512
F=[tm(n) for n in range(K)]
F2=[0]*K
for n in range((K+1)//2): F2[2*n]=tm(n)
for k in range(K):
    coeff=(1 if k==1 else 0)-F[k]
    if k>=2: coeff+=F[k-2]
    coeff+=F2[k]
    if k>=1: coeff-=F2[k-1]
    if k>=2: coeff-=F2[k-2]
    if k>=3: coeff+=F2[k-3]
    assert coeff==0,(k,coeff)
print('PASS Thue-Morse functional equation through coefficient 511')

# Rational-argument numerical hypotheses recorded by the paper audit.
assert gcd(1,243)==1 and 243%2 and 1%2
assert max(1*(2**7),243)<2**(2*7)
print('PASS paper-parameter arithmetic: (2,7,1,243), 243 < 2^14')
print('ALL CHECKS PASS')
