"""Exact finite controls for literal annihilation and projected error.

Run from the repository root with uv run --no-sync python and this path.
The only numerical arithmetic is Python integer and Fraction arithmetic.
The retained fixture supplies two complete binary border lattices, finite
signed literal cylinders, and the parameters of formula-defined controls.
Both default and --quick run the full finite check. No files are written.

Checks cover contact, integer saturation, exact projections, extraction of
an original generator, denominator clearing, valuation and weight membership,
contracting common-root removal, and the failed valuation-charge induction.
The masked constant control concerns a supplied proper span, not the whole
affordable span. No uniform supplier or infinite rational seed is asserted.
"""

from __future__ import annotations

import importlib.util
import json
from collections.abc import Sequence
from fractions import Fraction as F
from math import comb
from pathlib import Path
from typing import Any

from tools import Checker, evidence_parser

Rational = int | F

ASSET = Path(__file__).resolve().parent / 'assets' / 'fixtures.json'
PREFIX_IMPLEMENTATION = (
    Path(__file__).resolve().parents[2]
    / 'affordable_lattice_width'
    / 'evidence'
    / 'main.py'
)


def require(condition: bool, message: str) -> None:
    """Keep certificate failures active under optimized Python."""
    if not condition:
        raise ValueError(message)


def dot(a: Sequence[Rational], b: Sequence[Rational]) -> F:
    """Take an exact rational inner product."""
    return sum((x * y for x, y in zip(a, b, strict=True)), F(0))


def solve(matrix: Sequence[Sequence[Rational]], rhs: Sequence[Rational]) -> list[F]:
    """Solve a nonsingular small rational system by exact elimination."""
    size = len(matrix)
    rows = [[*map(F, row), F(v)] for row, v in zip(matrix, rhs, strict=True)]
    require(all(len(row) == size + 1 for row in rows), 'square linear system')
    for j in range(size):
        pivots = [i for i in range(j, size) if rows[i][j]]
        require(bool(pivots), 'nonsingular system')
        pivot = pivots[0]
        rows[j], rows[pivot] = rows[pivot], rows[j]
        scale = rows[j][j]
        rows[j] = [v / scale for v in rows[j]]
        for i in range(size):
            if i != j:
                scale = rows[i][j]
                rows[i] = [v - scale * w for v, w in zip(rows[i], rows[j], strict=True)]
    return [row[-1] for row in rows]


def rank(matrix: Sequence[Sequence[Rational]]) -> int:
    """Compute rational rank without a tolerance."""
    rows = [list(map(F, row)) for row in matrix]
    if not rows:
        return 0
    count = 0
    for j in range(len(rows[0])):
        pivots = [i for i in range(count, len(rows)) if rows[i][j]]
        if not pivots:
            continue
        pivot = pivots[0]
        rows[count], rows[pivot] = rows[pivot], rows[count]
        scale = rows[count][j]
        rows[count] = [v / scale for v in rows[count]]
        for i in range(count + 1, len(rows)):
            scale = rows[i][j]
            rows[i] = [v - scale * w for v, w in zip(rows[i], rows[count], strict=True)]
        count += 1
        if count == len(rows):
            break
    return count


def evaluate(poly: Sequence[Rational], q: F) -> F:
    """Evaluate a polynomial by exact Horner iteration."""
    result = F(0)
    for v in reversed(poly):
        result = result * q + v
    return result


def norm(poly: Sequence[int]) -> F:
    """Compute the radius-one-half coefficient norm."""
    cap = len(poly) - 1
    return F(sum(abs(v) << (cap - j) for j, v in enumerate(poly)), 1 << cap)


def multiply(a: Sequence[int], b: Sequence[int]) -> list[int]:
    """Multiply integer coefficient lists."""
    result = [0] * (len(a) + len(b) - 1)
    for i, v in enumerate(a):
        for j, w in enumerate(b):
            result[i + j] += v * w
    return result


def pad(poly: list[int], cap: int) -> list[int]:
    """Pad an integer polynomial to its declared degree cap."""
    require(len(poly) <= cap + 1, 'polynomial degree cap')
    return poly + [0] * (cap + 1 - len(poly))


def binary_coefficients(bits: str) -> list[int]:
    """Reconstruct every binary prefix coefficient."""
    require(bool(bits) and set(bits) <= {'0', '1'}, 'binary input')
    c = [1]
    for bit in bits:
        c.append(c[-1] << int(bit))
    return c


def contact(row: Sequence[int], c: Sequence[int], cap: int) -> bool:
    """Check numerator and tail equations at the original order."""
    width = cap + 1
    p, q = row[:width], row[width:]
    return len(row) == 2 * width and all(
        sum(q[j] * c[n - j] for j in range(min(n, cap) + 1))
        == (p[n] if n <= cap else 0)
        for n in range(len(c))
    )


def projection(
    vectors: Sequence[Sequence[Rational]], functional: Sequence[Rational]
) -> tuple[list[F], list[F]]:
    """Project a functional and certify exact orthogonality."""
    gram = [[dot(v, w) for w in vectors] for v in vectors]
    alpha = solve(gram, [dot(v, functional) for v in vectors])
    projected = [
        sum((a * v[j] for a, v in zip(alpha, vectors, strict=True)), F(0))
        for j in range(len(functional))
    ]
    require(
        all(
            dot(v, [e - p for e, p in zip(functional, projected, strict=True)]) == 0
            for v in vectors
        ),
        'orthogonality to every generator',
    )
    return projected, alpha


def projected_pair(
    rows: list[list[int]], c: list[int], cap: int, q: F
) -> tuple[list[list[F]], list[F], list[F], list[F]]:
    """Project denominator evaluation and its actual finite error."""
    require(bool(rows), 'nonempty paid input span')
    width = cap + 1
    vectors = [[F(v, 1 << j) for j, v in enumerate(row[width:])] for row in rows]
    e = [(2 * q) ** j for j in range(width)]
    jet = evaluate(c, q)
    f = [e[j] * evaluate(c[: width - j], q) for j in range(width)]
    p, alpha = projection(vectors, e)
    h, _ = projection(vectors, [jet * a - b for a, b in zip(e, f, strict=True)])
    for row, vector in zip(rows, vectors, strict=True):
        require(dot(p, vector) == evaluate(row[width:], q), 'denominator functional')
        require(
            dot(h, vector) == jet * evaluate(row[width:], q) - evaluate(row[:width], q),
            'actual finite error functional',
        )
    return vectors, p, h, alpha


def saturation(
    rows: list[list[int]], c: list[int], cap: int, minor_columns: list[int]
) -> None:
    """An integer right inverse and the exact tail rank certify the full lattice."""
    width = cap + 1
    kernel = [row[width:] for row in rows]
    tail = [[c[n - j] for j in range(width)] for n in range(width, len(c))]
    require(all(contact(row, c, cap) for row in rows), 'all contact equations')
    require(rank(tail) + len(rows) == width, 'full rational kernel rank')
    minor = [[row[j] for j in minor_columns] for row in kernel]
    right_inverse = [[F(0)] * len(rows) for _ in range(width)]
    for column in range(len(rows)):
        solution = solve(minor, [int(i == column) for i in range(len(rows))])
        require(all(v.denominator == 1 for v in solution), 'integer inverse minor')
        for j, value in zip(minor_columns, solution, strict=True):
            right_inverse[j][column] = value
    require(
        all(
            sum(kernel[i][j] * right_inverse[j][h] for j in range(width)) == int(i == h)
            for i in range(len(rows))
            for h in range(len(rows))
        ),
        'integer right inverse of denominator matrix',
    )


def v2(value: int) -> int:
    """Return the finite two-adic valuation of a nonzero integer."""
    require(isinstance(value, int) and value != 0, 'nonzero integer valuation input')
    return (abs(value) & -abs(value)).bit_length() - 1


def parameters(depth: int) -> tuple[int, int, int, F, F]:
    """Construct the actual power-of-two over power-of-three point."""
    den = 3**depth
    a = den.bit_length() - 3
    x = 1 << a
    return den, x, a, F(x, den), F(1 << depth, den)


def literal_controls(checks: Checker, fixture: dict[str, Any]) -> None:
    """Test signed finite cylinders and extraction of an original row."""
    bits, cap, depth = fixture['bits'], fixture['cap'], fixture['depth']
    order = len(bits)
    c = binary_coefficients(bits)
    den, _x, a, q, u = parameters(depth)
    width = cap + 1
    rows = []
    for j in range(1, 5):
        p, qq = [0] * width, [0] * width
        p[j], p[j + 1], qq[j], qq[j + 1] = 1, -1, 1, -2
        rows.append(p + qq)
    checks.check(
        'finite literal rows have original contact and height two',
        all(contact(row, c[:order], cap) and max(map(abs, row)) == 2 for row in rows),
    )
    _vectors, p, h, alpha = projected_pair(rows, c[:order], cap, q)
    scale = sum(map(abs, p))
    require(scale > 0, 'positive real width')
    alpha = [v / scale for v in alpha]
    real_row = [
        sum(a * row[j] for a, row in zip(alpha, rows, strict=True))
        for j in range(2 * width)
    ]
    gamma = dot(p, p) / scale
    checks.check(
        'real direction is normalized and attains gamma',
        sum(abs(v) / (1 << j) for j, v in enumerate(real_row[width:])) == 1
        and evaluate(real_row[width:], q) == gamma,
    )
    jet = evaluate(c[:order], q)
    error = gamma * jet - evaluate(real_row[:width], q)
    checks.check(
        'actual finite error has the stated geometric bound',
        abs(error) <= (2 * q) ** order / (1 - 2 * q),
    )
    checks.check(
        'projected actual error agrees with the real direction',
        dot(h, [v / scale for v in p]) == error,
    )

    for sign in (-1, 1):
        values = [F(0)] * (order + 1)
        values[-1] = F(sign * (1 << fixture['terminal_power']) + (1 << depth) - 1)
        for j in reversed(range(order)):
            values[j] = -(1 - u) + q * (1 << int(bits[j])) * values[j + 1]
        y = values[0]
        checks.check(
            f'{sign}: exact finite literal cylinder',
            y == -(1 - u) * jet + q**order * c[order] * values[-1]
            and all(
                v.denominator % 2 and v2((v + 1).numerator) == depth for v in values
            ),
        )

        def rho(value: F) -> F:
            return max(value, -value - 2, F(0))

        checks.check(
            f'{sign}: both signed components expand',
            rho(y) > 0
            and all(
                rho(values[j + 1]) >= rho(values[j]) / (q * (1 << int(bits[j])))
                for j in range(order)
            ),
        )

        def ell(row: Sequence[Rational], value: F = y) -> F:
            return value * evaluate(row[width:], q) + (1 - u) * evaluate(row[:width], q)

        literals = [ell(row) for row in rows]
        checks.check(
            f'{sign}: real linearity and strict separation',
            ell(real_row) == dot(alpha, literals) != 0
            and abs(y + (1 - u) * jet) * gamma
            > (1 - u) * (2 * q) ** order / (1 - 2 * q),
        )
        selected = next(row for row, value in zip(rows, literals, strict=True) if value)
        cleared = y.denominator * den ** (cap + 1) * ell(selected)
        checks.check(
            f'{sign}: original generator has integral nonzero form and full valuation',
            cleared.denominator == 1
            and cleared != 0
            and v2(cleared.numerator) >= a * order,
        )
        checks.check(
            f'{sign}: original generator price, without inverse gamma',
            abs(cleared)
            <= 4
            * max(abs(y.numerator), y.denominator)
            * max(map(abs, selected))
            * den ** (cap + 1),
        )
        weights = [c[width - j] * selected[width + j] for j in range(width)]
        checks.check(
            f'{sign}: same-row normalized integer weights',
            all(
                sum(
                    (c[width + h0 - j] // c[width - j]) * weights[j]
                    for j in range(width)
                )
                == 0
                for h0 in range(order - width)
            ),
        )
        scalar = c[width]
        checks.check(
            f'{sign}: paid weight lift preserves nonvanishing',
            scalar <= 1 << width
            and ell([scalar * v for v in selected]) == scalar * ell(selected) != 0,
        )

    bounded = -(1 - u) * (1 - q) / (1 - 2 * q)
    checks.check(
        'bounded signed model survives the width test',
        -2 < bounded < 0
        and all(
            bounded * evaluate(row[width:], q) + (1 - u) * evaluate(row[:width], q) == 0
            for row in rows
        ),
    )
    checks.check(
        'bounded model does not meet the strict separation inequality',
        abs(bounded + (1 - u) * jet) * gamma
        <= (1 - u) * (2 * q) ** order / (1 - 2 * q),
    )
    scalar = dot(p, h) / dot(p, p)
    checks.check(
        'collinear projection gives exactly the bounded comparison',
        h == [scalar * v for v in p] and (1 - u) * (scalar - jet) == bounded,
    )


def border_controls(checks: Checker, fixture: dict[str, Any]) -> None:
    """Certify both full lattices and the failed valuation charge."""
    cap = fixture['cap']
    width = cap + 1
    c = binary_coefficients(fixture['bits'])
    _, _, _, q, _ = parameters(fixture['depth'])
    spaces = []
    for label, cc in (('before', c[:-1]), ('after', c)):
        rows = fixture[label]
        saturation(rows, cc, cap, fixture[label + '_minor_columns'])
        checks.check(
            label + ': full saturated height-four basis',
            max(abs(v) for row in rows for v in row) <= fixture['height'],
        )
        checks.check(
            label + ': minimum denominator valuation zero',
            any(row[width] for row in rows),
        )
        vectors, p, h, _ = projected_pair(rows, cc, cap, q)
        square = dot(p, p)
        checks.check(
            label + ': exact stated projection square',
            square == F(fixture['squared_width_' + label]),
        )
        spaces.append((vectors, p, h, square))
    old_vectors, old_p, _, old_square = spaces[0]
    _, new_p, new_h, new_square = spaces[1]
    checks.check(
        'unchanged valuation does not pay the border loss',
        new_square < (2 * q) ** 2 * old_square,
    )
    functional = [F(c[-1 - j] * (1 << j)) for j in range(width)]
    g, _ = projection(old_vectors, functional)
    gg = dot(g, g)
    require(gg > 0, 'new contact is independent')
    expected = [p - dot(old_p, g) * v / gg for p, v in zip(old_p, g, strict=True)]
    checks.check(
        'exact projected-loss formula survives the counterexample',
        expected == new_p and new_square == old_square - dot(old_p, g) ** 2 / gg,
    )
    checks.check(
        'new full span has two independent evaluated pairs',
        new_square * dot(new_h, new_h) > dot(new_p, new_h) ** 2,
    )
    broken = [row[:] for row in fixture['after']]
    broken[0][0] += 1
    checks.check(
        'altered numerator is detected by contact', not contact(broken[0], c, cap)
    )
    doubled = [[2 * v for v in row] for row in fixture['after']]
    caught = False
    try:
        saturation(doubled, c, cap, fixture['after_minor_columns'])
    except ValueError:
        caught = True
    checks.check('unsaturated doubled basis is rejected', caught)


def divide_shift(poly: list[int], den: int, x: int) -> list[int]:
    """Exact integer z/(Dz-x), preserving the padded degree cap."""
    cap = len(poly) - 1
    tau = [0] * cap
    next_value = 0
    for j in range(cap, 0, -1):
        numerator = poly[j] + x * next_value
        require(numerator % den == 0, 'integer descending root division')
        tau[j - 1] = next_value = numerator // den
    require(poly[0] == -x * tau[0], 'zero remainder in root division')
    return [0, *tau]


def root_controls(checks: Checker, fixture: dict[str, Any]) -> None:
    """Test exact integral divisions in both price coordinates."""
    depth, count, order, cap = (
        fixture[k] for k in ('depth', 'multiplicity', 'order', 'cap')
    )
    den, x, _, q, _ = parameters(depth)
    width = cap + 1
    factor = [comb(count, j) * den**j * (-x) ** (count - j) for j in range(count + 1)]
    for ratio in (1, 2):
        c = [ratio**j for j in range(order)]
        scale = ratio**count
        p0 = [scale * v for v in factor]
        row = pad(p0, cap) + pad(multiply(p0, [1, -ratio]), cap)
        checks.check(
            f'ratio {ratio}: zero-evaluation integer contact row',
            contact(row, c, cap)
            and evaluate(row[:width], q) == 0
            and evaluate(row[width:], q) == 0,
        )
        for step in range(count):
            old = row
            row = divide_shift(old[:width], den, x) + divide_shift(old[width:], den, x)
            checks.check(
                f'ratio {ratio}, division {step}: degree, contact, coefficient contraction',
                contact(row, c, cap)
                and max(map(abs, row)) * (den - x) <= max(map(abs, old)),
            )
            old_weights = [F(old[width + j], ratio**j) for j in range(width)]
            weights = [F(row[width + j], ratio**j) for j in range(width)]
            checks.check(
                f'ratio {ratio}, division {step}: integer weight membership and contraction',
                all(v.denominator == 1 for v in old_weights + weights)
                and max(map(abs, weights)) * (den - 2 * x)
                <= max(map(abs, old_weights)),
            )
        checks.check(
            f'ratio {ratio}: stripping terminates at a nonzero evaluated row',
            row
            == pad([0] * count + [scale], cap)
            + pad([0] * count + [scale, -ratio * scale], cap)
            and evaluate(row[width:], q) != 0,
        )
        _, p, h, _ = projected_pair([row], c, cap, q)
        scalar = dot(p, h) / dot(p, p)
        checks.check(
            f'ratio {ratio}: scalar is unchanged by the common factor',
            scalar == evaluate(c, q) - 1 / (1 - ratio * q)
            and h == [scalar * v for v in p],
        )

    # A denominator zero without a numerator zero must give direct separation.
    cap0, order0 = 5, 6
    p0 = [-x] + [den - x] * cap0
    row0 = p0 + pad([-x, den], cap0)
    _, p, h, _ = projected_pair([row0], [1] * order0, cap0, q)
    checks.check(
        'zero denominator with nonzero numerator is a direct case',
        contact(row0, [1] * order0, cap0)
        and not any(p)
        and any(h)
        and evaluate(p0, q) == -den * q**order0,
    )


def masked_control(checks: Checker, fixture: dict[str, Any]) -> None:
    """Distinguish actual scalar error from a supplied span's width."""
    n = fixture['n']
    k, depth = 1 << n, n + 6
    order = (16 * k + depth - 1) // depth
    cap, count = 5 * order // 8, order // 4
    den, x, _, q, _ = parameters(depth)
    p = [comb(count, j) * den**j * (-x) ** (count - j) for j in range(count + 1)]
    p[0] += 1
    qq = multiply([1, -1], p)
    checks.check(
        'masked example fits an actual logarithmic plateau and cap',
        k + order <= (1 << (n + 1)) - 1 and len(qq) - 1 <= cap,
    )
    checks.check(
        'masked pair has exact all-order constant-word identity',
        multiply([1, -1], p) == qq and evaluate(p, q) == 1 and evaluate(qq, q) == 1 - q,
    )
    checks.check(
        'masked pair pays the stated original coefficient budget',
        max(map(abs, p + qq)) <= 2 * (den + x) ** count + 2,
    )
    gamma = (1 - q) / norm(qq)
    checks.check(
        'masked span fails even the upper-expansion width test at this input',
        (1 << (3 * k)) * gamma < (2 * q) ** order,
    )
    scalar = -(q**order) / (1 - q)
    checks.check(
        'actual scalar remains small independently of the mask',
        abs(scalar) < 1 and (1 - q**order) / (1 - q) - 1 / (1 - q) == scalar,
    )
    checks.check(
        'cheap primitive row is available in the full affordable span',
        (1 - q) / norm([1, -1]) > F(1, 2),
    )


def expansion_control(checks: Checker) -> None:
    """Check the exact multiplicative exponent on actual depths."""
    expansion, ones, positions = F(1), 0, 0
    for j in range(64):
        depth = (j + 1).bit_length() - 1 + 6
        den, _, a, _, _ = parameters(depth)
        bit = j.bit_count() % 2
        t = F(den, 1 << (a + bit))
        require(2 < t < 8, 'actual affine expansion interval')
        expansion *= t
        ones += depth
        positions += a + bit
    checks.check(
        'exact product is the same two-to-E exponent',
        expansion == F(3**ones, 1 << positions),
    )


def complete_periodic_control(checks: Checker) -> None:
    """Reconstruct a proper complete affordable span, then test its scalar branch."""
    spec = importlib.util.spec_from_file_location(
        'priced_prefix_input', PREFIX_IMPLEMENTATION
    )
    require(
        spec is not None and spec.loader is not None, 'declared prefix implementation'
    )
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    bits = (('1' * 23 + '0' * 25) * 3)[:127]
    c, cap, height = binary_coefficients(bits), 80, 3**192
    rows, _ = helper.basis(c, cap)
    lengths = helper.orthogonal_lengths(rows)
    cutoff = max(
        i + 1 for i, length in enumerate(lengths) if length <= 2 * (cap + 1) * height**2
    )
    selected = rows[:cutoff]
    checks.check(
        'periodic control has the full certified kernel and proper prefix',
        len(rows) == 34 and cutoff == 33,
    )
    checks.check(
        'all prefix generators are at the original height, giving equality of spans',
        max(abs(v) for row in selected for v in row) <= height,
    )
    _, _, _, q, u = parameters(6)
    model_value = evaluate(c[:48], q) / (1 - (1 << 23) * q**48)
    width = cap + 1
    checks.check(
        'entire actual affordable span has the bounded periodic ratio',
        all(
            evaluate(row[:width], q) == model_value * evaluate(row[width:], q)
            for row in selected
        )
        and any(evaluate(row[width:], q) != 0 for row in selected)
        and 1 < model_value < 2,
    )
    scalar = evaluate(c, q) - model_value
    checks.check(
        'complete-span scalar case is a bounded literal comparison',
        abs(scalar) < 1 and -2 < -(1 - u) * model_value < 0,
    )


def main() -> int:
    """Run every declared finite control and propagate failures."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    fixtures = json.loads(ASSET.read_text())
    literal_controls(checks, fixtures['literal'])
    border_controls(checks, fixtures['border'])
    root_controls(checks, fixtures['zero_row'])
    masked_control(checks, fixtures['masked_constant'])
    expansion_control(checks)
    complete_periodic_control(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
