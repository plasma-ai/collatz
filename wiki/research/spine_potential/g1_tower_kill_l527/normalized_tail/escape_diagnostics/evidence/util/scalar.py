"""Repair test: unequal Pade degrees and both q-shift directions."""
import json
from math import gcd, lcm
from time import monotonic
from flint import fmpq, fmpq_mat
from util.common import C

def evaluate(poly, x):
    result = fmpq(0)
    for c in reversed(poly):
        result = result * x + c
    return result

def pade(l, n, A):
    q = fmpq(A, 2)
    cs = {j: q ** (-C.phi(j)) for j in range(l + n + 2)}
    matrix = fmpq_mat([[cs.get(l + 1 + j - i, 0) for i in range(1, n + 1)] for j in range(n)])
    if not matrix.det():
        return None
    solution = matrix.solve(fmpq_mat([[-cs[l + 1 + j]] for j in range(n)]))
    Q = [fmpq(1)] + [solution[i, 0] for i in range(n)]
    P = [sum((Q[i] * cs[k - i] for i in range(min(k, n) + 1))) for k in range(l + 1)]
    if any((sum((Q[i] * cs.get(k - i, 0) for i in range(n + 1))) for k in range(l + 1, l + n + 1))):
        raise ArithmeticError('bad unequal-degree Pade cancellation')
    return (P, Q)

def shift(q, z, m):
    a, b, x = (fmpq(1), fmpq(0), z)
    for k in range(m):
        a, b = (a * x ** 3, 1 + x + x * x + x ** 3 * b)
        x *= q
    return (a, b)

def form(l, n, m, A, P, Q):
    q, z = (fmpq(A, 2), fmpq(4, A))
    w = z * q ** (-m)
    if m >= 0:
        a, b = shift(q, w, m)
        coefficient = -A * evaluate(Q, w)
        constant = -evaluate(Q, w) * b - a * evaluate(P, w)
    else:
        a, b = shift(q, z, -m)
        coefficient = -A * evaluate(Q, w) * a
        constant = evaluate(Q, w) * b - evaluate(P, w)
    den = lcm(int(coefficient.denominator), int(constant.denominator))
    integers = [int(constant * den), int(coefficient * den)]
    content = gcd(*integers)
    if not content:
        return dict(l=l, n=n, m=m, A=A, zero_form=True)
    integers = [x // content for x in integers]
    H = sum((abs(x) for x in integers)).bit_length()
    precision = max(2048, 4 * H + 1000)
    value = (integers[0] + integers[1] * C.seed(precision, A)) % (1 << precision)
    V = precision if not value else C.v2(value)
    return dict(l=l, n=n, m=m, A=A, H=H, V=V, margin=V - H, nonzero=value != 0, root_positive=integers[0] * integers[1] < 0)
