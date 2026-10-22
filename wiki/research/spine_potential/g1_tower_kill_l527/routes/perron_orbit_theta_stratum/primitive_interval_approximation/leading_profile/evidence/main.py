"""Exact finite checks for the leading-profile obstruction and its escape.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick perform the same complete finite checks. Expected
runtime is a few seconds. Arithmetic is integer/Fraction/python-flint;
one thread is used. No search, source download, or cached result is read.

Checks reconstruct binomial crossing walks, their Gaussian evaluation,
local Smith valuations with a saturated integer-kernel cross-check,
periodic polynomial contact, two literal continuation errors, eventual
3-denominator removal on a finite compatible word, and the exact large
interior-window parameters and conservative height margins.

The large window is checked through its proved formulas, not by building
its matrix. Finite checks do not prove the universal obstruction, the
cofinal exclusion, or an arbitrary-word selector. Their proofs are on
the owning page.
"""

from __future__ import annotations

from fractions import Fraction
from functools import reduce
from itertools import pairwise
from math import comb, gcd

from flint import ctx, fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1


def require(ok: bool, message: str) -> None:
    """Report structural failures even under python -O."""
    if not ok:
        raise ValueError(message)


def valuation(value: int, prime: int) -> int:
    """Refuse zero instead of assigning it a finite valuation."""
    require(value != 0, 'valuation of zero')
    value = abs(value)
    answer = 0
    while value % prime == 0:
        value //= prime
        answer += 1
    return answer


def crossing_word(order: int) -> list[int]:
    """Euler circuit of the explicit balanced directed multigraph."""
    edges = {}
    for height in range(1, order + 2):
        count = comb(order, height - 1)
        edges[height - 1, height] = count
        edges[height, height - 1] = count
    stack, circuit = [0], []
    while stack:
        vertex = stack[-1]
        following = next(
            (j for j in (vertex + 1, vertex - 1) if edges.get((vertex, j), 0)),
            None,
        )
        if following is None:
            circuit.append(stack.pop())
        else:
            edges[vertex, following] -= 1
            stack.append(following)
    vertices = circuit[::-1]
    return [int(b > a) for a, b in pairwise(vertices)]


def prefix(bits: list[int]) -> list[int]:
    """Include c_M, which controls the omitted literal tail."""
    coefficients = [1]
    for bit in bits:
        coefficients.append(coefficients[-1] << bit)
    return coefficients


def gaussian_evaluation(coefficients: list[int]) -> tuple[int, int, int]:
    """Return exact real numerator, imaginary numerator and denominator."""
    real, imaginary, denominator = 0, 0, 1
    for coefficient in reversed(coefficients):
        real, imaginary = (
            real - imaginary + 2 * denominator * coefficient,
            real + imaginary,
        )
        denominator *= 2
    return real, imaginary, denominator


def at(coefficients: list[int], point: Fraction) -> Fraction:
    """Evaluate a polynomial exactly by Horner's rule."""
    result = Fraction(0)
    for coefficient in reversed(coefficients):
        result = result * point + coefficient
    return result


def homogeneous(coefficients: list[int], x: int, den: int, degree: int) -> int:
    """Evaluate the common-degree homogenization without rational division."""
    result, power = 0, 1
    for index in range(degree, -1, -1):
        value = coefficients[index] if index < len(coefficients) else 0
        result = result * x + value * power
        power *= den
    return result


def window(order: int, exponent: int) -> tuple[list[int], list[int], int, int]:
    """Build the period and its order-M test window."""
    period = [bit for bit in crossing_word(order) for _ in range(4 * 3**exponent)]
    length = 8 * len(period) // 3
    bits = [period[j % len(period)] for j in range(length)]
    return period, bits, length, length - len(period)


def kernel_matrix(
    bits: list[int], degree_extra: int = 0
) -> tuple[list[list[int]], list[int]]:
    """Build the normalized contact matrix and top-coefficient functional."""
    length, ell = len(bits), 5 * len(bits) // 8 + degree_extra
    u, r = ell + 1, length - ell - 1
    require(r > 0, 'degree leaves no first kernel row')
    c = prefix(bits)
    matrix = [[c[u + h - j] // c[u - j] for j in range(u)] for h in range(r)]
    return matrix, [bits[ell - j] for j in range(u)]


def smith_valuations(rows: list[list[int]], precision: int) -> list[int]:
    """Local Smith pivots; insufficient precision is an error, never a result.

    A pivot of minimum 3-valuation divides every remaining entry in Z_3.
    Unit row/column elimination isolates it. Modulo 3^precision, every
    pivot below the precision has its true valuation. The rectangular
    matrices tested here are required to have full row rank.
    """
    modulus = 3**precision
    a = [[x % modulus for x in row] for row in rows]
    nr, nc = len(a), len(a[0])
    require(nr <= nc, 'Smith shape')
    values = []
    for k in range(nr):
        best, location = precision, None
        for i in range(k, nr):
            for j in range(k, nc):
                value = precision if a[i][j] == 0 else valuation(a[i][j], 3)
                if value < best:
                    best, location = value, (i, j)
                    if best == 0:
                        break
            if best == 0:
                break
        require(location is not None, 'insufficient Smith precision or rank')
        i, j = location
        a[k], a[i] = a[i], a[k]
        for row in a:
            row[k], row[j] = row[j], row[k]
        power = 3**best
        unit_inverse = pow(a[k][k] // power, -1, modulus // power)
        for i in range(k + 1, nr):
            require(a[i][k] % power == 0, 'nonminimal Smith pivot')
            factor = (a[i][k] // power * unit_inverse) % (modulus // power)
            for j in range(k + 1, nc):
                a[i][j] = (a[i][j] - factor * a[k][j]) % modulus
            a[i][k] = 0
        for j in range(k + 1, nc):
            a[k][j] = 0
        values.append(best)
    return values


def image_valuation(bits: list[int], precision: int = 16, degree_extra: int = 0) -> int:
    """Use determinantal divisors to value the true integer image ideal."""
    matrix, functional = kernel_matrix(bits, degree_extra)
    return sum(smith_valuations([*matrix, functional], precision)) - sum(
        smith_valuations(matrix, precision)
    )


def saturated_image(bits: list[int]) -> int:
    """Full integer HNF cross-check, used only on small windows."""
    matrix, functional = kernel_matrix(bits)
    transposed = fmpz_mat(matrix).transpose()
    hermite, change = transposed.hnf(transform=True)
    require(hermite == change * transposed, 'HNF transformation identity')
    require(abs(int(change.det())) == 1, 'HNF not unimodular')
    images = [
        sum(int(change[i, j]) * functional[j] for j in range(change.ncols()))
        for i in range(change.nrows())
        if all(hermite[i, j] == 0 for j in range(hermite.ncols()))
    ]
    require(len(images) == transposed.nrows() - transposed.rank(), 'kernel rank')
    return reduce(gcd, images, 0)


def check_walks(checker: Checker) -> None:
    """Reconstruct crossing multiplicities and exact Gaussian values."""
    for order in range(1, 5):
        word = crossing_word(order)
        height = 0
        downward = [0] * (order + 2)
        strict = True
        for index, bit in enumerate(word):
            if not bit:
                downward[height] += 1
            height += 2 * bit - 1
            if index + 1 < len(word):
                strict = strict and height > 0
        checker.check(
            f'binomial walk m={order}',
            len(word) == 2 ** (order + 1)
            and sum(word) == 2**order
            and height == 0
            and strict
            and downward[1:] == [comb(order, j) for j in range(order + 1)],
        )
        for exponent in (0, 1, 2):
            period, _, length, ell = window(order, exponent)
            coefficients = prefix(period)[:-1]
            real, imaginary, den = gaussian_evaluation(coefficients)
            y = 2 ** (len(period) // len(word) // 2)
            expected = -(y + 1) * (1 - y) ** order
            checker.check(
                f'Gaussian value m={order}, e={exponent}',
                imaginary == 0
                and real == den * expected
                and valuation(expected, 3) == order * (exponent + 1)
                and ell == 5 * length // 8
                and length - ell == len(period),
            )
    word = crossing_word(2)
    changed = word[:]
    changed[2], changed[3] = changed[3], changed[2]
    real, imaginary, den = gaussian_evaluation(
        prefix([b for b in changed for _ in range(12)])[:-1]
    )
    expected = -(65) * (1 - 64) ** 2
    checker.check(
        'changed crossing counts defeat the claimed value',
        imaginary != 0 or real != den * expected,
    )


def check_profiles(checker: Checker) -> None:
    """Check finite image ideals, saturation and degree-band endpoints."""
    for order in (1, 2, 3):
        for exponent in (0, 1):
            _, bits, _, _ = window(order, exponent)
            actual = image_valuation(bits)
            checker.check(
                f'exact local image valuation m={order}, e={exponent}',
                actual == order * (exponent + 1),
            )
            if exponent == 0 and order <= 2:
                ideal = saturated_image(bits)
                checker.check(
                    f'integer-kernel HNF cross-check m={order}',
                    ideal != 0 and valuation(ideal, 3) == actual,
                )
    try:
        smith_valuations([[9]], 2)
    except ValueError:
        insufficient_refused = True
    else:
        insufficient_refused = False
    checker.check('insufficient local precision is refused', insufficient_refused)
    for order in (1, 2, 3):
        _, bits, _, _ = window(order, 1)
        checker.check(
            f'degree-band endpoint delta=T-1, m={order}',
            image_valuation(bits, degree_extra=11) == 2 * order,
        )
    _, bits, _, _ = window(2, 1)
    checker.check(
        'degree-band restriction matters at delta=T',
        image_valuation(bits, degree_extra=12) == 2,
    )


def check_periodic_escape(checker: Checker) -> None:
    """Check contact, sign and the literal cleared approximation error."""
    period, bits, length, _ = window(2, 1)
    p, s = len(period), sum(period)
    numerator = prefix(period)[:-1]
    denominator = [1] + [0] * (p - 1) + [-(1 << s)]
    h = prefix(bits)
    remainder = fmpz_poly(denominator) * fmpz_poly(h[:-1]) - fmpz_poly(numerator)
    checker.check(
        'periodic row: degree, content, height and full contact',
        all(remainder[j] == 0 for j in range(length))
        and fmpz_poly(numerator).gcd(fmpz_poly(denominator)).degree() == 0
        and max(map(abs, numerator + denominator)) == 1 << s,
    )
    depth = 14
    den = 3**depth
    exponent = den.bit_length() - 3
    x, q = 1 << exponent, Fraction(1 << exponent, den)
    u = Fraction(1 << depth, den)
    ph = homogeneous(numerator, x, den, p)
    qh = homogeneous(denominator, x, den, p)
    checker.check('periodic row has the required real sign', ph > 0 and qh > 0)
    for following in (1, 3):
        y = -(1 - u) * at(h[:-1], q) + q**length * h[-1] * following
        form = y.denominator * (den - (1 << depth)) * ph + y.numerator * den * qh
        direct = (
            y.denominator
            * den ** (p + 1)
            * ((1 - u) * at(numerator, q) + y * at(denominator, q))
        )
        error = y + (1 - u) * at(numerator, q) / at(denominator, q)
        checker.check(
            f'literal cleared error, odd continuation {following}',
            form == direct
            and form != 0
            and valuation(form, 2) >= exponent * length
            and error != 0
            and valuation(error.numerator, 2) - valuation(error.denominator, 2)
            == valuation(form, 2) - valuation(qh, 2),
        )


def check_rational_denominator(checker: Checker) -> None:
    """Move a compatible rational seed and check its 3-denominator loss."""
    depth, gap, blocks = 6, 1, 4
    word = ([1] * depth + [0] * gap) * blocks
    carry, ones = 0, 0
    for t, bit in enumerate(word):
        carry = 3**bit * carry + bit * (1 << t)
        ones += bit
    bottom = 5 * 3**7
    modulus = 1 << len(word)
    top = (-bottom * carry * pow(3**ones, -1, modulus)) % modulus
    y = Fraction(top, bottom)
    original_bottom = y.denominator
    original_beta = valuation(original_bottom, 3)
    checker.check('compatible rational seed has a 3-denominator', original_beta > 0)
    for run in range(blocks):
        previous = y
        y = (3**depth * (y + 1) - (1 << depth)) / (1 << (depth + gap))
        remaining = original_bottom // 3 ** min((run + 1) * depth, original_beta)
        checker.check(
            f'moved denominator run {run + 1}',
            remaining % y.denominator == 0 and y.denominator % 2 == 1,
        )
        if previous.denominator % 3:
            difference = y + Fraction(1, 1 << gap)
            checker.check(
                f'rational preceding-run congruence {run + 1}',
                difference.numerator % (3**depth) == 0
                and difference.denominator % 3 != 0,
            )


def check_large_window(checker: Checker) -> None:
    """Check actual plateau placement and strict conservative bit margins."""
    order, exponent, depth, start = 4, 6, 25, 777600
    stretch = 4 * 3**exponent
    period = 2 ** (order + 1) * stretch
    length, ell = 8 * period // 3, 5 * period // 3
    den = 3**depth
    a = den.bit_length() - 3
    plateau_length = 1 << (depth - 6)
    checker.check(
        'large witness fits the actual interior plateau and length rule',
        (stretch, period, length, ell) == (2916, 93312, 248832, 155520)
        and (start + 1).bit_length() - 1 + 6 == depth
        and length == (8 * start + depth - 1) // depth
        and start + length <= 2 * plateau_length - 1
        and order * (exponent + 1) > depth,
    )
    # Replace log_2(3^d) and logarithms of integer factors by strict
    # integer upper bounds. This deliberately forgoes any gcd improvement.
    r, u = length - ell - 1, ell + 1
    c_bits_bound = ell + 1 + 3 * r + 4 * u.bit_length()
    normal_margin = (
        a * length
        - (ell + 1) * den.bit_length()
        - c_bits_bound
        - (2 * u).bit_length()
        - (3 * start + 2)
    )
    period_margin = (
        a * length
        - (period + 1) * den.bit_length()
        - period // 2
        - (2 * (period + 1)).bit_length()
        - (3 * start + 2)
    )
    checker.check(
        'both conservative height margins are strictly positive',
        normal_margin > 0 and period_margin > normal_margin,
    )
    print(
        f'  Conservative margins before the fixed seed constant: '
        f'normalized {normal_margin} bits; periodic {period_margin} bits.'
    )


def main() -> int:
    """Run the same complete finite evidence in default and quick modes."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    check_walks(checker)
    check_profiles(checker)
    check_periodic_escape(checker)
    check_rational_denominator(checker)
    check_large_window(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
