"""Price the adjacent endpoint-zero basis against its full integer saturation."""
from fractions import Fraction as F
from util.full_conductor import check
import math

from flint import fmpq_mat, fmpz_mat

from util.lattices import normalize, saturated_kernel



def one(source,a,b,m,d):
    yy,ff,counts=normalize(source,a,b,m)
    states=[int(y*a**o) for y,o in zip(yy,counts)]
    rows=[]
    for k in range(m):
        row=[ff[k-j] if 0<=k-j<m else F(0) for j in range(d+1)]
        row += [F(-int(k==j)) for j in range(m)]
        dd=math.lcm(*(x.denominator for x in row))
        rows.append([int(dd*x) for x in row])
    source_row=[source*2**j for j in range(d+1)]+[2**j for j in range(m)]
    rows.append(source_row)
    K=saturated_kernel(rows,d+1+m)
    check((len(K)==d), 'endpoint_basis: len(K)==d')
    adjacent=[]; clearings=[]
    for j in range(d):
        t=m-j
        if states[t-1]%2:
            ell=0
            while ell<t and states[t-1-ell]%2: ell+=1
            D=a**(counts[t]-ell)
            p,q=a*states[t-1],-states[t]
        else:
            D=a**counts[t]
            p,q=2,-1
        BB=[0]*(d+1)
        BB[j],BB[j+1]=D*p,D*q
        II=[sum((F(BB[l])*ff[k-l] for l in range(d+1) if 0<=k-l<m),F(0)) for k in range(m)]
        check((all(x.denominator==1 for x in II)), 'endpoint_basis: all(x.denominator==1 for x in II)')
        vec=BB+list(map(int,II))
        check((all(sum(x*y for x,y in zip(vec,r))==0 for r in rows)), 'endpoint_basis: all(sum(x*y for x,y in zip(vec,r))==0 for r in rows)')
        check((math.gcd(*vec)==1), 'endpoint_basis: math.gcd(*vec)==1')
        adjacent.append(vec); clearings.append(str(D))
    K0=fmpq_mat([[r[j] for j in range(d)] for r in K])
    E0=fmpq_mat([[r[j] for j in range(d)] for r in adjacent])
    C=E0*K0.inv()
    check((all(C[i,j].denominator==1 for i in range(d) for j in range(d))), 'endpoint_basis: all(C[i,j].denominator==1 for i in range(d) for j in range(d))')
    check((C*fmpq_mat(K)==fmpq_mat(adjacent)), 'endpoint_basis: C*fmpq_mat(K)==fmpq_mat(adjacent)')
    index=abs(int(C.det()))
    check((index>=1), 'endpoint_basis: index>=1')
    return dict(source=source,map=[a,b],m=m,d=d,rank=d,index=str(index),index_bits=index.bit_length(),
                odd_clearings=clearings,adjacent_basis=adjacent,saturated_basis=K,
                integral_coordinates=[[int(C[i,j]) for j in range(d)] for i in range(d)])
