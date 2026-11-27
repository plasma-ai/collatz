"""Exact small-dimensional sphere enumeration for retained image-ray fibers.

The caller supplies the complete family and checks the input witness. A branch
limit is a refusal, never a truncated lower-bound certificate.
"""
from math import isqrt
from common import fmpq, fmpz_mat, require, dot, orthogonalize
from flint import fmpq_mat


def exact_small_cvp(target,basis,nonzero_functional=None,initial=None):
    """Complete rational sphere enumeration, used only in ranks two/three.

    With a functional, minimize over lattice vectors on which it is nonzero;
    otherwise minimize the affine coset of target. All branch bounds are exact.
    """
    rank=len(basis)
    require(rank in (2,3),'small exact sphere-enumeration domain')
    gram=fmpq_mat([[dot(x,y) for y in basis] for x in basis])
    alpha=fmpq_mat([[dot(target,x) for x in basis]])*gram.inv()
    orth=orthogonalize(basis)
    ds=[dot(v,v) for v in orth]
    mus=[[dot(basis[j],orth[i])/ds[i] for i in range(rank)] for j in range(rank)]
    projected=[sum(alpha[0,i]*basis[i][j] for i in range(rank)) for j in range(len(target))]
    perpendicular=[fmpq(x)-y for x,y in zip(target,projected)]
    perp2=dot(perpendicular,perpendicular)
    def roundq(x):
        return (2*int(x.numerator)+int(x.denominator))//(2*int(x.denominator))
    zs=[0]*rank
    for i in reversed(range(rank)):
        center=alpha[0,i]+sum((alpha[0,j]-zs[j])*mus[j][i] for j in range(i+1,rank))
        zs[i]=roundq(center)
    def vector(z):
        return [int(target[j]-sum(z[i]*basis[i][j] for i in range(rank))) for j in range(len(target))]
    if nonzero_functional is None:
        bestrow=vector(zs)
    else:
        require(initial is not None and nonzero_functional(initial)!=0,'nonzero sphere initial witness')
        bestrow=initial
    best=dot(bestrow,bestrow)-perp2
    counts=[0]*rank
    zs=[0]*rank
    def visit(i,partial):
        nonlocal best,bestrow
        if i<0:
            row=vector(zs)
            if nonzero_functional is not None and nonzero_functional(row)==0:
                return
            exact=dot(row,row)-perp2
            require(exact==partial,'complete exact sphere norm reconstruction')
            if exact<=best:
                best=exact;bestrow=row
            return
        budget=best-partial
        if budget<0:
            return
        center=alpha[0,i]+sum((alpha[0,j]-zs[j])*mus[j][i] for j in range(i+1,rank))
        p,q=int(center.numerator),int(center.denominator)
        rad2=budget/ds[i]*q*q
        root=isqrt(int(rad2.numerator)//int(rad2.denominator))
        low=-(-(p-root)//q);high=(p+root)//q
        # This cap is a computation refusal, never a mathematical truncation.
        require(high-low<10000,'finite exact sphere width within declared test budget')
        for z in sorted(range(low,high+1),key=lambda z:abs(q*z-p)):
            counts[i]+=1;zs[i]=z
            visit(i-1,partial+(center-z)**2*ds[i])
    visit(rank-1,fmpq(0))
    lower=(int((best+perp2).numerator).bit_length()-
           int((best+perp2).denominator).bit_length()-1)//2
    require(best+perp2>=fmpq(2)**(2*lower),'exact global image-ray norm lower bound')
    return bestrow,dict(minimum_full_norm2=str(best+perp2),branch_counts=counts,
                       norm_lower_power2=lower)
