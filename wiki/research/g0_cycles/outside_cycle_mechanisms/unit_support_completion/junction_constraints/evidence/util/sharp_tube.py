"""Signed exact Pell tubes, dual scalar products, and verification of frozen finite weighted bases. No all-height separation is assumed."""

from fractions import Fraction as F
from math import isqrt, lcm
from pathlib import Path
import json
import sympy as sy
from .pade_lattice import sqrt_interval, error_interval, log10_display
from .operations import check


def dual_identity():
    alpha, beta, T = sy.symbols('alpha beta T', nonzero=True)
    primal = sy.Matrix([[0, 1, 0], [0, 0, 1], [T, T * alpha, T * beta]])
    dual = sy.Matrix([[-alpha, 1, 0], [-beta, 0, 1], [1 / T, 0, 0]])
    check(
        primal.T * dual == sy.eye(3) and primal.det() == T, 'exact primal-dual identity'
    )
    return {'primal': str(primal), 'dual': str(dual), 'determinant': 'T'}


def ghost_tests():
    g, C, A = (7, 22, 21)
    check(
        43 * 43 - 462 * 2 * 2 == 1 and isqrt(463) ** 2 != 463,
        '43+2sqrt(462) is the least integer-coefficient norm-one unit',
    )
    R = t = 1
    out = []
    for j in range(1, 18, 2):
        check(C * R * R - A * t * t == 1, 'literal outgoing Pell equation')
        if j > 1 and j % 3:
            a = (t * t).bit_length()
            a += a % 2
            c = 2**a
            D, B = (c * g - 1, c * g)
            alpha = sqrt_interval(F(A, C))
            beta = sqrt_interval(F(B, D))
            check(c > t * t and D % 3 == 0, 'dyadic admissible parameter choice')
            check(
                0 < F(R) - t * alpha[1] < F(R) - t * alpha[0] < F(1, g * t),
                'outgoing coordinate in the broad tube',
            )
            check(
                0 < t * (beta[0] - 1) < t * (beta[1] - 1) < F(1, g * t),
                'wrong incoming coordinate also in the broad tube',
            )
            check(
                B * t * t - D * t * t == t * t != 1, 'ghost fails actual incoming conic'
            )
            check(
                t * (beta[0] - 1) > (beta[1] - 1) / t,
                'sharp incoming tube rejects the ghost',
            )
            out.append(
                {
                    'g': g,
                    'c': c,
                    'a': a,
                    'j': j,
                    't': t,
                    'u': R,
                    'v': t,
                    'incoming_norm_value': t * t,
                }
            )
        R, t = (43 * R + 42 * t, 44 * R + 43 * t)
    return out


def sharpen_existing_witnesses():
    root = Path(__file__).resolve().parent.parent / 'assets'
    fixtures = json.loads((root / 'weighted_bases.json').read_text())
    out = []
    for fixture in fixtures:
        g, c, s, r = [fixture[key] for key in ('g', 'c', 's', 'r')]
        C, D = (3 * g**s + 1, c * g**r - 1)
        fs = (sqrt_interval(F(3 * g**s, C)), sqrt_interval(F(c * g**r, D)))
        delta1, delta2 = (F(g ** (s - 1), C), F(g ** (r - 1), D))
        kappa1_upper = delta1 / (2 * fs[0][0])
        kappa2_upper = delta2 / (1 + fs[1][0])
        check(
            kappa1_upper < F(1, g) and kappa2_upper < F(1, g),
            'both sharpen the inherited tube',
        )
        records = []
        base = sy.Matrix(fixture['base_rows'])
        check(base.det() != 0, 'base evaluated module independent')
        for record in fixture['results']:
            rows = record['rows']
            change = sy.Matrix(record['basis_change'])
            check(
                abs(change.det()) == 1 and change * base == sy.Matrix(rows),
                'frozen weighted basis is a unimodular change of the base',
            )
            check(sy.Matrix(rows).det() != 0, 'same three independent rows')
            emax = max((error_interval(row, fs)[1] for row in rows))
            Cmax = max(
                (
                    abs(row[1]) * kappa1_upper + abs(row[2]) * kappa2_upper
                    for row in rows
                )
            )
            rec = {
                'scale_exponent': record['scale_exponent'],
                'product_below_quarter': Cmax * emax < F(1, 4),
                'log10_product_upper': log10_display(Cmax * emax),
            }
            if rec['product_below_quarter']:
                lo, hi = (2 * Cmax, 1 / (2 * emax))
                rec.update(
                    {
                        'excluded_t_interval': [str(lo), str(hi)],
                        'log10_t_interval': [log10_display(lo), log10_display(hi)],
                    }
                )
            records.append(rec)
        out.append(
            {
                'g': g,
                'c': c,
                's': s,
                'r': r,
                'kappa_upper': [str(kappa1_upper), str(kappa2_upper)],
                'results': records,
            }
        )
    return out


def integral_control():
    A, B, C, D, t, R, S = (1, 11, 2, 10, 41, 29, 43)
    check(C * R * R - A * t * t == B * t * t - D * S * S == 1, 'known integral control')
    alpha = sqrt_interval(F(A, C))
    beta = sqrt_interval(F(B, D))
    k1, k2 = (F(1, C) / (2 * alpha[0]), F(1, D) / (1 + beta[0]))
    check(
        0 < F(R) - t * alpha[1] <= F(R) - t * alpha[0] < k1 / t,
        'positive sharp first error at integral control',
    )
    check(
        0 < t * beta[0] - S <= t * beta[1] - S < k2 / t,
        'negative sharp second error at integral control',
    )
    return {
        'A': A,
        'B': B,
        'C': C,
        'D': D,
        't': t,
        'R': R,
        'S': S,
        'scope': 'multiplier 1, incoming factor 11; outside native dyadic multiplier-3 family',
    }


def signed_tube_tests():
    results = []
    for g, c, s, r in ((7, 16, 1, 1), (7, 16, 3, 1), (11, 2, 1, 1)):
        A, B, C, D = (3 * g, c * g, 3 * g**s + 1, c * g**r - 1)
        Gs, Gr = (g ** ((s - 1) // 2), g ** ((r - 1) // 2))
        step, checks, hits = (lcm(Gs, Gr), 0, [])
        for t in range(step, 5001, 2 * step):
            rr, ss = (isqrt(A * t * t // C), isqrt(B * t * t // D))
            for R in range(max(1, rr - 1), rr + 3):
                for S in range(max(1, ss - 1), ss + 3):
                    n1, n2 = (C * R * R - A * t * t, B * t * t - D * S * S)
                    first = (
                        n1 > 0 and 4 * A * C * t * t * R * R < (2 * A * t * t + 1) ** 2
                    )
                    rhs = t * Gr * S - Gr * Gr
                    second = (
                        n2 > 0
                        and rhs >= 0
                        and (B * Gr * Gr * (t * t - Gr * Gr) ** 2 <= D * rhs * rhs)
                    )
                    check(
                        first == (n1 == 1),
                        'first signed tube forces exact integer defect',
                    )
                    check(
                        second == (n2 == 1),
                        'second signed tube forces exact integer defect',
                    )
                    if first and second:
                        hits.append((t, R, S))
                    checks += 1
        results.append(
            {
                'g': g,
                'c': c,
                's': s,
                'r': r,
                'checks': checks,
                'bounded_t_max': 5000,
                'hits': hits,
                'scope': 'finite first test of proved tube equivalence, not classification',
            }
        )
    return results
