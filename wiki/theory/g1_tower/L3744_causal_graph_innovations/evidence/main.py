"""Exact causal block, terminal-completion and terminal-counterexample checks.

Default and --quick agree. Uses SymPy, the standard library and tools;
writes nothing. All listed cuts and exact Euler systems are checked.
"""

from __future__ import annotations

from fractions import Fraction as F

import sympy as sp

from tools import Checker, evidence_parser


def orbit(n: int, count: int, a: int = 3, toll: int = 1) -> list[int]:
    """Generate the literal shortcut prefix without replacing its source."""
    result = []
    for _ in range(count):
        result.append(n)
        n = n // 2 if n % 2 == 0 else (a * n + toll) // 2
    return result


def lower(coefficients: list[sp.Expr | int], size: int) -> sp.MatrixBase:
    """Build causal Toeplitz convolution from the original coefficient list."""
    return sp.Matrix(size, size, lambda i, j: coefficients[i - j] if i >= j else 0)


def simplified(matrix: sp.MatrixBase) -> sp.MatrixBase:
    """Canonicalize exact symbolic entries for equality comparisons."""
    return matrix.applyfunc(sp.simplify)


def minimizer(matrix: sp.MatrixBase) -> tuple[sp.Expr, sp.MatrixBase, sp.MatrixBase]:
    """Solve the constrained minimum directly from a positive Gram matrix."""
    inverse = simplified(matrix.inv())
    tau = sp.simplify(1 / inverse[0, 0])
    vector = simplified(tau * inverse[:, 0])
    covariance = simplified(inverse - vector * vector.H / tau)
    return tau, vector, covariance


def convolve(left: list[F], right: list[F]) -> list[F]:
    """Retain every rational coefficient of the complete product."""
    result = [F(0)] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] += x * y
    return result


def main() -> int:
    """Check all fixed witnesses and return the shared evidence exit code."""
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)

    def check(name: str, condition: object) -> None:
        checker.check(name, bool(condition))
        if not condition:
            raise ValueError(name)

    # Direct inverses are independent of the block and terminal update paths.
    cases = [
        (3, 3, 1, 2, 3, 2),
        (9, 3, 1, 3, 4, 2),
        (5, 3, -1, 2, 4, 2),
        (13, 5, 1, 3, 6, 2),
        (9785245695, 3, 1, 16, 2, 2),
        (3, 3, 1, 2, 3, 4),
    ]
    for n, a, toll, k, r, order in cases:
        tag = f'source {n}, map {a},{toll}, cut {k}+{r}, order {order}'
        xs = orbit(n, k + r, a, toll)
        root = sp.Integer(-1) if order == 2 else sp.I
        coefficients = [root ** (x % order) for x in xs]
        old = lower(coefficients, k)
        tau, g, cov = minimizer(sp.eye(k) + old.H * old)
        C = sp.Matrix(r, k, lambda i, j, cs=coefficients, offset=k: cs[offset + i - j])
        D = lower(coefficients, r)
        Y = C * g
        gamma = sp.eye(r) + D * D.H + C * cov * C.H
        beta = simplified(gamma.inv() * Y)
        joined = simplified((g - cov * C.H * beta).col_join(-D.H * beta))
        joined_cost = sp.simplify(tau + (Y.H * beta)[0])
        size = k + r
        new = lower(coefficients, size)
        direct_cost, direct_g, direct_cov = minimizer(sp.eye(size) + new.H * new)
        check(tag + ' block minimizer', joined == direct_g)
        check(tag + ' block cost', joined_cost == direct_cost)
        check(tag + ' monotonicity', direct_cost >= tau)
        check(tag + ' normalization', joined[0] == 1)
        check(tag + ' covariance first row', direct_cov[0, :] == sp.zeros(1, size))

        full = sp.Matrix(
            2 * size - 1,
            size,
            lambda i, j, cs=coefficients, count=size: (
                cs[i - j] if 0 <= i - j < count else 0
            ),
        )
        tail = full[size:, :]
        Y_tail = tail * direct_g
        beta_tail = simplified(
            (sp.eye(size - 1) + tail * direct_cov * tail.H).inv() * Y_tail
        )
        completed = simplified(direct_g - direct_cov * tail.H * beta_tail)
        completed_cost = sp.simplify(direct_cost + (Y_tail.H * beta_tail)[0])
        exact_cost, exact_g, _ = minimizer(sp.eye(size) + full.H * full)
        check(tag + ' complete minimizer', completed == exact_g)
        check(tag + ' complete cost', completed_cost == exact_cost)
        product = simplified(full * joined)
        energy = sp.simplify((joined.H * joined)[0] + (product.H * product)[0])
        tail_energy = sp.simplify((product[size:, :].H * product[size:, :])[0])
        check(tag + ' every terminal row', energy == direct_cost + tail_energy)
        if (n, k, r, order) == (3, 2, 3, 2):
            check(tag + ' fixed causal value', direct_cost == sp.Rational(229, 58))
            check(tag + ' fixed uncompleted energy', energy == sp.Rational(5105, 841))

    # Independent rational tridiagonal Euler solve, then full convolution.
    for p in (3, 4, 8, 16, 32, 64):
        diag = [F(3)] * (p - 1) + [F(2)]
        rhs = [F(0)] * p
        rhs[0], rhs[-1] = F(1), F(2)
        for i in range(1, p):
            diag[i] -= 1 / diag[i - 1]
            rhs[i] += rhs[i - 1] / diag[i - 1]
        y = [F(0)] * (p + 1)
        y[0], y[p] = F(1), rhs[-1] / diag[-1]
        for i in range(p - 1, 0, -1):
            y[i] = (rhs[i - 1] + y[i + 1]) / diag[i - 1]
        h = [y[0]] + [y[i] - y[i - 1] for i in range(1, p + 1)]
        coefficients = [F(1)] * p + [F(-1)]
        product = convolve(h, coefficients)
        tau = sum(x * x for x in h) + sum(x * x for x in product[: p + 1])
        tail = sum(x * x for x in product[p + 1 :])
        tag = f'terminal family p={p}'
        check(tag + ' positivity', all(x > 0 for x in y) and y[-1] > 1)
        check(tag + ' bounded causal cost', tau <= 7)
        check(tag + ' terminal lower bound', tail >= F((p - 2) ** 2, p - 1))
        check(
            tag + ' constrained stationarity',
            all(
                h[j] + sum(product[t] * coefficients[t - j] for t in range(j, p + 1))
                == 0
                for j in range(1, p + 1)
            ),
        )
        check(
            tag + ' terminal identities',
            all(product[p + k] == y[p] + y[k] - y[k + 1] for k in range(1, p)),
        )
        check(
            tag + ' telescoping sum',
            sum(product[p + 1 : 2 * p]) == (p - 2) * y[p] + y[1],
        )
        repaired = convolve([F(1), F(-1)], coefficients)
        check(tag + ' paid repair', 2 + sum(x * x for x in repaired) == 8)

    # Full graph polynomials at periodic positive signed and quinary controls.
    for n, a, toll, period in ((1, 3, -1, 1), (5, 3, -1, 3), (13, 5, 1, 7)):
        xs = orbit(n, 2 * period, a, toll)
        check(f'control {n},{a},{toll} period', xs[:period] == xs[period:])
        for cut in (period, 2 * period, 64):
            prefix = orbit(n, cut, a, toll)
            product = {}
            for t, x in enumerate(prefix):
                for shift, value in ((0, 1), (period, -1)):
                    key = (t + shift, x)
                    product[key] = product.get(key, 0) + value
            check(
                f'control {n},{a},{toll} complete cut {cut}',
                2 + sum(v * v for v in product.values()) <= 2 + 2 * period,
            )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
