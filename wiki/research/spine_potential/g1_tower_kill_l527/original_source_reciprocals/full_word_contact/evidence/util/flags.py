"""Exact odd-saturation flags, precision-filter payments and root controls."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

from .contact import data, space, evaluate, xgcd
from .transfer import paid_matrix
from .words import check, val


def same_lattice(left, right):
    for a, b in ((left, right), (right, left)):
        t = paid_matrix(a, b)
        check(all(x.denominator == 1 for r in t for x in r),
              'both exact integral lattice inclusions')


def filter_image(a, W, rho, M, T):
    check(T >= a+W, 'full precision-filter domain')
    delta0 = val(M-rho, 2)
    delta = W if delta0 is None else min(W, delta0)
    debt = W-delta
    basis = [[2**a, -2**a*rho], [0, 2**(a+W)]]
    e1, e2 = (x*M+y for x,y in basis)
    g,u,v = xgcd(e1,e2)
    multiplier = 2**T // gcd(2**T,g)
    params = [[u*multiplier,v*multiplier],[e2//g,-e1//g]]
    actual = [[sum(c[j]*basis[j][k] for j in range(2))
               for k in range(2)] for c in params]
    scale = 2**(a+debt)
    expected = [[scale,-scale*M],[0,2**T]]
    same_lattice(actual,expected)
    check(val(gcd(*(x for r in actual for x in r)),2) == a+debt,
          'precision filter pays its entire binary common factor')
    return debt


def mismatch():
    depths = [9,7,9,5,3,6,1,4,8,9,10,7,13,6,9,12,12,7,
              3,10,4,1,6,13,5,13,14,1,15,8,14,1,13,13,10,3]
    gaps = ['EEOEEOOEE','EOEE','E','EEOEEOOEE','EE','EOOE','EOEE',
            'EEOEEOOEE','E','EOEE','EEOEEOOEE','EE','EE','E','EE','E',
            'EE','EEOEEOOEE','EOEE','EOOE','E','EOEE','EEOEEOOEE',
            'EOOE','EOOE','EOEE','E','EOEE','EE','EOEE','EE',
            'EEOEEOOEE','EOOE','EE','EEOEEOOEE']
    f = data(depths,gaps)
    pairs,d,_,_ = space(f,12,2,2,integral=True)
    raw = [evaluate(f,12,2,d,v)[0] for v in pairs]
    a = val(gcd(*(x for r in raw for x in r)),2)
    det = raw[0][0]*raw[1][1]-raw[0][1]*raw[1][0]
    W = val(det,2)-2*a
    rows = [[x//2**a for x in r] for r in raw]
    x,y = next(r for r in rows if r[0] % 2)
    rho = (-y*pow(x,-1,2**W)) % 2**W
    V = min(val(x*f['M']+y,2) for x,y in rows if x*f['M']+y)
    check((a,W,V)==(13,153,148),'fixed complete-word mismatch witness')
    canonical = [[1,-rho],[0,2**W]]
    lift = paid_matrix(canonical,rows)
    check(all(x.denominator % 2 for r in lift for x in r),
          'mismatched canonical image has an odd-denominator lift')
    for extra in (0,1,17):
        check(filter_image(a,W,rho,f['M'],a+W+extra)==5,
              'the five-bit mismatch debt is paid exactly')
    return a,W,V


def controls():
    count = 0
    for M in (1,5,7,27):
        previous = None
        for W in (2,4,8,16):
            rho = M % 2**W
            basis = [[1,-rho],[0,2**W]]
            for extra in (0,7):
                check(filter_image(0,W,rho,M,W+extra)==0,
                      'a matching source flag has no mismatch debt')
            if previous:
                U,oldrho,old = previous
                t = [[1,(oldrho-rho)//2**U],[0,2**(W-U)]]
                check(all(sum(t[i][j]*old[j][k] for j in range(2))==basis[i][k]
                          for i in range(2) for k in range(2)),
                      'exact triangular canonical flag transport')
            if M < 2**W:
                check(basis[0][0]*M+basis[0][1]==0,
                      'one fixed ordinary source retains its root direction')
            previous = W,rho,basis
    d = 6
    choices = list(product(range(-2,3),repeat=3))
    weights = [2**(d*j)*3**(d*(2-j)) for j in range(3)]
    check(4*2*2**d < 3**d-2**d,'small-coefficient guard strict threshold')
    for aa in choices:
        for bb in choices:
            if not any(aa+bb):
                continue
            A = sum(x*w for x,w in zip(aa,weights))
            B = sum(x*w for x,w in zip(bb,weights))
            check(bool(A or B),'small coefficient pair has nonzero specialization')
            if A:
                root = -Q(B,A)
                eligible = (root > 0 and root.denominator == 1 and
                            val(root.numerator,2)==d)
                check(not eligible,'no positive bank root of the prescribed exact depth')
            count += 1
    check(count==15624,'complete bounded-coefficient root-control domain')
    for d in (1,2,4,8):
        R=2**d
        check(4*R*2**d >= 3**d-2**d,
              'literal positive integer root lies outside the small-height guard')
    return count
