"""Exact finite checks of L3312's literal plateau source.

Run from the repository root with uv run --no-sync python followed by this
path. The complete finite domain is stages 2,3,4 and formal convergents
through denominator degree 32. Exact source polynomials, image prices,
multiplier-five specialization and the negative-sign cyclic root are
reconstructed. There are no cached inputs or quick mode. Runtime is a
few seconds; the infinite assertions require the written proof.
"""

from fractions import Fraction as F
from math import gcd

from flint import fmpq_mat, fmpq_poly, fmpz_poly

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def require(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise ArithmeticError(label)


def convergents(coefficients, cap):
    size = len(coefficients)
    numerator = fmpq_poly(list(reversed(coefficients)))
    denominator = fmpq_poly([0] * (size - 1) + [1])
    pm, pp = fmpq_poly([0]), fmpq_poly([1])
    qm, qp = fmpq_poly([1]), fmpq_poly([0])
    rows = []
    while denominator:
        quotient, remainder = divmod(numerator, denominator)
        p, q = quotient * pp + pm, quotient * qp + qm
        if q.degree() > cap:
            break
        require(
            p * qp - pp * q == fmpq_poly([(-1) ** (len(rows) + 1)]),
            'formal convergent determinant',
        )
        rows.append((p, q))
        numerator, denominator = denominator, remainder
        pm, pp, qm, qp = pp, p, qp, q
    return rows


def run():
    positions = [0]
    blocks = []
    for stride in (2, 3, 4):
        j0, start = len(positions) - 1, positions[-1]
        degree = stride if j0 == 0 else start + 1
        length = (degree * degree + stride - 1) // stride
        blocks.append((stride, j0, start, degree, length))
        for _ in range(length):
            positions.append(positions[-1] + stride)
    positions.append(positions[-1] + 5)
    coefficients = [0] * (positions[-1] + 30)
    for j, position in enumerate(positions):
        coefficients[position] = 2**j
    rows = convergents(coefficients, 32)
    extended = coefficients + [0] * 8 + [2 ** len(positions)]
    require(rows == convergents(extended, 32), 'retained convergents independent of later tail')
    degrees = [q.degree() for _, q in rows]
    for cut, expected_rank in ((5, 2), (6, 1), (16, 1), (28, 1), (29, 2)):
        constraints = [
            [coefficients[k - j] if k >= j else 0 for j in range(cut + 1)]
            + [-int(k == j) for j in range(cut + 1)]
            for k in range(2 * cut)
        ]
        images = [
            [2**j * 3 ** (cut + 2 - j) for j in range(cut + 1)] + [0] * (cut + 1),
            [0] * (cut + 1) + [2 ** (j + 2) * 3 ** (cut - j) for j in range(cut + 1)],
        ]
        image_rank = fmpq_mat(constraints + images).rank() - fmpq_mat(constraints).rank()
        require(image_rank == expected_rank, 'complete evaluated source rank at cut')
    for stride, j0, start, degree, length in blocks:
        b = fmpz_poly([1] + [0] * (stride - 1) + [-2])
        prefix = fmpz_poly(coefficients[:start])
        a = b * prefix + fmpz_poly([0] * start + [2**j0])
        contact = start + (length + 1) * stride
        require(max(a.degree(), b.degree()) == degree, 'source degree')
        require(a.gcd(b) == fmpz_poly([1]), 'source coprimality')
        error = b * fmpz_poly(coefficients) - a
        first = next(k for k in range(error.degree() + 1) if error[k])
        require(first == contact, 'exact contact')
        require(error[contact] == -(2 ** (j0 + length + 1)), 'first omitted coefficient')
        require(contact > 2 * degree, 'strict convergent criterion')
        match = next((p, q) for p, q in rows if q.degree() == degree)
        reversed_a = fmpq_poly([a[degree - k] for k in range(degree + 1)])
        reversed_b = fmpq_poly([b[degree - k] for k in range(degree + 1)])
        require(match[0] * reversed_b == match[1] * reversed_a, 'independent formal convergent')
        if contact - degree <= 32:
            require(degrees[degrees.index(degree) + 1] == contact - degree, 'next normal degree')
        n = degree + 2
        u = sum(int(b[k]) * 2**k * 3 ** (n - k) for k in range(b.degree() + 1))
        v = sum(int(a[k]) * 2 ** (k + 2) * 3 ** (degree - k) for k in range(a.degree() + 1))
        price = sum(abs(int(b[k])) * 2**k * 3 ** (n - k) for k in range(b.degree() + 1))
        price += sum(
            abs(int(a[k])) * 2 ** (k + 2) * 3 ** (degree - k) for k in range(a.degree() + 1)
        )
        require(u > 0 and v > 0, 'positive original-bank image')
        require(price < 10 * 3**n, 'complete prefix price')
        if stride == 2:
            content = gcd(u, v)
            require((u // content, -v // content) == (1, -4), 'negative-sign primitive form')
            require(4 * u - v == 0, 'negative-sign cyclic bank retained')
        for multiplier in (3, 5):
            xi = F(2, multiplier)
            bv = sum(int(b[k]) * xi**k for k in range(b.degree() + 1))
            av = sum(int(a[k]) * xi**k for k in range(a.degree() + 1))
            require(bv > 0 and av > 0, 'positive rational specialization')
    require(
        [(degree, start + (length + 1) * stride) for stride, _, start, degree, length in blocks]
        == [(2, 6), (5, 34), (32, 1059)],
        'reported degree and contact pairs',
    )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    run()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
