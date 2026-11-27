"""Full original polynomial prices for positive, strided Hankel pencils.

Each head includes every deposit. Sampling chooses matrix indices, not word
letters. Sources are recomputed from complete ordinary blocks plus 1110.
No scan is a universal upper bound or a nonvanishing proof.
"""

from __future__ import annotations

from source_checks import require

import sys
from pathlib import Path
import math

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
sys.path.insert(0, str(ROOT/'wiki/theory/g1_tower/L3969_bounded_defect_coefficient_lift/evidence/util'))
import csk
from digital_hankel import interpolate, primitive, evalmod
from flint import fmpq_mat, fmpq_poly as Poly

Q=csk.Q


def check_uniform_guards():
    q,r=csk.q,csk.R
    z0,z1=csk.zs
    c0,c1=csk.cs
    require(c0 * z0 + c1 * z1 < Q(4, 5), 'c0 * z0 + c1 * z1 < Q(4, 5)')
    require(c1 / (1 - z1) < 29, 'c1 / (1 - z1) < 29')
    require(16 * r ** 7 < 1, '16 * r ** 7 < 1')
    require(1 / q * Q(175, 179) > 6, '1 / q * Q(175, 179) > 6')
    require(r / q * Q(175, 179) > Q(25, 6), 'r / q * Q(175, 179) > Q(25, 6)')
    require(2 * Q(96, 35) * q / (1 - q ** 3) < 1, '2 * Q(96, 35) * q / (1 - q ** 3) < 1')


def defect(i, name):
    return i.bit_count()%2 if name=='tm' else 0


def valuation(n,p):
    n=abs(n)
    require(n, 'n')
    if p == 2:
        return (n & -n).bit_length() - 1
    v=0
    while n%p==0:
        v+=1
        n//=p
    return v


def source(bits,name):
    modulus=1<<bits
    A,C,t=27,19,4
    i=0
    while t<bits:
        d,N=7+5*i+defect(i,name),5+i
        a=3**(d+3*N)
        b=27**N*(3**d-2**d)+2**(d+1)*23*(32**N-27**N)//5
        C=(a*C+(1<<t)*b)%modulus
        A=A*a%modulus
        t+=d+1+5*N
        i+=1
    return -C*pow(A,-1,modulus)%modulus


def construct(N, stride, name='tm', offset=None, col_stride=None, normalization='full'):
    if offset is None:
        offset=stride-1 if stride>1 else 1
    if col_stride is None:
        col_stride=stride
    indices=[[offset+stride*i+col_stride*j for j in range(N)] for i in range(N)]
    maxk=indices[-1][-1]
    heads=[Q(0)]
    scales=[]
    E=0
    for k in range(maxk+1):
        E+=defect(k,name)
        if name=='tm' and k%2:
            require(E == (k + 1) // 2, 'E == (k + 1) // 2')
        exponent={'full': E, 'none': 0, 'floor': k//2, 'ceil': (k+1)//2}[normalization]
        scales.append(csk.q**(-k*(k-1)//2)*csk.R**(-exponent))
        f=csk.R**E*csk.q**(k*(k-1)//2)*sum(c*z**k for c,z in zip(csk.cs,csk.zs))
        heads.append(heads[-1]+f)
    def determinant(x):
        return fmpq_mat(N,N,[scales[k]*(27*x+35+16*csk.C7*heads[k])
                             for row in indices for k in row]).det()
    poly=interpolate([determinant(Q(j)) for j in range(N+1)])
    require(poly.degree() == N, 'poly.degree() == N')
    require(poly(Q(N + 3)) == determinant(Q(N + 3)), 'poly(Q(N + 3)) == determinant(Q(N + 3))')
    pp,den,gcd=primitive(poly)
    coeff=[int(x) for x in pp]
    require(math.gcd(*coeff) == 1, 'math.gcd(*coeff) == 1')
    norm=sum(abs(x) for x in coeff)
    same_sign=all(x>0 for x in coeff)
    if same_sign:
        require(pp(1) == norm, 'pp(1) == norm')
    bits=max(8192,N*(10*maxk*maxk+100*maxk+100)+1000)
    rho=source(bits,name)
    val=evalmod(pp,rho,1<<bits)
    require(val, 'val')
    H=csk.v2i(val)
    require(H < bits - 64, 'H < bits - 64')
    # A second precision uses a distinct longer ordinary prefix.
    rho2=source(bits+257,name)
    require(rho2 % (1 << bits) == rho, 'rho2 % (1 << bits) == rho')
    val2=evalmod(pp,rho2,1<<(bits+257))
    require(csk.v2i(val2) == H, 'csk.v2i(val2) == H')
    normbits=math.log2(norm)
    g2,g3=valuation(gcd,2),valuation(gcd,3)
    other=gcd//(2**g2*3**g3)
    return dict(name=name,normalization=normalization,N=N,stride=stride,col_stride=col_stride,offset=offset,maxk=maxk,H=H,
                norm_bits=normbits,gain_per_degree=(H-normbits)/N,
                gain_positive=norm<(1<<H), gain_negative=norm>(1<<H),denominator_2=valuation(den,2),
                denominator_3=valuation(den,3),gcd_2=g2,gcd_3=g3,
                denominator=str(den), full_gcd=str(gcd), other_gcd=str(other), other_gcd_bits=math.log2(other),positive_coefficients=same_sign,
                bits=bits,
                primitive_coefficients=[str(x) for x in coeff])
