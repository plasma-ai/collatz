"""Exact finite evidence for the weighted real escape criterion.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick both check the complete domain, in under thirty seconds.
Dependencies: Python stdlib and tools.Checker/evidence_parser.
Inputs: the sibling primitive-interval evidence/assets/witnesses.json.

Checks: four retained sign rows; three finite one-jump kernels; actual
depths 15 and 20 of the absolute-bound counterfamily; monomial covariance;
and cancellation of evaluated-zero factors, with corruption controls.
Finite evidence does not prove a uniform selector or an exclusion theorem.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import pairwise
from pathlib import Path

from tools import Checker, evidence_parser

WITNESSES = (
    Path(__file__).resolve().parents[2] / 'evidence' / 'assets' / 'witnesses.json'
)


def evaluate(poly: list[int], point: Fraction) -> Fraction:
    """Evaluate exactly without assuming a unit constant coefficient."""
    value = Fraction(0)
    for coefficient in reversed(poly):
        value = value * point + coefficient
    return value


def contact(p: list[int], q: list[int], coefficients: list[int]) -> bool:
    """Test all coefficients of QH-P below the declared order."""
    support = [(j, value) for j, value in enumerate(q) if value]
    return all(
        sum(value * coefficients[n - j] for j, value in support if j <= n)
        == (p[n] if n < len(p) else 0)
        for n in range(len(coefficients))
    )


def norm(q: list[int]) -> Fraction:
    """The weighted coefficient norm used in the geometric remainder."""
    return sum((Fraction(abs(value), 1 << j) for j, value in enumerate(q)), Fraction(0))


def error(q: list[int], order: int, point: Fraction) -> Fraction:
    """Return the exact sufficient real error bound."""
    return norm(q) * (2 * point) ** order / (1 - 2 * point)


def rank(matrix: list[list[int]]) -> int:
    """Rational row rank for the small independently constructed matrices."""
    rows = [[Fraction(value) for value in row] for row in matrix]
    pivot_row = 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(pivot_row, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        divisor = rows[pivot_row][column]
        rows[pivot_row] = [value / divisor for value in rows[pivot_row]]
        for i in range(pivot_row + 1, len(rows)):
            multiplier = rows[i][column]
            if multiplier:
                rows[i] = [
                    value - multiplier * basis
                    for value, basis in zip(rows[i], rows[pivot_row], strict=True)
                ]
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return pivot_row


def retained_rows(checks: Checker) -> None:
    """Replay contact, sign, the relative test and contact corruption."""
    data = json.loads(WITNESSES.read_text())
    checks.check(
        'retained input domain',
        set(data) == {'plateau_rows', 'sign_controls'}
        and len(data['plateau_rows']) == len(data['sign_controls']) == 2,
    )
    for group in ('plateau_rows', 'sign_controls'):
        for record in data[group]:
            p, q = record['P'], record['Q']
            if group == 'plateau_rows':
                coefficients = [1]
                for bit in record['bits'][:-1]:
                    coefficients.append(coefficients[-1] << int(bit))
                den = 3 ** record['depth']
                point = Fraction(1 << (den.bit_length() - 3), den)
                expected = True
                label = record['label']
            else:
                coefficients = record['coefficients']
                point = Fraction(*record['negative_witness']['point'])
                expected = False
                label = f'wrong-sign degree {record["r"]}'
            checks.check(
                f'{label}: dyadic domain and contact',
                coefficients[0] == 1
                and all(b in (a, 2 * a) for a, b in pairwise(coefficients))
                and Fraction(1, 8) < point < Fraction(1, 4)
                and contact(p, q, coefficients),
            )
            pv, qv = evaluate(p, point), evaluate(q, point)
            checks.check(
                f'{label}: relative certificate and sign',
                (abs(qv) > error(q, len(coefficients), point)) == expected
                and (pv * qv > 0) == expected,
            )
            mutated = p.copy()
            mutated[0] += 1
            checks.check(
                f'{label}: contact corruption rejected',
                not contact(mutated, q, coefficients),
            )


def kernel_classification(checks: Checker) -> None:
    """Check a spanning basis, not an arbitrary selection of kernel rows."""
    for order in (12, 24, 48):
        degree = 5 * order // 8
        jump = degree + 2
        vanishing = order - jump
        coefficients = [1] * jump + [2] * vanishing
        rows = order - degree - 1
        matrix = [
            [
                coefficients[degree + 1 + h - j] // coefficients[degree + 1 - j]
                for j in range(degree + 1)
            ]
            for h in range(rows)
        ]
        basis = []
        valid = True
        for j in range(vanishing, degree):
            p = [0] * j + [1]
            q = [0] * j + [1, -1] + [0] * (degree - j - 1)
            basis.append(q)
            valid &= contact(p, q, coefficients)
            valid &= all(
                sum(a * b for a, b in zip(row, q, strict=True)) == 0 for row in matrix
            )
        checks.check(
            f'one-jump M={order}: complete kernel basis',
            valid
            and rank(matrix) == rows
            and rank(basis) == len(basis) == degree + 1 - rows,
        )
        corrupted = basis[0].copy()
        corrupted[0] += 1
        checks.check(
            f'one-jump M={order}: corrupted kernel vector rejected',
            any(
                sum(a * b for a, b in zip(row, corrupted, strict=True))
                for row in matrix
            ),
        )


def actual_counterfamily(checks: Checker) -> None:
    """Verify the finite parameters by integer powers, never floating logs."""
    for depth in (15, 20):
        k = (1 << (depth - 6)) - 1
        order = (8 * k + depth - 1) // depth
        degree = 5 * order // 8
        jump = degree + 2
        vanishing = order - jump
        den = 3**depth
        x = 1 << (den.bit_length() - 3)
        point = Fraction(x, den)
        coefficients = [1] * jump + [2] * vanishing
        p = [0] * vanishing + [1]
        q = [0] * vanishing + [1, -1]
        height = 1 << (3 * order // 4)
        upper = height * point**vanishing / (1 - point)
        checks.check(
            f'depth {depth}: actual parameters and contact',
            order >= 96
            and Fraction(1, 8) < point <= Fraction(1, 6)
            and contact(p, q, coefficients)
            and 2 ** (den.bit_length() - 1) < den < 2 ** den.bit_length(),
        )
        checks.check(
            f'depth {depth}: all-row absolute bound is too small',
            upper**8 * (1 << order) < 1,
        )
        value = point**vanishing * (1 - point)
        weighted = Fraction(3, 1 << (vanishing + 1))
        relative = value / (weighted * (2 * point) ** order / (1 - 2 * point))
        cancelled = (1 - point) / error([1, -1], jump, point)
        checks.check(
            f'depth {depth}: relative escape survives monomial cancellation',
            relative == cancelled and relative > (1 << (jump - 2)),
        )
        print(
            json.dumps(
                {'depth': depth, 'M': order, 'L': degree, 't': jump, 'v': vanishing},
                sort_keys=True,
            )
        )


def multiply_linear(poly: list[int], x: int, den: int) -> list[int]:
    """Multiply by Dz-x using integer coefficients."""
    result = [0] * (len(poly) + 1)
    for j, coefficient in enumerate(poly):
        result[j] -= x * coefficient
        result[j + 1] += den * coefficient
    return result


def divide_linear(poly: list[int], x: int, den: int) -> list[int]:
    """Refuse either a nonintegral quotient or a nonzero remainder."""
    quotient = [0] * (len(poly) - 1)
    following = 0
    for j in range(len(poly) - 1, 0, -1):
        value, remainder = divmod(poly[j] + x * following, den)
        if remainder:
            raise ValueError('nonintegral coefficient in quotient')
        quotient[j - 1] = value
        following = value
    if poly[0] != -x * quotient[0]:
        raise ValueError('nonzero polynomial remainder')
    return quotient


def factor_cancellation(checks: Checker) -> None:
    """Check exact zeros, height decrease, unchanged order and a mutation."""
    den, x, order = 3**8, 2**10, 16
    point = Fraction(x, den)
    p, q = [1], [1, -1]
    for multiplicity in (1, 2):
        p, q = multiply_linear(p, x, den), multiply_linear(q, x, den)
        degree = max(len(p), len(q)) - 1
        height = max(map(abs, p + q))
        checks.check(
            f'factor multiplicity {multiplicity}: zero pair and contact',
            evaluate(p, point) == evaluate(q, point) == 0
            and contact(p, q, [1] * order)
            and (degree + 1) * height * den**degree < x**order,
        )
        rp, rq = divide_linear(p, x, den), divide_linear(q, x, den)
        checks.check(
            f'factor multiplicity {multiplicity}: exact removal and norm bounds',
            contact(rp, rq, [1] * order)
            and multiply_linear(rp, x, den) == p
            and multiply_linear(rq, x, den) == q
            and max(map(abs, rp + rq)) * (den - x) <= height
            and norm(q) >= (Fraction(den, 2) - x) * norm(rq),
        )
        mutated = q.copy()
        mutated[0] += 1
        rejected = False
        try:
            divide_linear(mutated, x, den)
        except ValueError:
            rejected = True
        checks.check(
            f'factor multiplicity {multiplicity}: divisibility corruption rejected',
            rejected and evaluate(mutated, point) != 0,
        )
    for _ in range(2):
        p, q = divide_linear(p, x, den), divide_linear(q, x, den)
    checks.check(
        'complete factor removal yields the original nonzero evaluation',
        p == [1] and q == [1, -1] and evaluate(q, point) > 0,
    )


def main() -> int:
    """Run the full declared set and propagate every failed obligation."""
    evidence_parser(__doc__ or '').parse_args()
    checks = Checker()
    retained_rows(checks)
    kernel_classification(checks)
    actual_counterfamily(checks)
    factor_cancellation(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
