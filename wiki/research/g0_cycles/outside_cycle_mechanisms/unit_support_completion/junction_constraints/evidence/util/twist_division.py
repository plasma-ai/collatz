"""Exact row-content tests and modular certificates for nondivision of the calibration point by three and five. No rank or full generator claim."""

from fractions import Fraction as F
from math import gcd
import sympy as sy
from .hermite import residues
from .operations import check, add
from .pade_lattice import sqrt_interval, error_interval, log10_display


def contents():
    g, c = (7, 16)
    fs = (sqrt_interval(F(3 * g, 3 * g + 1)), sqrt_interval(F(c * g, c * g - 1)))
    out = []
    for m in range(9):
        scale = sy.Rational(4**m * (c + 3) ** (2 * m + 1)) * sy.Rational(3 * c) ** (
            1 - m
        )
        rows = [[p.eval(g) * scale for p in residues(m, c, ell)] for ell in range(3)]
        check(
            all((x.q == 1 for row in rows for x in row)), 'retained Hermite integrality'
        )
        rows = [list(map(int, row)) for row in rows]
        cc = [gcd(*(abs(v) for v in row)) for row in rows]
        normalized = [[v // h for v in row] for row, h in zip(rows, cc)]
        check(sy.Matrix(normalized).det() != 0, 'content-normalized independence')
        es = [error_interval(row, fs) for row in normalized]
        err_lo, err_hi = (max((z[0] for z in es)), max((z[1] for z in es)))
        height = max((F(abs(row[1]) + abs(row[2]), g) for row in normalized))
        out.append(
            {
                'm': m,
                'row_contents': cc,
                'log10_content_per_degree': [
                    log10_display(F(h)) / m if m else None for h in cc
                ],
                'product_above_quarter': height * err_lo > F(1, 4),
                'product_below_quarter': height * err_hi < F(1, 4),
                'log10_product_upper': log10_display(height * err_hi),
            }
        )
    return out


def square(q):
    q = F(q)
    if q < 0:
        return False
    from math import isqrt

    return (
        isqrt(q.numerator) ** 2 == q.numerator
        and isqrt(q.denominator) ** 2 == q.denominator
    )


def twist():
    A, B, C, D = (33, 22, 34, 21)
    H = C * D
    a, b = (A * H, B * H)
    P = (F(A * B * H), F(A * B * H * H))
    check(P[1] ** 2 == P[0] * (P[0] + b) * (P[0] - a), 'base cubic point')
    halves = []
    for T in (None, (F(0), F(0)), (F(-b), F(0)), (F(a), F(0))):
        Q = add(P, T, a, b)
        X = Q[0]
        guards = [square(X), square(X + b), square(X - a)]
        check(not all(guards), 'base modulo torsion is not twice a rational point')
        halves.append(
            {'torsion': str(T), 'translated_X': str(X), 'square_guards': guards}
        )
    x = sy.Symbol('x')
    a2, a4 = (b - a, -a * b)
    f = x**3 + a2 * x**2 + a4 * x
    psi3 = 3 * x**4 + 4 * a2 * x**3 + 6 * a4 * x * x - a4 * a4
    f4 = (
        x**6
        + 2 * a2 * x**5
        + 5 * a4 * x**4
        - 5 * a4 * a4 * x * x
        - 2 * a2 * a4 * a4 * x
        - a4**3
    )
    psi5 = 32 * f * f * f4 - psi3**3
    pol3 = sy.Poly((x - int(P[0])) * psi3**2 - 8 * f * f4, x)
    pol5 = sy.Poly(
        (x - int(P[0])) * psi5**2 - 8 * f * f4 * psi3 * (psi5 - 4 * f4 * f4), x
    )
    roots = {}
    for p, pol in ((3, pol3), (5, pol5)):
        check(pol.LC() == 1, 'division-target polynomial monic')
        modulus = 29 if p == 3 else 23
        co = [int(v) % modulus for v in pol.all_coeffs()]
        residues = []
        for u in range(modulus):
            v = 0
            for a_i in co:
                v = (v * u + a_i) % modulus
            residues.append(v)
        check(all((v != 0 for v in residues)), 'complete root-free modular certificate')
        roots[p] = {
            'degree': pol.degree(),
            'rational_roots': [],
            'root_free_modulus': modulus,
            'coefficients_modulo': co,
            'values_on_all_residues': residues,
        }
    # Derive both x-coordinate identities for a symbolic point (x,y), y^2=f.
    # Write each y-coordinate as y times a rational function of x; then every
    # operation is exact in Q(x), without choosing a numerical test point.
    derivative = sy.diff(f, x)
    x2 = sy.cancel(derivative**2 / (4 * f) - a2 - 2 * x)
    y2_coefficient = sy.cancel(-1 + derivative * (x - x2) / (2 * f))
    slope3_coefficient = sy.cancel((y2_coefficient - 1) / (x2 - x))
    x3_symbolic = sy.cancel(f * slope3_coefficient**2 - a2 - x2 - x)
    y3_coefficient = sy.cancel(-1 + slope3_coefficient * (x - x3_symbolic))
    check(
        sy.cancel(x3_symbolic - (x - 8 * f * f4 / psi3**2)) == 0,
        'symbolic triplication identity',
    )
    slope5_coefficient = sy.cancel(
        (y3_coefficient - y2_coefficient) / (x3_symbolic - x2)
    )
    x5_symbolic = sy.cancel(f * slope5_coefficient**2 - a2 - x3_symbolic - x2)
    check(
        sy.cancel(
            x5_symbolic - (x - 8 * f * f4 * psi3 * (psi5 - 4 * f4 * f4) / psi5**2)
        )
        == 0,
        'symbolic quintupling identity',
    )
    Q2 = add(P, P, a, b)
    Q3 = add(Q2, P, a, b)
    Q4 = add(Q2, Q2, a, b)
    Q5 = add(Q4, P, a, b)
    z = sy.Rational(P[0].numerator, P[0].denominator)
    x3 = z - (8 * f * f4 / psi3**2).subs(x, z)
    x5 = z - (8 * f * f4 * psi3 * (psi5 - 4 * f4 * f4) / psi5**2).subs(x, z)
    check(
        x3 == sy.Rational(Q3[0].numerator, Q3[0].denominator), 'triplication identity'
    )
    check(x5 == sy.Rational(Q5[0].numerator, Q5[0].denominator), 'quintupling identity')
    return {
        'delta': 11 * 34 * 21,
        'P': list(map(str, P)),
        'nondivision_by_two_mod_torsion': halves,
        'odd_division': roots,
        'rank_and_generators': 'not established',
        'primes_at_least_seven': 'not excluded',
    }
