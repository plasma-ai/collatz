"""Exact finite contact transport and phase-cancellation repair tests."""

from __future__ import annotations

from fractions import Fraction as F
from math import log2

from core import (
    XI,
    basis,
    ck,
    eye,
    image,
    impose,
    odd_sat,
    priced_basis,
    residuals,
    rows,
    source,
    v2,
)
from flint import fmpq_mat, fmpz_mat, fmpz_poly as Poly


def exponent_between(small: fmpz_mat, large: fmpz_mat) -> int:
    """Return the least dyadic scale sending the second lattice into the first."""
    transform = fmpq_mat(large) * fmpq_mat(small).inv()
    denominators = [int(x.denominator) for x in transform]
    ck(
        all(d == 2 ** v2(d) for d in denominators),
        'purely dyadic inclusion denominators',
    )
    return max(map(v2, denominators))


def intersection(a: fmpz_mat, b: fmpz_mat) -> fmpz_mat:
    """Compute the full lattice intersection through an integral block kernel."""
    size = a.nrows()
    block = fmpz_mat(rows(a) + rows(-b))
    h, transform = block.hnf(transform=True)
    ck(transform * block == h, 'intersection HNF transformation')
    coeff = fmpz_mat(
        [rows(transform)[i][:size] for i, row in enumerate(rows(h)) if not any(row)]
    )
    result = basis(coeff * a)
    for original in (a, b):
        ck(
            all(
                int(x.denominator) == 1
                for x in fmpq_mat(result) * fmpq_mat(original).inv()
            ),
            'intersection inclusion',
        )
    return result


def transport(
    degree: int, contact: int, expected: list[int], saving: int | None
) -> None:
    """Test exact contact quotients and bounded support displacement."""
    cutoff = max(6 * contact + 500, 6 * degree + 500)
    c, depth = source('thue', cutoff)
    data = image(c, depth, degree, contact)
    h, target, points = data['H'], data['V'], data['points']
    unrestricted = eye(degree + 1)
    unrestricted = impose(
        unrestricted, residuals(unrestricted, c, degree, cutoff), target
    )
    natural = odd_sat(
        basis(
            fmpz_mat(
                [
                    [
                        sum(row[i] * 2**i * 3 ** (n - i) for i in range(n + 1))
                        for n in points
                    ]
                    for row in rows(unrestricted)
                ]
            )
        )
    )
    transform = fmpq_mat(h) * fmpq_mat(natural).inv()
    ck(
        all(int(x.denominator) == 1 for x in transform),
        'contact image lies in scalar-only image',
    )
    quotient = fmpz_mat(
        [[int(transform[i, j]) for j in range(len(points))] for i in range(len(points))]
    )
    smith = quotient.snf()
    factors = [abs(int(smith[i, i])) for i in range(len(points))]
    ck(all(x == 2 ** v2(x) for x in factors), 'contact quotient is a two-group')
    ck(
        [v2(x) for x in factors if x > 1] == expected,
        'exact contact quotient Smith factors',
    )
    ck(
        exponent_between(h, natural) == max([0, *expected]),
        'exact contact quotient exponent',
    )
    simple_cost, _ = priced_basis(natural, data['weights'])
    upper_log = {32: 43, 64: 78, 187: 200}[degree]
    ck(simple_cost < 2**upper_log, 'scalar-only weighted basis upper bound')
    print(f'contact quotient D{degree}: scalar-only basis log {log2(simple_cost):.6f}')
    c_pair, _ = source('paired', cutoff)
    paired = image(c_pair, depth, degree, contact, target)
    if saving is None:
        ck(
            paired['rank'] == 3 and paired['dimension'] == 4,
            'bounded support perturbation changes rank at the stated cut',
        )
        return
    hp = paired['H']
    deltas = [x - y for x, y in zip(points, paired['points'])]
    ck(
        len(points) == len(paired['points']) and set(deltas) <= {-1, 0},
        'coordinate support displacement',
    )
    aligned = odd_sat(
        basis(
            fmpz_mat(
                [
                    [value * 3 ** (-delta) for value, delta in zip(row, deltas)]
                    for row in rows(h)
                ]
            )
        )
    )
    expected_scale = 51 if degree == 64 else 81
    ck(
        exponent_between(aligned, hp) == expected_scale,
        'uniform aligned transfer scale',
    )
    raw_scale = exponent_between(h, hp)
    ck(raw_scale == (101 if degree == 64 else 256), 'uniform unaligned transfer scale')
    _, paired_basis = priced_basis(hp, paired['weights'])
    transferred = 2**raw_scale * paired_basis
    transfer_price = sum(
        abs(value) * weight
        for row in rows(transferred)
        for value, weight in zip(row, data['weights'])
    )
    ck(
        transfer_price > 2 ** (target + depth),
        'uniform unaligned transfer fails full-price test',
    )
    joined = intersection(aligned, hp)
    weights = [
        weight * 3 ** (1 + delta) for weight, delta in zip(data['weights'], deltas)
    ]
    price, reduced = priced_basis(joined, weights)
    pulled = fmpz_mat(
        [
            [value * 3 ** (1 + delta) for value, delta in zip(row, deltas)]
            for row in rows(reduced)
        ]
    )
    ck(
        all(int(x.denominator) == 1 for x in fmpq_mat(pulled) * fmpq_mat(h).inv()),
        'charged aligned intersection pullback',
    )
    ck(
        price * 2**saving < 2 ** (target + depth),
        'intersection basis has declared exact saving',
    )
    print(
        f'aligned intersection D{degree}: log price {log2(price):.6f}, certified saving {saving}'
    )


def binary_and_operator() -> None:
    """Check support pairing, binary descent and the finite scalar-shift test."""
    p = 0
    for j in range(128):
        m = j // 2
        formula = (
            2 * m * m + 14 * m + m.bit_count() % 2
            if j % 2 == 0
            else 2 * m * m + 16 * m + 8
        )
        ck(p == formula, 'exact Thue support pairing')
        p += j + 7 + (j + 1).bit_count() % 2
    left = {(n * n, n): (-1) ** n.bit_count() for n in range(128)}
    right = {}
    for m in range(64):
        right[(4 * m * m, 2 * m)] = (-1) ** m.bit_count()
        right[(4 * m * m + 4 * m + 1, 2 * m + 1)] = -((-1) ** m.bit_count())
    ck(left == right, 'exact bivariate binary theta identity')
    columns = [(j, k, h) for j in range(5) for k in range(4) for h in range(7)]
    for thue, expected_rank in ((False, 95), (True, 140)):
        equations = {}
        for col, (j, k, h) in enumerate(columns):
            for n in range(30, 46):
                m = n - k
                key = n, m * m + j * m + h
                equations.setdefault(key, [0] * len(columns))[col] = (
                    (-1) ** m.bit_count() if thue else 1
                )
        ck(
            fmpz_mat(list(equations.values())).rank() == expected_rank,
            'finite scalar-shift operator rank',
        )


def gaussian(order: int) -> list[Poly]:
    """Compute Gaussian coefficients with parameter Z squared."""
    q, row = Poly([0, 0, 1]), [Poly([1])]
    for n in range(1, order + 1):
        row = [
            (row[h] if h < n else Poly([]))
            + (q ** (n - h) * row[h - 1] if h else Poly([]))
            for h in range(n + 1)
        ]
    return row


def phase_product(j: int, order: int) -> None:
    """Charge the whole phase-preserving source product, not just contact."""
    ck(1 <= order and 2 * order < j, 'phase cancellation domain')
    b = Poly([])
    for h, coefficient in enumerate(gaussian(order)):
        b += Poly([0] * (h * (2 * j + 13 - h)) + [(-4) ** h]) * coefficient
    degree = ((j - 1) ** 2 + 14 * (j - 1) + 1) // 2 + order * (order + 1)
    contact = ((j + order) ** 2 + 14 * (j + order) + 1) // 2 - order * (order + 1)
    c, depth = source('paired', 4 * contact + 100)
    product = b * Poly(c)
    ck(
        b.degree() <= degree
        and not any(product[n] for n in range(degree + 1, contact)),
        'phase product full contact',
    )
    ck(
        int(product[contact]) == (-1) ** order * 2 ** (j + order),
        'phase product first residual',
    )
    av = sum((F(int(product[n])) * XI**n for n in range(degree + 1)), F(0))
    bv = sum((F(int(b[n])) * XI**n for n in range(b.degree() + 1)), F(0))
    ck(av > 0 and bv > 0, 'phase product both positive evaluations')
    price = 3**depth * sum(
        abs(int(b[n])) * 2**n * 3 ** (degree - n) for n in range(degree + 1)
    )
    price += 2**depth * sum(
        abs(int(product[n])) * 2**n * 3 ** (degree - n) for n in range(degree + 1)
    )
    precision = contact + j + order + depth
    ck(price > 2**precision, 'phase-preserving repair loses at its charged graph price')
    print(f'phase j{j} r{order}: saving {precision - log2(price):.6f}')


def truncation(level: int) -> None:
    """Price binary descent followed only by source truncation."""
    count = 2**level
    c, depth = source('thue', 2 * count * count + 100 * count)
    points = [p for p, coefficient in enumerate(c) if coefficient]
    degree, precision = points[count - 1], points[count] + count + depth
    price = 3 ** (degree + depth) + 2**depth * sum(
        c[p] * 2**p * 3 ** (degree - p) for p in points[:count]
    )
    ck(price > 2**precision, 'binary descent with mere truncation loses at full price')
    print(f'binary truncation level{level}: saving {precision - log2(price):.6f}')


def run_repairs() -> None:
    """Run every retained structural repair test."""
    transport(32, 56, [], None)
    transport(64, 112, [1, 2, 3], 35)
    transport(187, 264, [1, 2, 3, 4, 5], 74)
    binary_and_operator()
    for j, order in ((16, 4), (32, 9), (64, 18)):
        phase_product(j, order)
    for level in (3, 4, 5, 6):
        truncation(level)
