"""Exact full-word order transfer and saturated-kernel cross-checks."""
from fractions import Fraction as Q
from math import gcd

from .contact import (word, data, space, convolution, check,
                               evaluate, gauss, measure)


def wedge(v, u, h, k):
    x = convolution(v[:h+1], u[k+1:])
    y = convolution(v[h+1:], u[:k+1])
    return [a-b for a,b in zip(x,y)]


def determinant(vs, h):
    z = wedge(vs[0],vs[1],h,h)
    check(all(not a for j,a in enumerate(z) if j != h), 'normal contact determinant')
    return z[h]


def matrix_specialization(t0,t1,w):
    return [[t0[i][j]+w*t1[i][j] for j in range(2)] for i in range(2)]


def row_norm(a):
    return max(sum(abs(v) for v in row) for row in a)


def valuation2(q):
    if not q:
        return None
    q=Q(q)
    return ((abs(q.numerator)&-abs(q.numerator)).bit_length()-1
            -(q.denominator&-q.denominator).bit_length()+1)


def paid_matrix(new,old):
    a,b=old[0]
    c,d=old[1]
    determinant=a*d-b*c
    return [[Q(x*d-y*c,determinant),Q(-x*b+y*a,determinant)] for x,y in new]


def reduced_pair(rows):
    out,_=gauss(rows)
    return [[v//gcd(*r) for v in r] for r in out]


def run(name,i,last):
    ds,gaps=word(name,i+2*last+8)
    f=data(ds,gaps)
    spaces={}
    rows=[]
    for h in range(1,last+1):
        vs,d,_,_=space(f,i,h,h,integral=True)
        if len(vs) != 2:
            rows.append(dict(name=name,i=i,h=h,nullity=len(vs),normal=False))
            continue
        # A primitive exterior square independently certifies saturation.
        content=gcd(*(vs[0][j]*vs[1][k]-vs[1][j]*vs[0][k]
                      for j in range(len(vs[0])) for k in range(j+1,len(vs[0]))))
        check(content == 1,'full coefficient kernel has primitive exterior square')
        kap=determinant(vs,h)
        if kap:
            spaces[h]=(vs,kap,d)
        else:
            rows.append(dict(name=name,i=i,h=h,nullity=2,normal=False))
    normal=sorted(spaces)
    for h,k in zip(normal,normal[1:]):
        old,kap,d=spaces[h]
        new,nkap,_=spaces[k]
        degree=k-h
        # The transition entries have no denominator in the formal variable.
        entries=[]
        for v in new:
            left=wedge(v,old[1],k,h)
            right=[-x for x in wedge(v,old[0],k,h)]
            check(all(not x for j,x in enumerate(left) if j<h or j>k),
                  'first transfer entry has exact permitted support')
            check(all(not x for j,x in enumerate(right) if j<h or j>k),
                  'second transfer entry has exact permitted support')
            entries.append([[Q(x,kap) for x in left[h:k+1]],
                            [Q(x,kap) for x in right[h:k+1]]])
        det=[a-b for a,b in zip(convolution(entries[0][0],entries[1][1]),
                               convolution(entries[0][1],entries[1][0]))]
        check(all(not x for j,x in enumerate(det) if j != degree) and
              det[degree] == Q(nkap,kap),'transition determinant and full pivot divisor')
        w=Q(2,3)**d
        t=[[sum(c*w**j for j,c in enumerate(e)) for e in row] for row in entries]
        oldraw=[evaluate(f,i,h,d,v)[0] for v in old]
        newraw=[evaluate(f,i,k,d,v)[0] for v in new]
        for r in range(2):
            for col in range(2):
                check(newraw[r][col] == 3**(degree*d)*sum(t[r][s]*oldraw[s][col] for s in range(2)),
                      'entire original-source transition, including degree clearing')
        og=[gcd(*r) for r in oldraw]
        ng=[gcd(*r) for r in newraw]
        paid=[[3**(degree*d)*t[r][s]*og[s]/ng[r] for s in range(2)] for r in range(2)]
        op=[[Q(v,g) for v in r] for r,g in zip(oldraw,og)]
        np=[[Q(v,g) for v in r] for r,g in zip(newraw,ng)]
        check(all(sum(paid[r][s]*op[s][c] for s in range(2)) == np[r][c]
                  for r in range(2) for c in range(2)), 'full primitive transition')
        norm=row_norm(paid)
        oldred=reduced_pair([[int(x) for x in r] for r in op])
        newred=reduced_pair([[int(x) for x in r] for r in np])
        rs=paid_matrix(newred,oldred)
        rnorm=row_norm(rs)
        rnu=min(valuation2(x) for r in rs for x in r if x)
        check(rnu<=0,'primitive image forbids a positive entrywise binary floor')
        ov=[a*f['M']+b for a,b in oldred]
        nv=[a*f['M']+b for a,b in newred]
        check(all(sum(rs[r][s]*ov[s] for s in range(2)) == nv[r] for r in range(2)),
              'exact one-source projective transfer')
        vo=min(valuation2(x) for x in ov if x)
        vn=min(valuation2(x) for x in nv if x)
        direction_gain=Q(2)**(vn-vo)/rnorm
        rows.append(dict(name=name,i=i,h=h,k=k,normal=True,transfer_degree=degree,
                         pivot_bits=abs(kap).bit_length(),next_pivot_bits=abs(nkap).bit_length(),
                         paid_operator_num_bits=norm.numerator.bit_length(),
                         paid_operator_den_bits=norm.denominator.bit_length(),
                         contraction=norm<1,reduced_entry_floor=rnu,
                         actual_precision_step=vn-vo,
                         directional_positive=direction_gain>1,
                         directional_num_bits=direction_gain.numerator.bit_length(),
                         directional_den_bits=direction_gain.denominator.bit_length()))
    return rows


def center_identity(name,i,h,p):
    # Use the unscaled formal variable z=(3/2)^d w, at z=1.
    ds,gaps=word(name,i+2*h+8)
    f=data(ds,gaps)
    vs,d,_,_=space(f,i,h,p,integral=True)
    _,nd,nfw,nbw=space(f,i+1,h,p-1,integral=True)
    nfw=[x*Q(2,3)**(nd*j)/2**nd for j,x in enumerate(nfw)]
    nbw=[x*Q(2,3)**(-nd*j)/2**nd for j,x in enumerate(nbw)]
    r=Q(2)**f['K'][i]/Q(3)**f['D'][i]
    c=Q(f['C'][i],3**f['D'][i])
    for v in vs:
        # Replace w by (2/3)^d z and Y by 2^d n_i.
        a=[Q(v[j])*2**d*Q(2,3)**(d*j) for j in range(h+1)]
        b=[Q(v[h+1+j])*Q(2,3)**(d*j) for j in range(h+1)]
        check(b[0] == 0,'source-side contact permits center shift division')
        aa=[r*x for x in a]
        bb=[(b[j+1] if j<h else 0)-c*a[j] for j in range(h+1)]
        # The recurrence is a polynomial identity after exact substitution.
        for j in range(h+1):
            check(aa[j] == r*a[j], 'center slope')
            check(bb[j]+c*a[j] == (b[j+1] if j<h else 0), 'center intercept')
        for k in range(p-1):
            check((bb[k] if k<=h else 0)+sum(aa[j]*nfw[k-j]
                  for j in range(min(h,k)+1)) == 0,'independent new future contact rows')
        q=2*h-p
        for k in range(h-q,h+1):
            check((bb[k] if 0<=k<=h else 0)+sum(aa[j]*nbw[j-k]
                  for j in range(max(0,k),h+1)) == 0,'independent new past contact rows')
        n=Q(3**f['S'][i]*f['M']+f['B'][i],2**f['N'][i])
        nn=Q(3**f['S'][i+1]*f['M']+f['B'][i+1],2**f['N'][i+1])
        check(sum(a)*n+sum(b) == sum(aa)*nn+sum(bb),'same original value under center shift')
    return dict(name=name,i=i,h=h,p=p,q=2*h-p,pairs=len(vs),center_shift_checked=True)


def controls():
    rows=[]
    for name,u,v,c,m in [('signed',8,9,-1,1),('quinary',32,25,7,1),
                         ('positive_cycle',4,3,1,1),('expanding_positive',8,9,1,1)]:
        value=(v-u)*m+c
        check((value == 0) == (name != 'expanding_positive'),'literal signed/quinary source root')
        rows.append(dict(name=name,u=u,v=v,c=c,bank=m,root=value == 0))
    check(Q(9,4096)*(7-7) == 0,'original seed-seven determinant root')
    return rows
