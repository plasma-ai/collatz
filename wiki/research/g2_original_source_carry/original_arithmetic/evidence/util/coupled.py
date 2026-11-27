"""Same-origin coupled Newton rows and unbounded finite zero-lift families.

All large origins have exact symbolic integer expressions. Modular certificates
do not replace an origin: L11549's proof supplies each literal path.
No infinite positive realization or all-time rank is asserted.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json

from common import ROOT, need


def v2(n):
    need(n != 0, 'finite valuation')
    return (abs(n) & -abs(n)).bit_length() - 1


def coupled(bits, carries, N, L, q=8):
    mod = q**L
    coeff = [0]*(N+L)
    for j in range(L):
        for i in range(N+j+1):
            coeff[i] = (coeff[i] + q**j*(-1)**(N+j-i)*comb(N+j,i)) % mod
    total = int(carries[N])+sum(c*s for c, s in zip(coeff, bits))
    need(total % mod == 0, 'complete coupled Newton guard')
    delta = [sum((-1)**(m-i)*comb(m,i)*s for i, s in enumerate(bits[:m+1]))
             for m in range(N, N+L)]
    need(int(carries[N])+sum(q**j*d for j, d in enumerate(delta)) ==
         q**L*int(carries[N+L]), 'exact coupled carry, not only congruence')
    return dict(N=N, L=L, modulus_bits=3*L, coefficient_support=sum(c != 0 for c in coeff),
                carry_bits=abs(int(carries[N])).bit_length(),
                signed_carry=str(carries[N]), next_carry=str(carries[N+L]))


def sparse_tests(data):
    rows=[]
    for name in ('retained', 'survivor'):
        x=data[name]
        bits=list(map(int,x['bits']))
        for N in (4,8,16,32,64,128,187,232,240):
            for L in (1,2,3,4,7):
                if N+L <= len(bits):
                    rows.append(dict(source=name, **coupled(bits,x['carries'],N,L)))
    support=[]
    for r in range(2,10):
        N=2**r
        for L in range(1,7):
            cnt=sum(comb(N,j) % 8**L != 0 for j in range(N+1))
            need(cnt == 2**min(r,3*L-1)+1, 'exact dyadic support count')
            support.append(dict(N=N,L=L,nonzero=cnt))
    # The signs of the weights of each s_j are fixed by the last row.
    # This sharpens the crude independent-difference bound from 1/30 to 1/34.
    sharp=[]
    for N in range(1,18):
        weights=[sum((-1)**(m-j)*comb(m,j)*8**m for m in range(j,N))
                 for j in range(N)]
        need(all((w>0)==((N-1-j)%2==0) for j,w in enumerate(weights)), 'sharp weight signs')
        lower=sum(w for w in weights if w<0)
        upper=sum(w for w in weights if w>0)
        need(max(-lower,upper)*34 <= 16**N+18, 'sharpened signed height bound')
        sharp.append(dict(N=N,lower=str(lower),upper=str(upper)))
    # Positive fixed origins with an alternating prefix of dyadic length N.
    # After its entire base-eight original is exposed, its true carry is still
    # exponentially large and it follows an increasing number of legal zeros.
    alt=[]
    for r in range(3,11):
        N=2**r
        h0=8*(8**N-1)//17
        need(17*h0==8*(8**N-1), 'alternating origin integral')
        h=h0
        bits=[i%2 for i in range(N)]
        for s in bits:
            need((9*h+s)%8==0,'literal alternating path of this origin')
            h=(9*h+s)//8
        need(h==8*(9**N-1)//17, 'exact alternating endpoint')
        need(v2(h)==r+6, 'endpoint valuation from LTE identity')
        zeros=(r+6)//3
        for _ in range(zeros):
            need(h%8==0,'unchanged origin zero continuation')
            h=9*h//8
        carry=(h0+(16+16**N)//34)//8**N
        need(carry==(2**N+16)//34,'exponential original Newton carry')
        z0=2*h0-4
        need(0<z0<8**N,'native original already canonical at N')
        alt.append(dict(N=N,r=r,original_h=str(h0),native_original_z=str(z0),
                        newton_carry=str(carry),carry_bits=carry.bit_length(),
                        legal_zero_lifts_after_N=zeros))
    return dict(coupled_rows=rows, sparse_support=support, sharp_bounds=sharp,
                dyadic_fixed_origins=alt)


def multiplicative_order(q,d):
    if d==1:
        return 1
    x=q%d
    a=1
    while x != 1:
        a+=1
        x=x*q%d
        need(a<=d, 'finite unit order')
    return a


def discrete_power(p, N0, target, bits, t):
    """Solve (p**N0)**e = target mod 2**bits by exact bit lifting."""
    if bits <= t:
        return 1
    e=0
    for k in range(t,bits):
        mod=2**(k+1)
        if pow(p,N0*e,mod) != target % mod:
            e+=2**(k-t)
        need(pow(p,N0*e,mod)==target % mod,'unique two-adic power lift')
    if e==0:
        e=2**(bits-t)
    return e


def family(name,p,q,c0,c1,levels):
    d=p-q
    b=v2(q)
    need(q==2**b and p%2==1 and d>0,'positive binary denominator block data')
    B=c1-c0
    v=v2(B)
    N0=2*multiplicative_order(q,d)
    # v2(p**N0-1), by the elementary even-power factorization.
    t=v2(p-1)+v2(p+1)+v2(N0)-1
    need(t>=2,'cyclic principal unit group')
    mod=2**(v+t)
    K=((-B-c0)*pow(d,-1,mod))%mod
    if K==0:
        K=mod
    A=d*K+c0
    need(v2(A)==v and (A+B)%mod==0,'fixed coefficient in correct principal coset')
    a=0
    while q**a <= F(A,d):
        a+=1
    rows=[]
    for j in levels:
        bits=b*j-v
        precision=max(bits,t)
        target=((-B//2**v)*pow(A//2**v,-1,2**precision)) % 2**precision
        need(target%2**t==1,'target generated by chosen power')
        exponent=discrete_power(p,N0,target,bits,t)
        N=N0*exponent
        need(pow(q,N,d)==(1%d),'original expression is an integer')
        need((A*pow(p,N,q**j)+B) % q**j == 0,'entire switched block suffix guard')
        expanded=N<=10000
        z0=None
        zN=None
        if expanded:
            z0=K*q**N+c0*(q**N-1)//d
            z=z0
            # Exact block integrality implies all internal native bits.
            for _ in range(N):
                need((p*z+c0)%q==0,'same original first-block guard')
                z=(p*z+c0)//q
            zN=z
            need(d*zN==A*p**N-c0,'same original full endpoint')
            for _ in range(j):
                need((p*z+c1)%q==0,'same original second-block guard')
                z=(p*z+c1)//q
            need(0<z0<q**(N+a),'canonical original fixed before final suffix')
        rows.append(dict(j=j,N=N,zero_lifts_at_least=max(0,j-a),
                         expanded=expanded,origin_bits=z0.bit_length() if expanded else None,
                         origin_expression=f'{K}*{q}**{N}+{c0}*({q}**{N}-1)/{d}',
                         endpoint_expression=f'({A}*{p}**{N}-{c0})/{d}',
                         suffix_modulus_bits=b*j))
    return dict(name=name,p=p,q=q,c0=c0,c1=c1,N0=N0,t=t,v=v,K=K,A=A,
                extra_origin_digits=a, rows=rows,
                scope='Unbounded finite zero-lift runs, each on one unchanged positive integer; origins vary with j.')


def check_coupled(newton_data):
    result=sparse_tests(newton_data)
    result['zero_lift_families']=[
        family('B9/8',9,8,4,6,(2,4,8,12,20)),
        family('GE_bin',243,128,172,136,(2,3,4,8,12)),
        family('B2187/2048',2187,2048,2224,2352,(1,2,3,4,8))]
    need(len(result['coupled_rows']) == 60, 'complete coupled-row test domain')
    need([(f['N0'],f['t'],f['K'],f['A'],f['extra_origin_digits']) for f in result['zero_lift_families']] ==
         [(2,4,26,30,2),(88,5,40,4772,1),(276,4,1648,231296,1)], 'three exact zero-lift family constants')
    ge = result['zero_lift_families'][1]['rows']
    need([(r['j'],r['N']) for r in ge[-2:]] == [(8,42685393999005208),(12,628946033276569399100952)],
         'large symbolic original exponent certificates')
    return result
