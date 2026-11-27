from util.common import need
"""Reduce the saturated complementary-inverse direction, retaining all charges."""
from fractions import Fraction as F
from functools import reduce
from math import gcd, lcm, log2
from flint import fmpq_poly as QP, fmpq as Q, ctx
ctx.threads = 1
X = QP([0, 1])

def ev(a, z):
    return sum((F(str(v)) * z ** i for i, v in enumerate(a.coeffs())))

def lp(v):
    return max(range(2), key=lambda j: (v[j].degree(), j)) if any(v) else None

def sub(v, w, a):
    return [v[j] - a * w[j] for j in range(2)]

def popov(u, v):
    b = [u, v]
    while lp(b[0]) == lp(b[1]):
        j = lp(b[0])
        if b[0][j].degree() < b[1][j].degree():
            b.reverse()
        a = X ** (b[0][j].degree() - b[1][j].degree()) * (b[0][j].leading_coefficient() / b[1][j].leading_coefficient())
        b[0] = sub(b[0], b[1], a)
    for i in range(2):
        lead = b[i][lp(b[i])].leading_coefficient()
        b[i] = [x / lead for x in b[i]]
    return sorted(b, key=lp)

def rem(v, b):
    r = [QP([]), QP([])]
    while lp(v) is not None:
        j = lp(v)
        d = v[j].degree()
        if d >= b[j][j].degree():
            a = X ** (d - b[j][j].degree()) * (v[j].leading_coefficient() / b[j][j].leading_coefficient())
            v = sub(v, b[j], a)
        else:
            t = X ** d * v[j].leading_coefficient()
            r[j] += t
            v[j] -= t
    return r

def test(row, w):
    p, q, c, y0, M = (row['p'], row['q'], row['p'] - row['q'], row['source'], row['M'])
    y = y0
    for e in w:
        need((p * y + c * e) % q == 0, 'Exact obligation at line 43')
        y = (p * y + c * e) // q
    E = QP(w)
    beta = F(q, p)
    b = popov([QP([c]), c * E - p * y * X ** M], [QP([]), (p * X - q) * X ** M])
    need(sum((b[j][j].degree() for j in range(2))) == M + 1, 'Exact obligation at line 47')
    A = P = QP([])
    for (i, j), a in row['terms']:
        if j == 1:
            A -= a * X ** i
        else:
            need(j == 0, 'Exact obligation at line 52')
            P += a * X ** i
    before = p * y0 * ev(A, beta) + c * ev(P, beta)
    R = rem([A, P], b)
    need(p * y0 * ev(R[0], beta) + c * ev(R[1], beta) == before != 0, 'Exact obligation at line 55')
    canonical = rem([QP([]), X ** M], b)
    scale = before / (c * beta ** M)
    need(all((R[j] == canonical[j] * Q(str(scale)) for j in range(2))), 'Exact obligation at line 58')
    D = lcm(*(F(str(z)).denominator for v in R for z in v.coeffs()))
    ints = [[int(F(str(z)) * D) for z in v.coeffs()] for v in R]
    g = reduce(gcd, ints[0] + ints[1])
    Ap, Pp = [[z // g for z in v] for v in ints]
    A, P = (QP(Ap), QP(Pp))
    residual = A * E - P
    need(all((residual[i] == 0 for i in range(M))), 'Exact obligation at line 65')
    d = max(A.degree(), P.degree())
    value = p * y0 * ev(A, beta) + c * ev(P, beta)
    Z = p ** d * value
    need(Z.denominator == 1 and int(Z) % q ** M == 0 and (Z != 0), 'Exact obligation at line 69')
    bill = p ** d * (p * y0 * sum((abs(a) * beta ** i for i, a in enumerate(Ap))) + c * sum((abs(a) * beta ** i for i, a in enumerate(Pp))))
    need(bill >= abs(Z) >= q ** M, 'Exact obligation at line 72')
    return dict(p=p, q=q, source=y0, M=M, pivots=[b[j][j].degree() for j in range(2)], degree=d, all_prime_denominator=D, content=g, primitive_A=Ap, primitive_P=Pp, equals_canonical_monomial_direction=True, original_value=str(before), primitive_value=str(value), Z=str(Z), bill=str(bill), log2_bill_over_conductor=log2(bill.numerator) - log2(bill.denominator) - M * log2(q))
