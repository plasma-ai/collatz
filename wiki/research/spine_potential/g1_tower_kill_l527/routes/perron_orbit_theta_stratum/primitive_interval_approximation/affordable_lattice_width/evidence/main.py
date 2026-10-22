"""Exact controls for a complete affordable contact span and its width.

Run from the repository root with uv run --no-sync python and this path.
Python integers, Fraction and one python-flint thread are used. The input
asset contains explicit binary words; no search or cached success is read.
Both default and --quick reconstruct all seven prescribed finite cases.
The two retained longer words are used only through their stated prefixes.

Checks cover the saturated integer kernel, exact reduction inequalities,
complete-prefix price, projection and rounding, normalized integer weights,
and finite literal forms. A proper affordable subspace and a cancelling
two-row span are controls. They do not prove uniform binary width, an
infinite seed statement, or L527. No files are written.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import gcd
from pathlib import Path

from flint import ctx, fmpq, fmpq_mat, fmpz_mat

from tools import Checker, evidence_parser

ctx.threads = 1
ASSET = Path(__file__).resolve().parent / 'assets' / 'words.json'


def require(condition: bool, message: str) -> None:
    """Fail even under optimized Python, before using an invalid certificate."""
    if not condition:
        raise ValueError(message)


def rational(value: fmpq | int) -> Fraction:
    """Convert a FLINT exact value without a floating-point intermediary."""
    return Fraction(str(value))


def flint_rational(value: Fraction) -> fmpq:
    """Convert a Python rational exactly."""
    return fmpq(value.numerator, value.denominator)


def identity(size: int) -> fmpz_mat:
    """An explicit integer identity matrix."""
    return fmpz_mat([[int(i == j) for j in range(size)] for i in range(size)])


def prefix(bits: str) -> list[int]:
    """The word of M-1 transitions determines M prefix coefficients."""
    require(bool(bits) and set(bits) <= {'0', '1'}, 'binary transition word')
    coefficients = [1]
    for bit in bits:
        coefficients.append(coefficients[-1] << int(bit))
    return coefficients


def bezout(a: int, b: int) -> tuple[int, int, int]:
    """Return positive gcd and signed Bezout multipliers."""
    old_r, r = abs(a), abs(b)
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
    result = old_r, old_s * (1 if a >= 0 else -1), old_t * (1 if b >= 0 else -1)
    require(result[0] == gcd(a, b) > 0, 'positive gcd')
    require(result[1] * a + result[2] * b == result[0], 'Bezout identity')
    return result


def matrix_rows(matrix: fmpz_mat) -> list[list[int]]:
    """Convert an integer matrix to coefficient rows."""
    return [
        [int(matrix[i, j]) for j in range(matrix.ncols())]
        for i in range(matrix.nrows())
    ]


def contact(row: list[int], coefficients: list[int], cap: int) -> bool:
    """Check every contact coefficient, including the numerator graph."""
    u = cap + 1
    p, q = row[:u], row[u:]
    return len(q) == u and all(
        sum(q[j] * coefficients[n - j] for j in range(min(n, cap) + 1))
        == (p[n] if n < u else 0)
        for n in range(len(coefficients))
    )


def basis(coefficients: list[int], cap: int) -> tuple[list[list[int]], fmpz_mat]:
    """Primitive border updates; an independent final certificate proves saturation."""
    u = cap + 1
    require(u < len(coefficients), 'nonempty tail constraints')
    rows = [
        [coefficients[n - j] if n >= j else 0 for n in range(u)]
        + [int(i == j) for i in range(u)]
        for j in range(u)
    ]
    for n in range(u, len(coefficients)):
        delta = [
            sum(row[u + j] * coefficients[n - j] for j in range(u)) for row in rows
        ]
        if not any(delta):
            continue
        pivot = min(
            (i for i, value in enumerate(delta) if value), key=lambda i: abs(delta[i])
        )
        rows[0], rows[pivot] = rows[pivot], rows[0]
        delta[0], delta[pivot] = delta[pivot], delta[0]
        for i in range(1, len(rows)):
            if not delta[i]:
                continue
            a, b = delta[0], delta[i]
            common, s, t = bezout(a, b)
            old_first, old_other = rows[0], rows[i]
            rows[0] = [s * x + t * y for x, y in zip(old_first, old_other, strict=True)]
            rows[i] = [
                -(b // common) * x + (a // common) * y
                for x, y in zip(old_first, old_other, strict=True)
            ]
            delta[0], delta[i] = common, 0
        rows = rows[1:]
        require(bool(rows), 'nonzero kernel remains')
        rows = matrix_rows(fmpz_mat(rows).lll(gram='exact'))
    rows = matrix_rows(fmpz_mat(rows).lll(gram='exact'))
    kernel = fmpz_mat([row[u:] for row in rows])
    tail = fmpz_mat(
        [[coefficients[n - j] for j in range(u)] for n in range(u, len(coefficients))]
    )
    rank = len(rows)
    require(rank == u - tail.rank(), 'full rational kernel dimension')
    require(
        tail * kernel.transpose() == fmpz_mat(tail.nrows(), rank), 'all tail equations'
    )
    require(
        all(contact(row, coefficients, cap) for row in rows), 'entire contact graph'
    )
    hnf, transform = kernel.transpose().hnf(transform=True)
    expected = fmpz_mat([[int(i == j) for j in range(rank)] for i in range(u)])
    require(hnf == expected, 'primitive integer row lattice')
    right_inverse = fmpz_mat([[transform[j, i] for j in range(rank)] for i in range(u)])
    require(kernel * right_inverse == identity(rank), 'integral saturation certificate')
    return rows, right_inverse


def orthogonal_lengths(rows: list[list[int]]) -> list[fmpq]:
    """Exact Gram LDL calculation and the two sufficient reduction inequalities."""
    raw = fmpz_mat(rows)
    gram = raw * raw.transpose()
    mus: list[list[fmpq]] = []
    lengths: list[fmpq] = []
    for i in range(len(rows)):
        coefficients = []
        for j in range(i):
            numerator = gram[i, j] - sum(
                coefficients[k] * mus[j][k] * lengths[k] for k in range(j)
            )
            mu = numerator / lengths[j]
            require(abs(mu) <= 1, 'exact size-reduction bound')
            coefficients.append(mu)
        length = fmpq(gram[i, i]) - sum(
            coefficients[j] ** 2 * lengths[j] for j in range(i)
        )
        require(length > 0, 'positive orthogonalized length')
        if lengths:
            require(2 * length >= lengths[-1], 'adjacent orthogonalized length bound')
        mus.append(coefficients)
        lengths.append(length)
    lower = fmpq_mat(
        [
            [mus[i][j] if j < i else fmpq(int(j == i)) for j in range(len(rows))]
            for i in range(len(rows))
        ]
    )
    diagonal = fmpq_mat(
        [
            [lengths[i] if i == j else 0 for j in range(len(rows))]
            for i in range(len(rows))
        ]
    )
    require(lower * diagonal * lower.transpose() == gram, 'complete Gram factorization')
    return lengths


def projection(
    rows: list[list[int]], cap: int, point: Fraction
) -> tuple[Fraction, Fraction, list[Fraction]]:
    """Exact normalized projection; return kappa squared, width and normalized multipliers."""
    u = cap + 1
    require(bool(rows), 'nonempty selected span')
    # One common scale avoids repeatedly reducing rational Gram entries.
    vectors = fmpz_mat(
        [[row[u + j] * 2 ** (cap - j) for j in range(u)] for row in rows]
    )
    evaluation = fmpq_mat([[flint_rational((2 * point) ** j)] for j in range(u)])
    gram = fmpq_mat(vectors * vectors.transpose())
    multipliers = gram.solve(vectors * evaluation)
    projected = vectors.transpose() * multipliers
    require(
        vectors * (evaluation - projected) == fmpq_mat(len(rows), 1),
        'projection orthogonal to every generator',
    )
    square = rational((projected.transpose() * projected)[0, 0])
    require(
        square == rational((evaluation.transpose() * projected)[0, 0]),
        'projection identity',
    )
    norm_one = sum(abs(rational(projected[j, 0])) for j in range(u))
    require(square > 0 and norm_one > 0, 'nonzero projection for this control')
    gamma = square / norm_one
    alpha = [rational(multipliers[i, 0]) * 2**cap / norm_one for i in range(len(rows))]
    require(
        square <= u * gamma**2 and gamma**2 <= square, 'both width-certificate bounds'
    )
    return square, gamma, alpha


def evaluate(coefficients: list[int], point: Fraction) -> Fraction:
    """Horner evaluation over Q."""
    value = Fraction(0)
    for coefficient in reversed(coefficients):
        value = value * point + coefficient
    return value


def norm(coefficients: list[int]) -> Fraction:
    """The radius-one-half coefficient norm."""
    return sum(
        (Fraction(abs(a), 2**j) for j, a in enumerate(coefficients)), Fraction(0)
    )


def ceil_fraction(value: Fraction) -> int:
    """Integer ceiling for a rational."""
    return -((-value.numerator) // value.denominator)


def round_row(
    rows: list[list[int]], cap: int, gamma: Fraction, alpha: list[Fraction]
) -> tuple[list[int], int]:
    """Round the real good direction without clearing its coefficient denominators."""
    height = max(abs(value) for row in rows for value in row)
    scale = ceil_fraction(8 * len(rows) * height / gamma)
    integers = [
        (2 * (scale * a).numerator + (scale * a).denominator)
        // (2 * (scale * a).denominator)
        for a in alpha
    ]
    result = [
        sum(n * row[j] for n, row in zip(integers, rows, strict=True))
        for j in range(2 * (cap + 1))
    ]
    require(
        all(
            abs(Fraction(n) - scale * a) <= Fraction(1, 2)
            for n, a in zip(integers, alpha, strict=True)
        ),
        'all signed rounding errors',
    )
    require(
        max(map(abs, result)) <= 10 * len(rows) * height * 2**cap / gamma,
        'rounded height',
    )
    return result, height


def v2(value: int) -> int:
    """Exact finite valuation; a zero form is handled separately."""
    require(value != 0, 'nonzero valuation argument')
    return (abs(value) & -abs(value)).bit_length() - 1


def row_interfaces(
    checks: Checker,
    label: str,
    row: list[int],
    c: list[int],
    cap: int,
    depth: int,
    gamma: Fraction,
) -> None:
    """Check all interfaces on the same rounded row, using finite literal tails."""
    u = cap + 1
    p, q_poly = row[:u], row[u:]
    den = 3**depth
    a = den.bit_length() - 3
    x = 2**a
    point = Fraction(x, den)
    pq, qq = evaluate(p, point), evaluate(q_poly, point)
    checks.check(label + ': same-row full contact', contact(row, c, cap))
    checks.check(label + ': same-row width', abs(qq) > gamma * norm(q_poly) / 2)
    checks.check(
        label + ': bounded comparison',
        abs((1 - Fraction(2**depth, den)) * pq / qq) < 4 / gamma,
    )
    weights = [c[cap + 1 - j] * q_poly[j] for j in range(u)]
    checks.check(
        label + ': integer weights and all normalized equations',
        all(
            sum((c[u + h - j] // c[u - j]) * weights[j] for j in range(u)) == 0
            for h in range(len(c) - u)
        ),
    )
    scalar = c[u]
    checks.check(
        label + ': paid exact weight conversion',
        scalar <= 2**u
        and all(
            scalar * weights[j] // c[u - j] == scalar * q_poly[j] for j in range(u)
        ),
    )
    forms = []
    for tail in (1, 3):
        # The additional final choice is zero; these are finite rational
        # cylinders, not a fixed-denominator infinite realization.
        y = -(1 - Fraction(2**depth, den)) * evaluate(c, point)
        y += point ** len(c) * c[-1] * tail
        p_h, q_h = den**cap * pq, den**cap * qq
        integer = y.denominator * (den - 2**depth) * p_h + y.numerator * den * q_h
        require(
            p_h.denominator == q_h.denominator == integer.denominator == 1,
            'literal integrality',
        )
        forms.append(integer.numerator)
    checks.check(
        label + ': both finite literal valuations',
        all(not value or v2(value) >= a * len(c) for value in forms),
    )
    checks.check(label + ': distinct literal tails cannot both vanish', any(forms))
    corrupted = row.copy()
    corrupted[0] += 1
    checks.check(
        label + ': wrong numerator mutation fails', not contact(corrupted, c, cap)
    )


def case(checks: Checker, item: dict[str, object]) -> None:
    """Reconstruct and certify one entire coefficient lattice and priced prefix."""
    label = str(item['label'])
    c = prefix(str(item['bits']))
    cap, depth = int(str(item['cap'])), int(str(item['depth']))
    rows, right_inverse = basis(c, cap)
    lengths = orthogonal_lengths(rows)
    u, rank = cap + 1, len(rows)
    den = 3**depth
    height = den ** (len(c) // 4)
    bound = 2 * u * height**2
    last = max((j + 1 for j, value in enumerate(lengths) if value <= bound), default=0)
    selected = rows[:last]
    require(last > 0, 'nonempty affordable prefix for this control')
    inflated = 2 * u * 2 ** ((rank + 1) // 2) * height
    checks.check(label + ': exact saturated basis and reduction', True)
    checks.check(
        label + ': all omitted orthogonal lengths exceed cutoff',
        all(value > bound for value in lengths[last:]),
    )
    checks.check(
        label + ': all selected rows meet priced height',
        all(max(map(abs, row)) <= inflated for row in selected),
    )
    checks.check(
        label + ': saturated-basis mutation rejected',
        2 * fmpz_mat([row[u:] for row in rows]) * right_inverse != identity(rank),
    )
    point = Fraction(2 ** (den.bit_length() - 3), den)
    _, gamma, alpha = projection(selected, cap, point)
    checks.check(
        label + ': quantitative projected width',
        gamma >= Fraction(1, 2 ** int(str(item['width_bits']))),
    )
    rounded, actual_height = round_row(selected, cap, gamma, alpha)
    checks.check(
        label + ': selected actual height within inflation', actual_height <= inflated
    )
    row_interfaces(checks, label, rounded, c, cap, depth, gamma)
    if label == 'proper_affordable_span':
        checks.check(
            label + ': full rank 34 and proper prefix 33', rank == 34 and last == 33
        )
        checks.check(
            label + ': actual generator coefficient bits at most 24',
            actual_height < 2**24,
        )
        checks.check(
            label + ': every generator already below original cap',
            actual_height <= height,
        )
        checks.check(
            label + ': constant width despite missing full-kernel direction',
            gamma > Fraction(1, 2),
        )


def cancellation_control(checks: Checker) -> None:
    """Individual tiny scores do not bound a span; no saturation assertion for this pair."""
    den, x, multiple = 3**12, 2**17, 2**96
    point = Fraction(x, den)
    model = [1, 0, 0, 1, -1, 0]
    first = [-x, den, 0, -x, den + x, -den]
    second = [multiple * a + b for a, b in zip(first, model, strict=True)]
    checks.check(
        'cancelling pair: original binary contact',
        all(contact(row, [1] * 64, 2) for row in (first, second)),
    )
    checks.check(
        'cancelling pair: both individual widths tiny',
        evaluate(first[3:], point) == 0
        and abs(evaluate(second[3:], point)) / norm(second[3:]) < Fraction(1, multiple),
    )
    checks.check(
        'cancelling pair: actual coefficient budget',
        max(map(abs, first + second)) <= den**16,
    )
    _, gamma, alpha = projection([first, second], 2, point)
    checks.check(
        'cancelling pair: exact span certificate greater than one half',
        gamma > Fraction(1, 2),
    )
    rounded, _ = round_row([first, second], 2, gamma, alpha)
    row_interfaces(checks, 'cancelling pair', rounded, [1] * 64, 2, 12, gamma)


def border_control(checks: Checker) -> None:
    """The guessed factor 2q fails for actual affordable binary contact spaces."""
    c = prefix('0111110')
    cap, u, point = 5, 6, Fraction(16, 81)
    old, _ = basis(c[:-1], cap)
    new, _ = basis(c, cap)
    checks.check(
        'border: full affordable spaces already at height two',
        len(old) == 5
        and len(new) == 4
        and max(abs(a) for row in old + new for a in row) == 2,
    )
    old_square, _, _ = projection(old, cap, point)
    new_square, _, _ = projection(new, cap, point)
    checks.check(
        'border: exact old squared width',
        old_square == Fraction(53465159817402900581, 72945992754341572806),
    )
    checks.check(
        'border: exact new squared width',
        new_square == Fraction(6155217438227501056, 60788327295284644005),
    )
    checks.check(
        'border: proposed factor 2q fails', new_square < (2 * point) ** 2 * old_square
    )
    vectors = fmpq_mat([[fmpq(row[u + j], 2**j) for j in range(u)] for row in old])
    evaluation = fmpq_mat([[flint_rational((2 * point) ** j)] for j in range(u)])
    constraint = fmpq_mat([[c[7 - j] * 2**j] for j in range(u)])
    gram = vectors * vectors.transpose()
    p = vectors.transpose() * gram.solve(vectors * evaluation)
    g = vectors.transpose() * gram.solve(vectors * constraint)
    g_square = (g.transpose() * g)[0, 0]
    inner = (p.transpose() * g)[0, 0]
    require(g_square > 0, 'new independent contact')
    p_new = p - g * (inner / g_square)
    checks.check(
        'border: exact projected-loss formula',
        rational((p_new.transpose() * p_new)[0, 0]) == new_square
        and new_square == old_square - rational(inner**2 / g_square),
    )
    checks.check(
        'border: updated direction satisfies the new functional',
        (constraint.transpose() * p_new)[0, 0] == 0,
    )


def main() -> int:
    """Run every declared finite case in either mode."""
    evidence_parser(__doc__ or '').parse_args()
    checks = Checker()
    data = json.loads(ASSET.read_text())
    cases = data['cases']
    expected = {
        'three_run': (64, 40, 16),
        'proper_affordable_span': (128, 80, 6),
        'punctured_period': (64, 40, 16),
        'quadratic_delay': (112, 70, 16),
        'overlap': (33, 20, 16),
        'unbiased_prefix128': (128, 80, 16),
        'changing_bias_prefix128': (128, 80, 16),
    }
    require(
        len(cases) == 7 and {item['label'] for item in cases} == set(expected),
        'exactly the seven declared controls',
    )
    require(
        all(
            (len(item['bits']) + 1, item['cap'], item['depth'])
            == expected[item['label']]
            and item['width_bits'] == 8
            for item in cases
        ),
        'declared control domain and scales',
    )
    checks.check('declared cases, domains and scales', True)
    for item in cases:
        case(checks, item)
    cancellation_control(checks)
    border_control(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
