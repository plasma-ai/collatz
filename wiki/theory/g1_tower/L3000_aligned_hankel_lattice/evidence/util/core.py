"""Rational pencils, modular seed evaluations, and certified lattice changes."""

from fractions import Fraction
from math import comb, gcd, lcm, log2

from flint import fmpq, fmpq_mat, fmpq_poly, fmpz_mat, nmod_poly
from tools import Checker

CHECKER = Checker(quiet=True)


def ck(ok, name):
    if not CHECKER.check(name, bool(ok)):
        raise ArithmeticError(name)


def phi(j):
    a, r = divmod(j, 3)
    return 3*a*(a+1)//2 + r*(a+1)


def v2(value):
    value = abs(int(value))
    if not value:
        raise ArithmeticError('finite valuation requested at zero')
    return (value & -value).bit_length()-1


def raw_value(n, shift):
    ck(n > 0 and n % 7 == 0 and 4*shift >= -n, 'spectral domain')
    nodes = [k for k in range(1, 3*(n//7)+1) for _ in range(1 if k % 3 == 0 else 3)]
    value = Fraction(2*n*(n+shift))
    for i, k in enumerate(nodes):
        value += (2*(k-1) + phi(k) - (Fraction(2, 3) if k % 3 else 0)
                  + Fraction((2*(n-1-i)+shift)*k, 3))
    ck(value.denominator == 1, 'integral packet valuation')
    return int(value)


def derivative_loss(n, shift):
    b = n//7
    return (17*b*b+69*b-8)//2 + shift*(b+2) + phi(2*n-2+shift)


def coefficients(n, shift, multiplier=3, sign=1):
    q, z = fmpq(multiplier, 2), fmpq(4, multiplier)
    aa, bb = {0: fmpq(-sign*multiplier)}, {0: fmpq(-1)}
    for j in range(1, max(1, 2*n-1+shift)):
        step = q**((j+2)//3)
        aa[j], bb[j] = step*aa[j-1], step*bb[j-1]-z**j
    for j in range(0, min(0, shift), -1):
        step = q**((j+2)//3)
        aa[j-1], bb[j-1] = aa[j]/step, (bb[j]+z**j)/step
    A = fmpq_mat([[aa[i+j+shift] for j in range(n)] for i in range(n)])
    B = fmpq_mat([[bb[i+j+shift] for j in range(n)] for i in range(n)])
    determinant = A.det()
    if determinant:
        polynomial = (-A.solve(B)).charpoly()*determinant
    else:
        values = [(A*m+B).det() for m in range(n+1)]
        polynomial, basis, x = fmpq_poly(0), fmpq_poly(1), fmpq_poly([0, 1])
        for k in range(n+1):
            polynomial += values[0]*basis
            values = [b-a for a, b in zip(values, values[1:])]
            basis = basis*(x-k)/(k+1)
    ck(polynomial(0) == B.det(), 'pencil evaluation at zero')
    ck(polynomial(1) == (A+B).det(), 'pencil evaluation at one')
    denominator = lcm(*(int(c.denominator) for c in polynomial))
    integers = [int(c*denominator) for c in polynomial]
    content = gcd(*integers)
    ck(content > 0, 'nonzero polynomial')
    cs = [c//content for c in integers]
    ck(gcd(*cs) == 1, 'full primitive content')
    return cs, denominator, content


def seed(precision, multiplier=3, sign=1):
    modulus = 1 << precision
    numerator, previous, k = 0, 0, 0
    while 2*k+phi(k) < precision:
        exponent = k+phi(k)
        numerator = (numerator*pow(multiplier, exponent-previous, modulus)
                     + (1 << (2*k+phi(k)))) % modulus
        previous, k = exponent, k+1
    return -sign*numerator*pow(pow(multiplier, previous+1, modulus), -1, modulus) % modulus


def evaluate(cs, x, modulus):
    value = 0
    for c in reversed(cs):
        value = (value*x+c) % modulus
    return value


def squarefree_prime(cs):
    for prime in (101, 103, 107, 109, 127):
        p = nmod_poly([c % prime for c in cs], prime)
        if p.degree() == len(cs)-1 and p.gcd(p.derivative()).degree() == 0:
            return prime
    return None


def family(n, start, expected_V, height_bound, multiplier=3, sign=1, structure=None):
    shifts = list(range(start, start+n+1))
    inputs, valuations = [], []
    for a in shifts:
        cs, den, content = coefficients(n, a, multiplier, sign)
        inputs.append(cs+[0]*(n+1-len(cs)))
        valuations.append(raw_value(n, a)+v2(den)-v2(content))
        if sign == -1:
            plus, den_plus, content_plus = coefficients(n, a, multiplier, 1)
            ck(cs == [c*(-1)**k for k, c in enumerate(plus)]
               and (den, content) == (den_plus, content_plus), 'offset covariance')
    V = max(valuations)
    ck(V == expected_V, 'retained common valuation')
    B = fmpz_mat([[c << (V-v) for c in row] for row, v in zip(inputs, valuations)])
    determinant = int(B.det())
    ck(determinant != 0, 'finite full rank')
    R, T = B.lll(transform=True)
    ck(T*B == R and abs(T.det()) == 1, 'exact unimodular lattice transformation')
    rows = [[int(R[i, j]) for j in range(n+1)] for i in range(n+1)]
    H = max(sum(abs(c) for c in row).bit_length() for row in rows)
    ck(H <= height_bound, 'retained spanning-family height bound')
    precision = max(V, max(sum(abs(int(B[i, j])) for j in range(n+1)).bit_length()
                           for i in range(n+1))) + 1000+n*n
    modulus, rho = 1 << precision, seed(precision, multiplier, sign)
    for cs, a, v in zip(inputs, shifts, valuations):
        value = evaluate(cs, rho, modulus)
        ck(value != 0 and v2(value) == v, 'exact input seed valuation')
        derivative = [j*cs[j] for j in range(1, n+1)]
        value = evaluate(derivative, rho, modulus)
        ck(value != 0 and v2(value) == v-derivative_loss(n, a), 'exact first-jet loss')
    witnesses = []
    for row in rows:
        value = evaluate(row, rho, modulus)
        ck(value != 0 and v2(value) >= V, 'nonzero reduced seed evaluation')
        content = gcd(*row)
        primitive = [c//content for c in row]
        while primitive and primitive[-1] == 0:
            primitive.pop()
        witness = squarefree_prime(primitive)
        ck(witness is not None, 'squarefree reduction preserving degree')
        witnesses.append(witness)
    result = dict(n=n, start=start, multiplier=multiplier, sign=sign,
                  V=V, H=H, margin=V-H, rank=n+1,
                  log2_covolume_per_rank=log2(abs(determinant))/(n+1),
                  first_derivative_loss=max(derivative_loss(n, a) for a in shifts),
                  squarefree_witness_primes=witnesses)
    if structure is not None:
        W = []
        for k in range(n+1):
            vals = [evaluate([comb(j, k)*row[j] for j in range(k, n+1)], rho, modulus)
                    for row in rows]
            ck(all(vals), 'Taylor precision sufficient')
            W.append(min(v2(v) for v in vals))
        derivative_rows = fmpq_mat([[j*row[j] for j in range(1, n+1)]+[0] for row in rows])
        C = derivative_rows*fmpq_mat(R).inv()
        ck(C*fmpq_mat(R) == derivative_rows, 'rational derivative action')
        denominator = lcm(*(int(C[i, j].denominator) for i in range(n+1) for j in range(n+1)))
        closure_loss = v2(denominator)
        extra_index = v2(determinant)-sum(W)
        ck((closure_loss, extra_index) == structure, 'exact closure obstruction and Taylor index')
        ck(V-W[1] == result['first_derivative_loss'], 'first Taylor minimum')
        result.update(derivative_closure_loss=closure_loss, additional_dyadic_index=extra_index,
                      hasse_minima=W)
    return result
