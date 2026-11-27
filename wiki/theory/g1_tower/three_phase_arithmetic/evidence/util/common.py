"""Exact arithmetic shared by the three-phase content evidence drivers."""

from math import gcd, lcm

from flint import fmpq, fmpq_mat
from gmpy2 import mpz, remove
from sympy import isprime, primitive_root
from tools import Checker

CHECKER = Checker(quiet=True)
CHECK_COUNT = 0


def ck(value, label="exact arithmetic"):
    """Fail closed, including under python -O."""
    global CHECK_COUNT
    CHECK_COUNT += 1
    if not CHECKER.check(f"{label} [{CHECK_COUNT}]", bool(value)):
        raise ArithmeticError(str(label))


def vp(x, p):
    if not x:
        return 10**9
    return int(remove(mpz(abs(x)), p)[1])


def order(a, p):
    q = a * pow(2, -1, p) % p
    ck(q != 0, "unit multiplier")
    value = q
    m = 1
    while value != 1:
        value = value * q % p
        m += 1
        ck(m <= p - 1, "finite multiplicative order")
    return m


def cyclotomic_exponent(n, m):
    return sum(max(0, n - 3*m*(k + (k+1)//2)) for k in range(1, n+1))


def rational_pencil(n, a=3, eta=1, d=1):
    """Return W_n(a/2,X) itself, with X formal and all coefficients exact."""
    q = fmpq(a, 2)
    aa = [fmpq(1)]
    bb = [fmpq(-eta)]
    for j in range(1, 2*n-1):
        u = q ** (d + (j+2)//3)
        aa.append(u*aa[-1])
        bb.append(u*bb[-1] - eta*2**j)
    A = fmpq_mat([[aa[i+j] for j in range(n)] for i in range(n)])
    B = fmpq_mat([[bb[i+j] for j in range(n)] for i in range(n)])
    det_a = A.det()
    ck(det_a != 0, "invertible rational homogeneous pencil")
    polynomial = (-A.solve(B)).charpoly() * det_a
    ck(polynomial(0) == B.det(), "pencil evaluation at zero")
    ck(polynomial(1) == (A+B).det(), "pencil evaluation at one")
    return polynomial


def odd_content(polynomial, scale=1):
    coefficients = [coefficient*scale**k for k, coefficient in enumerate(polynomial)]
    denominator = lcm(*(int(c.denominator) for c in coefficients))
    ck(denominator & (denominator-1) == 0, "dyadic denominators only")
    content = gcd(*(int(c*denominator) for c in coefficients))
    ck(content > 0, "nonzero polynomial content")
    return content >> vp(content, 2)


def root_lift(m, ell, precision):
    """Deterministic Teichmuller lift of one primitive m-th root."""
    ck(isprime(ell) and (ell-1) % m == 0, "admissible auxiliary prime")
    residue = pow(int(primitive_root(ell)), (ell-1)//m, ell)
    ck(all(pow(residue, k, ell) != 1 for k in range(1, m)), "primitive residue root")
    modulus = mpz(ell)**precision
    omega = pow(mpz(residue), mpz(ell)**(precision-1), modulus)
    ck(pow(omega, m, modulus) == 1, "lifted root at full precision")
    ck(omega % ell == residue, "root residue preserved")
    return omega


def determinant_order(n, p, precision, q, X, d=1):
    """Exact local determinant order with minimum-valuation pivoting.

    All row entries have order at least the pivot order. Division in the
    elimination factor therefore loses no precision after multiplication
    back into the pivot row. Every pivot must remain below precision.
    """
    modulus = mpz(p)**precision
    moments = [mpz(X-1) % modulus]
    for j in range(1, 2*n-1):
        moments.append((pow(q, d+(j+2)//3, modulus)*moments[-1] - pow(mpz(2), j, modulus)) % modulus)
    matrix = {i: [moments[i+j] for j in range(n)] for i in range(n)}
    columns = set(range(n))
    exponents = []
    while matrix:
        value, ri, cj = min((vp(row[j], p), i, j) for i, row in matrix.items() for j in columns)
        ck(value < precision, "local pivot below working precision")
        exponents.append(value)
        pivot_row = matrix.pop(ri)
        columns.remove(cj)
        power = mpz(p)**value
        unit_inverse = pow(pivot_row[cj]//power, -1, modulus)
        for row in matrix.values():
            ck(row[cj] % power == 0, "integral elimination factor")
            factor = (row[cj]//power)*unit_inverse % modulus
            for j in columns:
                row[j] = (row[j] - factor*pivot_row[j]) % modulus
            row[cj] = mpz(0)
    return sum(exponents), exponents
