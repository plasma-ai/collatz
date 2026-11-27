"""Unequal-degree coupled useful cosets, with every odd denominator paid."""
from fractions import Fraction as F
from util.full_conductor import check
import math

from flint import fmpz_mat

from util.modules import native
from util.lattices import normalize, saturated_kernel
from util.quotients import dot



def v2(n):
    check((n), 'rectangular: n')
    n=abs(n)
    return (n & -n).bit_length()-1


def one(source,a,b,m,na,nb,np,witness):
    _,full,_=native(source,a,b,m)
    _,norm,counts=normalize(source,a,b,m)
    lengths=[na,nb,np]
    rows=[]
    for k in range(m):
        row=[F(full[k-j]) if 0<=k-j<m else F(0) for j in range(na)]
        row += [norm[k-j] if 0<=k-j<m else F(0) for j in range(nb)]
        row += [F(-int(k==j)) for j in range(np)]
        dd=math.lcm(*(x.denominator for x in row))
        rows.append([int(dd*x) for x in row])
    K=saturated_kernel(rows,sum(lengths))
    weights=[source*2**j for j in range(na)]+[source*2**j for j in range(nb)]+[2**j for j in range(np)]
    values=[dot(row,weights) for row in K]
    check((all(z%(1<<m)==0 for z in values)), 'rectangular: all(z%(1<<m)==0 for z in values)')
    H,T=fmpz_mat([[z//(1<<m)] for z in values]).hnf(transform=True)
    nonzero=[i for i in range(len(K)) if H[i,0]]
    if not nonzero:
        check(witness is None, 'zero image declared without useful row')
        return dict(source=source,map=[a,b],m=m,lengths=lengths,zero_image=True)
    check((len(nonzero)==1), 'rectangular: len(nonzero)==1')
    idx=nonzero[0]
    image=int(H[idx,0])
    check(witness is not None, 'nonzero image has a retained representative')
    check(list(map(len, witness)) == lengths, 'retained coefficient widths')
    row = [x for polynomial in witness for x in polynomial]
    check(all(type(x) is int for x in row), 'ordinary integer witness coefficients')
    target = [x*w for x,w in zip(row,weights)]
    check((all(x%w==0 for x,w in zip(target,weights))), 'rectangular: all(x%w==0 for x,w in zip(target,weights))')
    row=[x//w for x,w in zip(target,weights)]
    check((all(dot(row,r)==0 for r in rows)), 'rectangular: all(dot(row,r)==0 for r in rows)')
    check((dot(row,weights)==image*(1<<m)), 'rectangular: dot(row,weights)==image*(1<<m)')
    A,B,P=row[:na],row[na:na+nb],row[na+nb:]
    norm_product=[sum((F(B[j])*norm[k-j] for j in range(nb) if 0<=k-j<m),F(0)) for k in range(m)]
    check((all(x.denominator==1 for x in norm_product)), 'rectangular: all(x.denominator==1 for x in norm_product)')
    # Fractional-part integrality follows from both remaining components being integral.
    alpha=sum(x*2**j for j,x in enumerate(A))+sum(x*2**j for j,x in enumerate(B))
    beta=sum(x*2**j for j,x in enumerate(P))
    content=math.gcd(alpha,beta)
    aa,bb=alpha//content,beta//content
    actual_value=source*aa+bb
    precision=v2(actual_value)
    bill=source*abs(aa)+abs(bb)
    check((actual_value and bill>=abs(actual_value)), 'rectangular: actual_value and bill>=abs(actual_value)')
    poly_bill=sum(map(abs,target))
    return dict(source=source,map=[a,b],m=m,lengths=lengths,rank=len(K),image=image,
                polynomials=[A,B,P],odd_denominator=str(a**counts[-1]),
                normalized_integral_product=list(map(str,norm_product)),
                normalized_nonzero=any(B),primitive_pair=list(map(str,[aa,bb])),
                original_content=str(content),contact_precision=m-v2(content),
                actual_precision=precision,value=str(actual_value),bill=str(bill),
                polynomial_bill=str(poly_bill),poly_excess=math.log2(poly_bill)-m,
                refunded_poly_excess=math.log2(poly_bill)-math.log2(content)-precision,
                original_excess=math.log2(bill)-precision)
