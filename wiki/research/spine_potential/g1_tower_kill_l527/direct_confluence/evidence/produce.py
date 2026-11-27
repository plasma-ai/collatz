"""Explore one literal filtered-value coset family; output is not evidence.

Run from the repository root with uv run --no-sync python and this path.
Defaults: seed 65534, grade 20, contact 37, valuation levels 0 through 24.
Writes a candidate under ignored output/. The accepted assets are checked
separately by main.py. Exact nearest-plane rounding plus local translates
is a finite selector, not a shortest-vector or cofinal claim.
"""
import argparse
from itertools import product
import json
from math import gcd
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'util'))
from common import (require, source, contacts, root_basis, combine, rows, pair,
                    image, price, orthogonalize, dot, fmpq, fmpq_poly, fmpz_mat)
from flint import fmpq_mat


def reduced(pairs,grade):
    if not pairs:
        return []
    matrix = fmpz_mat(rows(pairs,grade))
    red,change = matrix.lll(transform=True)
    require(red == change*matrix and abs(change.det()) == 1,'exact discovery basis transform')
    out = [combine([int(change[i,j]) for j in range(change.ncols())],pairs)
           for i in range(change.nrows())]
    return sorted(out,key=lambda U:sum(abs(c) for row in rows([U],grade) for c in row))


def nearest(target,basis):
    orth = orthogonalize(basis)
    residual = [fmpq(c) for c in target]
    coeff = [0]*len(basis)
    for i in reversed(range(len(basis))):
        c = dot(residual,orth[i])/dot(orth[i],orth[i])
        q = (2*int(c.numerator)+int(c.denominator))//(2*int(c.denominator))
        coeff[i] = q
        residual = [x-q*y for x,y in zip(residual,basis[i])]
    return coeff


def main():
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument('--start',type=int,default=65534)
    parser.add_argument('--grade',type=int,default=20)
    parser.add_argument('--contact',type=int,default=37)
    parser.add_argument('--max-level',type=int,default=24)
    args = parser.parse_args()
    start,h,N = args.start,args.grade,args.contact
    F,info = source(start,N)
    basis = reduced(contacts(F,h,N),h)
    values = [image(U,h)[0]*info['C']+image(U,h)[1] for U in basis]
    matrix = fmpz_mat([[v] for v in values])
    H,T = matrix.hnf(transform=True)
    require(H == T*matrix and abs(T.det()) == 1,'complete discovery value ideal')
    pivots = [i for i in range(H.nrows()) if H[i,0]]
    require(len(pivots) == 1,'a nonzero value ideal is required')
    pivot = pivots[0]
    delta = abs(int(H[pivot,0]))
    sign = 1 if H[pivot,0]>0 else -1
    V = combine([sign*int(T[pivot,j]) for j in range(T.ncols())],basis)
    null = [combine([int(T[i,j]) for j in range(T.ncols())],basis)
            for i in range(T.nrows()) if not H[i,0]]
    best = None
    for level in range(args.max_level+1):
        target = tuple(2**level*z for z in V)
        correction = reduced(null+[tuple(2*z for z in target)],h)
        correction_rows = rows(correction,h)
        rr = nearest([-x for x in rows([target],h)[0]],correction_rows)
        candidate = combine([1]+rr,[target]+correction)
        for shift in product((-1,0,1),repeat=len(correction)):
            U = combine([1]+list(shift),[candidate]+correction)
            actual = image(U,h)[0]*info['C']+image(U,h)[1]
            require(actual%(2**(level+1)*delta) == 2**level*delta,'discovery precision coset')
            row = rows([U],h)[0]
            measured = price(U,h,info['C'])
            key = -measured['margin'],sum(abs(x) for x in row)
            if best is None or key < best[0]:
                best = key,U,measured,level
    _,U,measured,level = best
    roots = reduced(root_basis(F,h+1,N,info['C']),h+1)
    matrix = fmpq_mat(rows(roots,h+1))
    rref,rank = matrix.rref()
    columns = [next(j for j in range(matrix.ncols()) if rref[i,j]) for i in range(rank)]
    square = fmpq_mat([[matrix[i,j] for j in columns] for i in range(rank)])
    D = fmpq_poly([-2,3])
    numerator = rows([tuple(D*z for z in U)],h+1)[0]
    coeff = fmpq_mat([[numerator[j] for j in columns]])*square.inv()
    require(all(coeff[0,j].denominator == 1 for j in range(rank)) and
            coeff*matrix == fmpq_mat([numerator]),'complete integer useful root relation')
    data = dict(start=start,grade=h,contact=N,level=level,coefficient_row=rows([U],h)[0],
                root_basis=rows(roots,h+1),root_relation=[int(coeff[0,j]) for j in range(rank)],
                measured=measured)
    output = HERE/'output'
    output.mkdir(exist_ok=True)
    (output/'candidate.json').write_text(json.dumps(data,indent=2)+'\n')
    print(dict(start=start,grade=h,contact=N,level=level,margin=measured['margin']))


if __name__ == '__main__':
    main()
