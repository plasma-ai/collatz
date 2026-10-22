#!/usr/bin/env python3
"""Check carry descent and the real/integer lifting distinction at r=613.

The exact input and its eligibility verifier are the unchanged sibling
restricted_minima archive. That verifier loads the primitive_order_basis
helper. This driver additionally checks carry-factor cancellation and descent,
and proposes dyadic inverse matrices with numpy before verifying their
residuals entirely with integers. The spectral claims use only these exact
residual bounds, never a floating eigenvalue.

Default and --quick have the same finite coverage. Expected runtime is a few
seconds. Dependencies: repository tools, numpy and python-flint, one thread.
All paths are script-relative. No files are written and no asymptotic claim
is tested. From the repository root: uv run --no-sync python <this file>.
"""

from __future__ import annotations

import importlib.util
import json
import os
from pathlib import Path
from types import ModuleType
from typing import Any

from flint import ctx, fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
HERE = Path(__file__).resolve().parent
ARCHIVE = HERE.parents[1] / 'restricted_minima/evidence'


def require(condition: bool, message: str) -> None:
    """Keep each obligation active under python -O."""
    if not condition:
        raise ArithmeticError(message)


def load_archive() -> ModuleType:
    """Load the unchanged verifier whose finite conclusion is consumed."""
    spec = importlib.util.spec_from_file_location(
        'qualifying_integral_quotient', ARCHIVE / 'main.py',
    )
    if spec is None or spec.loader is None:
        raise ArithmeticError('qualifying archive verifier is unavailable')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def height(poly: fmpz_poly) -> int:
    """Return the integer coefficient sup norm."""
    return max((abs(int(value)) for value in poly.coeffs()), default=0)


def matrix_norm(matrix: fmpz_mat) -> int:
    """Return the exact maximum absolute row sum."""
    return max(
        sum(abs(int(matrix[i, j])) for j in range(matrix.ncols()))
        for i in range(matrix.nrows())
    )


def inverse_residual(gram: fmpz_mat, candidate: fmpz_mat, scale: int) -> int:
    """Compute ||gram*candidate-scale*I||_infinity exactly."""
    residual = gram * candidate
    for j in range(gram.nrows()):
        residual[j, j] -= scale
    return matrix_norm(residual)


def spectral_certificate(rows: list[list[int]], bound: int) -> None:
    """Propose a rational inverse and certify the inverse norm with integers."""
    for variable in (
        'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS',
        'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS',
    ):
        os.environ[variable] = '1'
    import numpy as np

    matrix = fmpz_mat(rows)
    gram = matrix * matrix.transpose()
    scale = 2**40
    inverse = np.linalg.inv(np.array(gram.tolist(), dtype=np.float64))
    require(bool(np.isfinite(inverse).all()), 'inverse proposal is not finite')
    # Python integers avoid an implicit int64 size restriction on the proposal.
    candidate = fmpz_mat([
        [round(float(value) * scale) for value in row]
        for row in inverse
    ])
    error = inverse_residual(gram, candidate, scale)
    norm = matrix_norm(candidate)
    require(16 * error < scale, 'exact inverse residual is not below 1/16')
    require(norm < bound * (scale - error), 'exact inverse norm bound failed')

    corrupted = fmpz_mat(candidate)
    corrupted[0, 0] += scale
    require(
        inverse_residual(gram, corrupted, scale) >= scale,
        'changed inverse certificate was accepted',
    )


def evaluate_zero(coefficients: list[int]) -> bool:
    """Evaluate at 128/243 by homogeneous integer Horner arithmetic."""
    numerator, denominator = 0, 1
    for value in reversed(coefficients):
        numerator = 128 * numerator + 243 * value * denominator
        denominator *= 243
    return numerator == 0


def carry_checks(record: dict[str, Any], checker: Checker) -> None:
    """Check the stated dense relation, its telescope and both descents."""
    a = record['a']
    r = record['eligibility']['r']
    x, series = fmpz_poly([0, 1]), fmpz_poly(a)
    g = (1 - x**302) * fmpz_poly([int(j % 2 == 0) for j in range(313)])
    coefficients = [int(value) for value in g.coeffs()]
    require(g.degree() == 614 and height(g) == 1, 'G degree and height')
    require(coefficients[::-1] == [-value for value in coefficients],
            'G anti-reciprocity')
    require(sum(map(abs, coefficients)) == 302 and g(1) == 0,
            'G weight and coordinate sum')
    g_product = g * series
    require(
        all(g_product[j] == 0 for j in range(2 * r, 3 * r + 1)),
        'the descended extended order window does not vanish',
    )
    for u, v in ((128, 243), (243, 128)):
        factor = u * x - v
        q = factor * g
        product = q * series
        quotient, remainder = divmod(q, factor)
        require(quotient == g and remainder.is_zero(), 'exact integral descent')
        require(q.content() == 1 and height(q) == 243, 'primitive carry multiple')
        require(q.degree() == 615 and q(1) == 0, 'carry degree and nonescape')
        require(115 * height(g) <= height(q), 'carry height decrease')
        require(2 * r * height(q) < 115 * 243**r, 'descent height hypothesis')
        require(all(product[j] == 0 for j in range(2 * r + 1, 3 * r + 1)),
                'carry multiple is not in the original integer kernel')
    checker.check('both primitive carry multiples descend in the same window', True)

    q = (128 * x - 243) * g
    qcoefficients = [int(value) for value in q.coeffs()]
    require(sum(map(abs, qcoefficients)) == 112042, 'dense carry weight')
    require(
        all(sum(coefficients[k] * a[1 + m + k] for k in range(len(coefficients))) == 0
            for m in range(1225)),
        'retained G forward run',
    )
    require(
        all(sum(qcoefficients[k] * a[1 + m + k] for k in range(len(qcoefficients))) == 0
            for m in range(1224)),
        'retained Q forward run',
    )

    def letter(index: int) -> int:
        return a[index] if index < len(a) else 1

    d = [
        sum(coefficients[k] * letter(1 + m + k) for k in range(len(coefficients)))
        for m in range(len(a) + 2)
    ]
    c = [
        sum(qcoefficients[k] * letter(1 + m + k) for k in range(len(qcoefficients)))
        for m in range(len(d) - 1)
    ]
    require(c == [128 * d[m + 1] - 243 * d[m] for m in range(len(c))],
            'coefficient telescope')
    require(d[0] == 0 and d[-1] == 0, 'telescope endpoints')
    first_d = next(j for j, value in enumerate(d) if value)
    first_c = next(j for j, value in enumerate(c) if value)
    require((first_d, d[first_d]) == (1227, -2), 'first G discrepancy')
    require((first_c, c[first_c]) == (1226, -256), 'first Q discrepancy')
    require(evaluate_zero(c), 'exact zero tail value')
    corrupted = c.copy()
    corrupted[first_c] += 1
    require(not evaluate_zero(corrupted), 'changed discrepancy was accepted')
    checker.check('dense relation, first discrepancy and exact cancellation', True)


def main() -> int:
    """Replay all consumed finite obligations and propagate failures."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        record = json.loads((ARCHIVE / 'assets/interleaved.json').read_text())
        load_archive().verify(record, checker)
        carry_checks(record, checker)
        r, a = record['eligibility']['r'], record['a']
        rows = [
            [a[2 * r + 1 + i - k] for k in range(2 * r + 1)]
            for i in range(r)
        ]
        spectral_certificate(rows, 40000)
        checker.check('exact Gram inverse bound gives sigma_min(M)>1/200', True)
        spectral_certificate([*rows, [1] * (2 * r + 1)], 2**30)
        checker.check('exact augmented bound gives sigma_min(A)>2^(-15)', True)
        generator = record['quotient']['R']
        total = sum(generator)
        require(total != 0 and max(map(abs, generator)) < 700 * abs(total),
                'rational sum-one height comparison')
        checker.check('rational sum-one vector has height below 700', True)
    except Exception as error:
        checker.check('carry and lifting replay', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
