"""Full polynomial common content of the small local systems."""
from itertools import permutations
from math import comb
import sympy as sp
x = sp.Symbol('x')

def det_monomials(exponents, replace=None):
    n = len(exponents)
    terms = {}
    for p in permutations(range(n)):
        inv = sum((p[i] > p[j] for i in range(n) for j in range(i + 1, n)))
        exponent = sum((exponents[i][p[i]] for i in range(n) if p[i] != replace))
        sign = (-1) ** (inv + (replace is not None))
        terms[exponent] = terms.get(exponent, 0) + sign
    return sp.Poly.from_dict({(k,): v for k, v in terms.items() if v}, x, domain=sp.ZZ)


def q1_order(poly):
    if poly.is_zero:
        return None
    values = {m[0]: int(c) for m, c in poly.terms()}
    for j in range(int(poly.degree()) + 1):
        if sum((c * comb(i, j) for i, c in values.items() if i >= j)):
            return j
    raise AssertionError


def example(bits, m, n):
    C = [0]
    for bit in bits:
        C.append(C[-1] + bit)
    e = [[k * (n - i) + k + C[m + i - k] - C[m + i] for k in range(1, n + 1)] for i in range(1, n + 1)]
    D = det_monomials(e)
    if D.is_zero:
        return {'n': n, 'singular': True}
    polys = [D]
    for k in range(1, n + 1):
        cofactor = det_monomials(e, k - 1)
        polys.append(cofactor * sp.Poly(x ** (n * k - k * (k - 1) // 2), x))
    common = polys[0]
    for p in polys[1:]:
        common = sp.gcd(common, p)
    reduced = [p.exquo(common) for p in polys]
    return {'n': n, 'determinant_degree': int(D.degree()), 'common_degree': int(common.degree()), 'primitive_vector_degree': max((int(p.degree()) for p in reduced if not p.is_zero)), 'determinant_q1_order': q1_order(D), 'common_q1_order': q1_order(common)}
