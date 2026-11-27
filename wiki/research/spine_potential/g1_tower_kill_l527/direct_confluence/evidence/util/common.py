"""Exact literal contact arithmetic shared by witness checking and discovery."""
from math import gcd
from pathlib import Path
import sys

from flint import fmpq, fmpq_poly, fmpz_mat

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
sys.path.insert(0, str(ROOT))
from tools import Checker

C = Checker(quiet=True)
sys.set_int_max_str_digits(0)


def require(condition, message):
    if not C.check(message, bool(condition)):
        raise ArithmeticError(message)


def v2(value):
    x = fmpq(value)
    require(bool(x), 'valuation of a nonzero rational')
    a, b = abs(int(x.numerator)), int(x.denominator)
    return (a & -a).bit_length() - (b & -b).bit_length()


def source(start, order, p=3, eta=1):
    x, even, coefficients, odds = start, 0, [], []
    for _ in range(order):
        block = 0
        while x % 2 == 0:
            block += 1 << even
            even += 1
            x //= 2
        coefficients.append(eta * block)
        odds.append(x)
        x = (p * x + eta) // 2
    constant = (p - 2) * start + eta
    F = fmpq_poly(coefficients)
    w = fmpq(2, p)
    require(constant + F(w) == fmpq(2**(order + even) * ((p-2)*x+eta), p**order),
            'complete literal prefix identity')
    distinct = len(set(odds)) == len(odds)
    if p == 3 and eta == 1 and distinct:
        require((constant + F(w))**6 <= fmpq(8*start, 3)**6 * (order+1),
                'complete real mass bound on distinct positive odd states')
    return F, dict(C=constant, E=even, endpoint=x, distinct=distinct)


def kernel(equations, columns=None):
    if not equations:
        return [[int(i == j) for j in range(columns)] for i in range(columns)]
    A = fmpz_mat(equations).transpose()
    H, U = A.hnf(transform=True)
    require(H == U*A and abs(U.det()) == 1, 'unimodular exact integer kernel')
    return [[int(U[i,j]) for j in range(U.ncols())] for i in range(H.nrows())
            if all(H[i,j] == 0 for j in range(H.ncols()))]


def pair(row, grade):
    require(len(row) == 2*grade+1 and all(type(x) is int for x in row),
            'complete integral coefficient row')
    return fmpq_poly(row[:grade+1]), fmpq_poly(row[grade+1:])


def rows(pairs, grade):
    return [[int(Q[j]) for j in range(grade+1)] + [int(R[j]) for j in range(grade)]
            for Q, R in pairs]


def combine(coefficients, pairs):
    return tuple(sum((c*U[j] for c,U in zip(coefficients,pairs)), fmpq_poly([]))
                 for j in range(2))


def contact(U, F, grade, order):
    require(U[0].degree() <= grade and U[1].degree() < grade, 'both contact degree bounds')
    require(all(c.denominator == 1 for z in U for c in z), 'integral pair coefficients')
    residual = U[0]*F-U[1]
    require(all(residual[j] == 0 for j in range(order)), 'all complete contact equations')


def contacts(F, grade, order):
    require(0 <= grade <= order, 'complete contact constructor domain')
    equations = [[int(F[i-j]) if i >= j else 0 for j in range(grade+1)]
                 for i in range(grade, order)]
    out = []
    for q in kernel(equations, grade+1):
        Q = fmpq_poly(q)
        U = Q, fmpq_poly((Q*F).coeffs()[:grade])
        contact(U, F, grade, order)
        out.append(U)
    return out


def image(U, grade, p=3):
    out = [p**grade*z(fmpq(2,p)) for z in U]
    require(all(z.denominator == 1 for z in out), 'complete integral original image')
    return tuple(int(z) for z in out)


def price(U, grade, constant, p=3):
    raw = image(U, grade, p)
    content = gcd(*raw)
    value = raw[0]*constant+raw[1]
    require(value != 0, 'selected value is nonzero')
    primitive = [c//content for c in raw]
    height = sum(abs(c) for c in primitive)
    return dict(raw_value_v2=v2(value), image_content=content, primitive_image=primitive,
                margin=v2(value)-v2(content)-height.bit_length(),
                pair_content=gcd(*(int(c) for z in U for c in z)))


def root_basis(F, grade, order, constant):
    basis = contacts(F, grade, order)
    values = [image(U, grade)[0]*constant+image(U, grade)[1] for U in basis]
    return [combine(c,basis) for c in kernel([values],len(basis))]


def same_lattice(left, right, grade):
    require(len(left) == len(right), 'same lattice rank')
    if left:
        require(fmpz_mat(rows(left,grade)).hnf() == fmpz_mat(rows(right,grade)).hnf(),
                'equal full integral coefficient lattices')


def dot(a, b):
    return sum((x*y for x,y in zip(a,b)), fmpq(0))


def orthogonalize(basis):
    out = []
    for row in basis:
        v = [fmpq(x) for x in row]
        for old in out:
            coefficient = dot(v,old)/dot(old,old)
            v = [x-coefficient*y for x,y in zip(v,old)]
        require(dot(v,v) > 0, 'positive exact Gram-Schmidt pivot')
        out.append(v)
    return out
