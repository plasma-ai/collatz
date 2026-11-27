"""Exact finite Padé systems; no asymptotic inference."""
from fractions import Fraction as F
from math import gcd,lcm
from flint import fmpq_mat
from .guard import require
def pade(gs, D):

    def coeff(n):
        return gs[n] if 0 <= n < len(gs) else 0
    mat = fmpq_mat([[coeff(n - j) for j in range(1, D + 1)] for n in range(D, 2 * D)])
    rhs = fmpq_mat([[-coeff(n)] for n in range(D, 2 * D)])
    sol = mat.solve(rhs, algorithm='dixon')
    Q = [F(1)] + [F(str(sol[i, 0])) for i in range(D)]
    R = [sum((Q[j] * coeff(n - j) for j in range(min(n, D) + 1))) for n in range(D)]
    for n in range(D, 2 * D):
        require(sum((Q[j] * coeff(n - j) for j in range(D + 1))) == 0, 'sum((Q[j] * coeff(n - j) for j in range(D + 1))) == 0')
    den = lcm(*(x.denominator for x in Q + R))
    Qi, Ri = ([int(den * x) for x in Q], [int(den * x) for x in R])
    g = gcd(*Qi, *Ri)
    Qi, Ri = ([x // g for x in Qi], [x // g for x in Ri])
    return (Qi, Ri)

def polyval(cs, x):
    y = F(0)
    for c in reversed(cs):
        y = y * x + c
    return y
