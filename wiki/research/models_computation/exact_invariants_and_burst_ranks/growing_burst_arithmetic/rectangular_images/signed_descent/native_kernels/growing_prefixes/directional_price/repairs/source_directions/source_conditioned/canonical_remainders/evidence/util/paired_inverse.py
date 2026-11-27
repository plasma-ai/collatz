from util.common import need
"""Adjacent complementary inverses: exact gcd conductor and full primitive bill."""
from fractions import Fraction as F
from functools import reduce
from math import gcd, lcm, log2
import sympy as s
X, U = s.symbols('X U')

def inverse(p, c, y, word):
    ff = [p * y + c * word[0]] + [c * e for e in word[1:]]
    f0 = ff[0]
    rr = [F(1)]
    for n in range(1, len(word)):
        rr.append(-sum((ff[j] * rr[n - j] for j in range(1, n + 1))) / f0)
    D = lcm(*(r.denominator for r in rr))
    A = [int(D * r) for r in rr]
    return (A, D * f0, D)

def test(row):
    p, q, y, M = (row['p'], row['q'], row['source'], row['M'])
    c = p - q
    word = list(map(int, row['word']))
    A, T0, D0 = inverse(p, c, y, word)
    B, T1, D1 = inverse(p, c, -1 - y, [1 - e for e in word])
    G = gcd(T0, T1)
    need(G == q ** M, 'Exact obligation at line 28')
    u, v, g = map(int, s.gcdex(T0, T1))
    need(g == G and u * T0 + v * T1 == G, 'Exact obligation at line 30')
    AA = sum((a * X ** i for i, a in enumerate(A)))
    BB = sum((b * X ** i for i, b in enumerate(B)))
    Phi = s.Poly(s.expand((1 - X) * (u * AA * (p * y + c * U) + v * BB * (-p * (y + 1) - c * U) - G) + v * c * BB), X, U)
    content = reduce(gcd, map(int, Phi.coeffs()))
    need(content % 2 == 1, 'Exact obligation at line 35')
    Phi = s.Poly(Phi.as_expr() / content, X, U)
    E = sum((e * X ** i for i, e in enumerate(word)))
    need(s.rem(Phi.as_expr().subs(U, E), X ** M, X) == 0, 'Exact obligation at line 38')
    beta = s.Rational(q, p)
    u0 = -s.Rational(p * y, c)
    value = Phi.as_expr().subs({X: beta, U: u0})
    need(value == -s.Rational(c * G, p * content), 'Exact obligation at line 41')
    d = Phi.degree(X)
    Z = p ** d * c * value
    need(Z.q == 1 and Z != 0 and (int(Z) % q ** M == 0), 'Exact obligation at line 44')
    bill = p ** d * c * sum((abs(a) * beta ** i * abs(u0) ** j for (i, j), a in Phi.terms()))
    need(bill >= abs(Z) >= q ** M, 'Exact obligation at line 46')
    return dict(p=p, q=q, source=y, M=M, D0=D0, D1=D1, T0=T0, T1=T1, conductor=G, bezout=[u, v], primitive_content=content, degree=d, terms=[[list(ij), int(a)] for ij, a in Phi.terms()], primitive_value=str(value), Z=str(Z), bill=str(bill), log2_bill_over_conductor=log2(int(bill.p)) - log2(int(bill.q)) - M * log2(q))
