"""Recompute the full saturated polynomial coefficient modules through degree eight. Every Smith and LLL basis change is checked exactly; no optimal weighted basis is asserted."""

from fractions import Fraction as F
from math import comb, lcm
import sympy as sy
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp
from .hermite import half_binom
from .operations import check
from .pade_lattice import sqrt_interval, error_interval, log10_display

G = sy.Symbol('g')


def residues(m, offsets, ell):
    out = []
    for i in range(3):
        j, k = [n for n in range(3) if n != i]
        pol = 0
        for b in range(m + 1):
            for h in range(m - b + 1):
                e = m - b - h
                v = (
                    half_binom(F(m + ell) - F(1, 2), b)
                    * (-1) ** (h + e)
                    * comb(m + h, h)
                    * comb(m + e, e)
                    / (offsets[i] - offsets[j]) ** (m + 1 + h)
                    / (offsets[i] - offsets[k]) ** (m + 1 + e)
                )
                u = sy.Rational(offsets[i].numerator, offsets[i].denominator)
                pol += sy.Rational(v.numerator, v.denominator) * (G + u) ** (
                    m + ell - b
                )
        out.append(sy.Poly(pol, G))
    return out


def form_statistics(rows, g, roots):
    eps = [error_interval(row, roots) for row in rows]
    heights = [F(abs(row[1]) + abs(row[2]), g) for row in rows]
    upper = max((z[1] for z in eps)) * max(heights)
    lower = max((z[0] for z in eps)) * max(heights)
    return {
        'log10_product_upper': log10_display(upper),
        'product_below_quarter': upper < F(1, 4),
        'product_above_quarter': lower > F(1, 4),
        'a_single_row_bound_already_fails': any(
            (h * e[0] > F(1, 4) for h, e in zip(heights, eps))
        ),
    }


def test(s, r):
    g, c = (7, 16)
    offsets = (F(0), F(1, 3 * g ** (s - 1)), F(-1, c * g ** (r - 1)))
    roots = (
        sqrt_interval(F(g) / (g + offsets[1])),
        sqrt_interval(F(g) / (g + offsets[2])),
    )
    output = []
    for m in range(9):
        ps = [residues(m, offsets, ell) for ell in range(3)]
        N = m + 3
        raw = sy.Matrix([[p.nth(k) for p in row for k in range(N)] for row in ps])
        scale = lcm(*(int(v.q) for v in raw))
        original = raw * scale
        check(
            all((v.q == 1 for v in original)),
            'coefficient integrality before saturation',
        )
        matrix = DomainMatrix.from_Matrix(original).convert_to(sy.ZZ).to_dense()
        diagonal, left, right = smith_normal_decomp(matrix)
        check(diagonal == left * matrix * right, 'exact Smith decomposition')
        dm, lm, rm = (diagonal.to_Matrix(), left.to_Matrix(), right.to_Matrix())
        check(abs(lm.det()) == abs(rm.det()) == 1, 'Smith basis changes unimodular')
        dd = [dm[i, i] for i in range(3)]
        check(all((d != 0 for d in dd)), 'three polynomial rows independent')
        change = sy.diag(*(1 / d for d in dd)) * lm
        saturated = change * original
        check(all((v.q == 1 for v in saturated)), 'saturated polynomial basis integral')
        check(
            saturated * rm == sy.eye(3).row_join(sy.zeros(3, 3 * N - 3)),
            'basis spans the full saturated coefficient module',
        )
        reduced, unimodular = saturated.lll_transform()
        check(
            unimodular * saturated == reduced and abs(unimodular.det()) == 1,
            'LLL basis keeps exactly the saturated module',
        )
        final_change = unimodular * change
        eval_matrix = sy.zeros(3 * N, 3)
        for i in range(3):
            for k in range(N):
                eval_matrix[i * N + k, i] = g**k
        rows = reduced * eval_matrix
        check(rows.det() != 0, 'evaluated independent forms')
        ints = [list(map(int, rows.row(i))) for i in range(3)]
        out = {
            'm': m,
            'integer_scale': str(scale),
            'smith_factors': list(map(str, dd)),
            'basis_change_from_scaled_residues': [
                [str(v) for v in final_change.row(i)] for i in range(3)
            ],
            'evaluated_rows': ints,
            'evaluated_determinant': str(rows.det()),
            'error_and_height': form_statistics(ints, g, roots),
        }
        output.append(out)
    return {'g': g, 'c': c, 's': s, 'r': r, 'records': output}
