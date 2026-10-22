"""Exact binary-feedback rows and overlapping-window cone certificates.

Default and --quick have identical coverage and write no files. Arithmetic
is integral or rational, with one python-flint thread. Runtime is a few
seconds. Inputs are retained full words and rows, exact primal/dual cone
certificates, and formula-defined boundary cases. No optimizer, recurrence
census or root search runs here. Unbounded conclusions use the written proof.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from flint import ctx, fmpq_mat, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
ASSETS = Path(__file__).resolve().parent / 'assets'
Z = fmpz_poly([0, 1])
T = 2 * Z**2


def coefficients(bits: str) -> list[int]:
    """Recover the full positive coefficient window from its bits."""
    result = [1]
    for bit in bits:
        result.append(result[-1] << int(bit))
    return result


def sparse(poly: fmpz_poly) -> list[tuple[int, int]]:
    """Return all nonzero coefficients, in increasing degree."""
    return [(j, int(value)) for j, value in enumerate(poly) if value]


def evaluate(poly: fmpz_poly, point: Fraction) -> Fraction:
    """Evaluate sparsely using exact rational arithmetic."""
    return sum((value * point**j for j, value in sparse(poly)), Fraction(0))


def norm(poly: fmpz_poly) -> Fraction:
    """The literal relative-escape coefficient norm."""
    return sum((Fraction(abs(value), 2**j) for j, value in sparse(poly)), Fraction(0))


def contact(p: fmpz_poly, q: fmpz_poly, c: list[int], order: int) -> bool:
    """Check every contact coefficient without a quadratic dense product."""
    terms = sparse(q)
    return all(
        sum(value * c[n - j] for j, value in terms if j <= n) == p[n]
        for n in range(order)
    )


def escapes(q: fmpz_poly, point: Fraction, order: int) -> bool:
    """Check the strict relative inequality, with its contact order."""
    return abs(evaluate(q, point)) > norm(q) * (2 * point) ** order / (1 - 2 * point)


def model(order: int, feedback: list[int]) -> tuple[str, fmpz_poly, fmpz_poly]:
    """The complete prescribed word and integral feedback row."""
    h = (order + 6) // 6
    support = {h} | {2 * h + j for j, bit in enumerate(feedback) if bit}
    bits = ''.join(
        str(int(i // 2 + 1 in support) if i % 2 == 0 else 1 - int(i // 2 + 1 in support))
        for i in range(order - 1)
    )
    b = sum((bit * T**j for j, bit in enumerate(feedback)), fmpz_poly())
    den = 1 - T**h * b
    q = (1 - T) * den
    p = (1 + Z) * den + Z * T ** (h - 1) * (1 - T)
    return bits, p, q


def check_model(checks: Checker, order: int, feedback: list[int], label: str) -> None:
    """Check one member, including the first coefficient outside its prefix."""
    degree, h = 5 * order // 8, (order + 6) // 6
    p_max = (order - degree - 2 * h - 3) // 2
    p_degree = len(feedback) - 1
    checks.check(
        label + ': exact parameter domain',
        order >= 288
        and p_max >= 3
        and 1 <= p_degree <= p_max < h
        and feedback[0] == feedback[-1] == 1
        and set(feedback) <= {0, 1},
    )
    bits, p, q = model(order, feedback)
    c = coefficients(bits)
    delta = 2 * (h + p_degree + 1)
    checks.check(
        label + ': degrees, primitive gcd and literal contact',
        len(bits) == order - 1
        and p.degree() == delta - 1
        and q.degree() == delta <= degree
        and delta + degree < order
        and p[0] == q[0] == 1
        and p.gcd(q) == 1
        and contact(p, q, c, order),
    )
    height = max(abs(value) for poly in (p, q) for _, value in sparse(poly))
    scale = c[degree + 1]
    checks.check(
        label + ': exact height and normalized-kernel price',
        height == 2 ** (h + p_degree + 1)
        and scale <= 2 ** (degree + 1)
        and scale * height < 2 ** (2 * order)
        and all(
            sum(
                (c[n - j] // c[degree + 1 - j]) * c[degree + 1 - j] * value
                for j, value in sparse(q)
            ) == 0
            for n in range(degree + 1, order)
        ),
    )
    first = next(j for j in range(1, p_degree + 1) if feedback[j])
    last = 6 * h + 2 * first - 1
    values: list[int] = []
    tail = [(j, value) for j, value in sparse(q) if j]
    for n in range(last + 1):
        values.append(int(p[n]) - sum(value * values[n - j] for j, value in tail if j <= n))
    checks.check(
        label + ': full binary prefix and exact first forbidden ratio',
        values[:order] == c
        and last >= order
        and all(values[n + 1] in (values[n], 2 * values[n]) for n in range(last - 1))
        and values[last] == 3 * values[last - 1],
    )
    checks.check(
        label + ': relative margin and final-row cone',
        norm(q) < 2
        and evaluate(q, Fraction(1, 4)) >= Fraction(55, 64)
        and escapes(q, Fraction(1, 4), order)
        and sum(Fraction(abs(value), 7**j) for j, value in sparse(q) if j) < 1,
    )
    b_aux = fmpz_poly(feedback)
    unit_poly = Z**h * b_aux - 1
    checks.check(
        label + ': monic unit polynomial and positive-root bracket',
        unit_poly.leading_coefficient() == 1
        and unit_poly[0] == -1
        and Z * (Z ** (h - 1) * b_aux) - 1 == unit_poly
        and evaluate(unit_poly, Fraction(1, 2)) < 0
        and evaluate(unit_poly, Fraction(1)) > 0,
    )
    checks.check(
        label + ': coefficient corruption is rejected',
        not contact(p, q + Z, c, order)
        and not contact(p, q, coefficients(('1' if bits[0] == '0' else '0') + bits[1:]), order),
    )


def feedback_controls(checks: Checker) -> None:
    """Verify complete retained rows and selected formula boundary cases."""
    data = json.loads((ASSETS / 'feedback_rows.json').read_text())
    checks.check('feedback asset: exact two retained orders', [row['M'] for row in data['rows']] == [288, 1928])
    for row in data['rows']:
        order, feedback = row['M'], row['feedback_bits']
        bits, p, q = model(order, feedback)
        checks.check(
            f'feedback M={order}: retained complete word and sparse row',
            row['L'] == 5 * order // 8
            and row['h'] == (order + 6) // 6
            and row['bits'] == bits
            and row['P_sparse'] == [list(term) for term in sparse(p)]
            and row['Q_sparse'] == [list(term) for term in sparse(q)],
        )
        check_model(checks, order, feedback, f'feedback M={order}')
        if order == 1928:
            k, d = 2**11, 17
            den = 3**d
            x = 1 << (den.bit_length() - 3)
            point = Fraction(x, den)
            checks.check(
                'feedback: actual shifted window and positive evaluation',
                order == (16 * k + d - 1) // d
                and Fraction(1, 8) < point < Fraction(1, 4)
                and evaluate(q, point) > 0
                and escapes(q, point, order),
            )
    for order in (289, 291, 292, 294):
        h = (order + 6) // 6
        cap = (order - 5 * order // 8 - 2 * h - 3) // 2
        for feedback in ([1, 1], [1] + [0] * (cap - 1) + [1], [1] * (cap + 1)):
            check_model(checks, order, feedback, f'boundary M={order}, B={feedback}')


def overlap_controls(checks: Checker) -> None:
    """Verify dual failures and both subsequent repairs without an optimizer."""
    data = json.loads((ASSETS / 'overlap_controls.json').read_text())
    bits, rank = data['bits'], data['rank']
    c = coefficients(bits)
    checks.check(
        'overlap: exact binary word and full first rank',
        bits == '0010111101100001011111011'
        and rank == 12
        and data['radius_denominator'] == 7
        and fmpq_mat([[c[i + j] for i in range(1, rank + 1)] for j in range(rank)]).det() != 0,
    )
    checks.check(
        'overlap: both failed degrees retained exactly once',
        [row['degree'] for row in data['failures']] == [12, 13],
    )
    for row in data['failures']:
        degree = row['degree']
        q = [Fraction(value) for value in row['Q']]
        dual = [Fraction(value) for value in row['dual']]
        cost = Fraction(row['cost'])
        constraints = [
            sum(dual[h] * c[degree + 1 - j + h] for h in range(rank))
            for j in range(1, degree + 1)
        ]
        checks.check(
            f'overlap degree {degree}: primal and exact separating dual',
            degree in (12, 13)
            and row['order'] == degree + rank + 1
            and q[0] == 1
            and len(q) == degree + 1
            and all(sum(q[j] * c[n - j] for j in range(degree + 1)) == 0
                    for n in range(degree + 1, degree + rank + 1))
            and sum(abs(q[j]) / 7**j for j in range(1, degree + 1)) == cost > 1
            and all(abs(value) <= Fraction(1, 7**j) for j, value in enumerate(constraints, 1))
            and -sum(dual[h] * c[degree + 1 + h] for h in range(rank)) == cost,
        )
        checks.check(
            f'overlap degree {degree}: corrupted dual is rejected',
            any(2 * abs(value) > Fraction(1, 7**j) for j, value in enumerate(constraints, 1)),
        )
    checks.check('overlap: both next-bit repairs retained', [row['bits'][-1] for row in data['repairs']] == ['0', '1'])
    for row in data['repairs']:
        p, q = fmpz_poly(row['P']), fmpz_poly(row['Q'])
        values = coefficients(row['bits'])
        ratio = sum(Fraction(abs(value), 7**j) for j, value in sparse(q) if j) / int(q[0])
        checks.check(
            'overlap repair ' + row['bits'][-1] + ': primitive integral row and cone',
            row['bits'][:-1] == bits
            and (row['M'], row['L']) == (27, 14)
            and max(p.degree(), q.degree()) == 14
            and p.gcd(q) == 1
            and contact(p, q, values, 27)
            and q[0] == 19555
            and max(abs(value) for poly in (p, q) for _, value in sparse(poly)) < 2**23
            and ratio == Fraction(row['cost']) < 1,
        )
        point = Fraction(251, 2000)
        lifted_p, lifted_q = Z**6 * p, Z**6 * q
        checks.check(
            'overlap repair ' + row['bits'][-1] + ': full M=33 contact and priced monomial loss',
            5 * 33 // 8 == 20
            and max(lifted_p.degree(), lifted_q.degree()) == 20
            and contact(lifted_p, lifted_q, coefficients(row['bits'] + '0' * 6), 33)
            and escapes(q, point, 27)
            and escapes(lifted_q, point, 33)
            and evaluate(lifted_q, point) == point**6 * evaluate(q, point)
            and norm(lifted_q) == norm(q) / 2**6,
        )


def main() -> int:
    """Run the complete declared author checks with optimization-safe predicates."""
    evidence_parser(__doc__ or '').parse_args()
    checks = Checker()
    feedback_controls(checks)
    overlap_controls(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
