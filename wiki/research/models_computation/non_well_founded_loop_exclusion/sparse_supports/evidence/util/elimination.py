"""Check exact logarithmic elimination on six fixed sparse carry tuples."""

from __future__ import annotations

import sympy as s

from tools import Checker

CASES = (
    (75, 77, 145, 273, 289),
    (75, 293, 203, 345, 293),
    (75, 293, 219, 345, 293),
    (83, 269, 211, 345, 301),
    (83, 301, 211, 345, 301),
    (83, 301, 219, 345, 301),
)


def eliminate(supports: tuple[int, ...], check: Checker) -> dict:
    """Parametrize every positive solution of the binomial subset, then substitute."""
    variables, matrices = [], []
    for mask, name in zip(supports, 'FTABC', strict=True):
        entries = []
        for k in range(9):
            if mask & (1 << k):
                variable = s.Symbol(f'{name}{k // 3}{k % 3}', positive=True)
                variables.append(variable)
                entries.append(variable)
            else:
                entries.append(s.Integer(0))
        matrices.append(s.Matrix(3, 3, entries))
    f, t, a, b, c = matrices
    polynomials = {
        s.expand(p)
        for matrix in (
            a * f - f * a,
            b * f - t * a,
            c * f - f * b,
            a * t - t * b,
            b * t - f * c,
            c * t - t * c,
        )
        for p in matrix
        if p != 0
    }
    rows, remaining, binomials = [], [], []
    for polynomial in sorted(polynomials, key=str):
        terms = s.Poly(polynomial, *variables).terms()
        if len(terms) == 2 and {v for _, v in terms} == {s.Integer(-1), s.Integer(1)}:
            positive = next(m for m, coeff in terms if coeff == 1)
            negative = next(m for m, coeff in terms if coeff == -1)
            rows.append([x - y for x, y in zip(positive, negative, strict=True)])
            binomials.append(polynomial)
        else:
            remaining.append(polynomial)
    exponent_matrix = s.Matrix(rows) if rows else s.zeros(0, len(variables))
    kernel = exponent_matrix.nullspace()
    denominator = s.ilcm(1, *[q.q for column in kernel for q in column])
    basis = s.Matrix.hstack(*kernel) * denominator
    check.check(
        f'full rational kernel {supports}',
        basis.rank() + exponent_matrix.rank() == len(variables),
    )
    check.check(
        f'exponent equations {supports}',
        exponent_matrix * basis == s.zeros(len(rows), len(kernel)),
    )
    parameters = s.symbols(f'x0:{len(kernel)}', positive=True)
    substitutions = {
        variable: s.prod(x ** basis[i, j] for j, x in enumerate(parameters))
        for i, variable in enumerate(variables)
    }
    check.check(
        f'binomial substitution {supports}',
        all(s.cancel(p.subs(substitutions, simultaneous=True)) == 0 for p in binomials),
    )
    residuals = sorted(
        {s.factor(p.subs(substitutions, simultaneous=True)) for p in remaining},
        key=str,
    )
    monomials = []
    for p in residuals:
        numerator, _ = s.fraction(s.cancel(p))
        if numerator != 0 and len(s.Poly(numerator, *parameters).terms()) == 1:
            monomials.append(str(p))
    return {
        'supports': supports,
        'variables': len(variables),
        'binomial_equations': len(rows),
        'free_positive_parameters': len(kernel),
        'parameterization': {str(v): str(x) for v, x in substitutions.items()},
        'remaining_equations': [str(p) for p in residuals],
        'nonzero_monomial_residuals': monomials,
    }


def verify(check: Checker) -> list[dict]:
    """Verify the retained reductions; unresolved residual systems stay unresolved."""
    results = [eliminate(case, check) for case in CASES]
    check.check(
        'kernel dimensions',
        [r['free_positive_parameters'] for r in results] == [5, 9, 12, 11, 16, 17],
    )
    check.check(
        'first family has no residual carries', not results[0]['remaining_equations']
    )
    check.check(
        'first impossible carry support', bool(results[1]['nonzero_monomial_residuals'])
    )
    check.check(
        'second impossible carry support',
        bool(results[5]['nonzero_monomial_residuals']),
    )
    for index in (2, 3, 4):
        check.check(
            f'unresolved polynomial system {index}',
            bool(results[index]['remaining_equations'])
            and not results[index]['nonzero_monomial_residuals'],
        )
    print(
        'elimination scope: six supports; two contradictory and three unresolved residual systems',
        flush=True,
    )
    return results
