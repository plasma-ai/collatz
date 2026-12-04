"""Exact divided-difference construction and determinant first tests."""
from fractions import Fraction as F
from math import comb, lcm, gcd
import sympy as sy
from .operations import pade, check
G = sy.Symbol('g')

def half_binom(top, k):
    v = F(1)
    for j in range(k):
        v *= (top - j) / (j + 1)
    return v

def residues(m, c, shift=0):
    u = [F(0), F(1, 3), F(-1, c)]
    out = []
    for i in range(3):
        j, l = [h for h in range(3) if h != i]
        polynomial = 0
        for k in range(m + 1):
            for h in range(m - k + 1):
                ell = m - k - h
                v = half_binom(F(m + shift) - F(1, 2), k) * (-1) ** (h + ell) * comb(m + h, h) * comb(m + ell, ell) / (u[i] - u[j]) ** (m + 1 + h) / (u[i] - u[l]) ** (m + 1 + ell)
                polynomial += sy.Rational(v.numerator, v.denominator) * (G + sy.Rational(u[i].numerator, u[i].denominator)) ** (m + shift - k)
        out.append(sy.Poly(polynomial, G))
    return out

def integer_normalization(ps):
    scale = lcm(*(int(v.q) for p in ps for v in p.all_coeffs()))
    rows = [[int(scale * p.nth(k)) for k in range(p.degree() + 1)] for p in ps]
    common = gcd(*(abs(v) for p in rows for v in p))
    rows = [[v // common for v in p] for p in rows]
    if rows[1][0] < 0:
        rows = [[-v for v in p] for p in rows]
    return rows

def run():
    out = []
    for c in (2, 4, 16):
        rows = []
        for m in range(7):
            ps = residues(m, c)
            delta = 4 ** m * (c + 3) ** (2 * m + 1)
            check(all((v.q == 1 for p in ps for v in (p * delta).all_coeffs())), 'coarse integral scaling')
            normalized = integer_normalization(ps)
            expected, _ = pade(m, c)
            expected = [list(reversed(p)) for p in expected]
            if normalized != expected:
                normalized = [[-v for v in p] for p in normalized]
            check(normalized == expected, 'independent residue and nullspace constructions agree')
            rows.append([p.as_expr() for p in ps])
            shifted = [residues(m, c, shift) for shift in range(3)]
            integral_scale = sy.Rational(4 ** m * (c + 3) ** (2 * m + 1), 1) * sy.Rational(3 * c) ** (1 - m)
            check(all((v.q == 1 for row in shifted for p in row for v in (p * integral_scale).all_coeffs())), 'all shifted forms have integral polynomial coefficients')
            for g in (5, 11, 100000):
                Q = 20 * (c + 3) ** 3 * (g + 1)
                coefficient_bound = 27 * c * c * (c + 3) * (g + 1) ** 2 * Q ** m
                for row in shifted:
                    check(all((abs(p.eval(g) * integral_scale) <= coefficient_bound for p in row)), 'coefficient bound on the finite test domain')
            determinant = sy.factor(sy.Matrix([[p.as_expr() for p in row] for row in shifted]).det())
            out.append({'c': c, 'degree': m, 'shifted_determinant': str(determinant)})
        for m in range(5):
            det = sy.factor(sy.Matrix(rows[m:m + 3]).det())
            out.append({'c': c, 'degree': m, 'consecutive_determinant': str(det)})
    g = 100000
    Q = 2500 * (g + 1)
    E = F(3, 50) * (F(g) - F(1, 2)) ** 2
    check(E > 2 * Q and Q < g * g and (2 ** 100 > 10 ** 30) and (960 < g), 'large-core starting inequalities')
    g = 3145727
    baseline = [sum((p.eval(g) for p in residues(0, 2, ell))) * 30 for ell in range(3)]
    check(baseline == [0, 0, 30], 'fundamental baseline is not excluded')
    out.append({'fundamental_baseline': {'g': g, 'm': 0, 'forms': list(map(int, baseline))}})
    g, c = (7, 16)
    E = F(3 * c, 4 * (c + 3) ** 2) * (F(g) - F(1, c)) ** 2
    Q = 20 * (c + 3) ** 3 * (g + 1)
    check(E < Q, 'small-core large-exponent size comparison fails')
    out.append({'uncovered_parameters': {'g': g, 'c': c, 'E': str(E), 'Q': Q}})
    return out
