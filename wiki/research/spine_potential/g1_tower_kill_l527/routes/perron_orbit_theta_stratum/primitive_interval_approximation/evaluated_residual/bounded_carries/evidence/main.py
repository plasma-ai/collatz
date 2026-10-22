"""Exact fixed controls for balanced literal models and their limitations.

Balanced digit boundaries, three explicitly constructed finite integer
orbits, three periodic endpoint-carry controls, three dilated rational
functions, and one specified tropical binary sequence. Default and --quick
are identical. No search, external input, cache or file output is used.
"""

from __future__ import annotations

from fractions import Fraction

from flint import ctx, fmpz_poly

from tools import Checker, evidence_parser


def parameters(depth: int) -> tuple[int, int, int, int]:
    """Return the actual integer plateau parameters."""
    modulus = 3**depth
    exponent = modulus.bit_length() - 3
    point_num = 1 << exponent
    return point_num, modulus, modulus - (1 << depth), exponent


def balanced_lift(value: int, point_num: int, modulus: int, degree: int) -> fmpz_poly:
    """Lift one bounded homogeneous value by balanced base-modulus division."""
    if degree < 1 or abs(value) > modulus**degree:
        raise ValueError('homogeneous value outside the specified degree bound')
    powers, inverses = [1], [1]
    inverse = pow(point_num, -1, modulus)
    for _ in range(degree):
        powers.append(powers[-1] * point_num)
        inverses.append(inverses[-1] * inverse % modulus)
    coefficients = [0] * (degree + 1)
    residual = value
    for j in range(degree, 0, -1):
        digit = residual * inverses[j] % modulus
        if digit > modulus // 2:
            digit -= modulus
        coefficients[j] = digit
        residual = (residual - digit * powers[j]) // modulus
    coefficients[0] = residual
    return fmpz_poly(coefficients)


def homogeneous(poly: fmpz_poly, point_num: int, modulus: int, degree: int) -> int:
    """Evaluate at the specified common degree, retaining leading zeros."""
    return sum(
        int(poly[j]) * point_num**j * modulus ** (degree - j) for j in range(degree + 1)
    )


def evaluate(poly: fmpz_poly, point: Fraction) -> Fraction:
    """Exact rational Horner evaluation."""
    value = Fraction(0)
    for coefficient in reversed(poly.coeffs()):
        value = value * point + int(coefficient)
    return value


def height(poly: fmpz_poly) -> int:
    """Coefficient height, including the zero polynomial."""
    return max([0] + [abs(int(coefficient)) for coefficient in poly.coeffs()])


def digit_controls(checks: Checker) -> None:
    """Signed boundaries and the distinction between actual and common degree."""
    for depth in (6, 8, 10, 21, 46):
        point_num, modulus, _, _ = parameters(depth)
        for degree in (1, 2, 3, 8):
            limit = modulus**degree
            values = (-limit, -limit + 1, -modulus, -1, 0, 1, modulus, limit - 1, limit)
            for case, value in enumerate(values):
                poly = balanced_lift(value, point_num, modulus, degree)
                checks.check(
                    f'digits d={depth}, h={degree}, case={case}: identity and bound',
                    homogeneous(poly, point_num, modulus, degree) == value
                    and height(poly) <= (modulus - 1) // 2
                    and (int(poly[0]) - value * pow(modulus, -degree, point_num))
                    % point_num
                    == 0,
                )
    poly = balanced_lift(-729, 128, 729, 3)
    checks.check(
        'digits: wrong homogenizing degree changes the value',
        homogeneous(poly, 128, 729, 3) == -729
        and homogeneous(poly, 128, 729, poly.degree()) != -729,
    )


def integer_orbit(depth: int, bits: list[int], denominator: int) -> list[int]:
    """Construct a finite cylinder, without claiming a small initial height."""
    point_num, modulus, offset, exponent = parameters(depth)
    coefficients = [1]
    for bit in bits:
        if bit not in (0, 1):
            raise ValueError('binary choices required')
        coefficients.append(coefficients[-1] << bit)
    precision = 1 << (exponent * len(bits) + sum(bits) + 1)
    point = point_num * pow(modulus, -1, precision) % precision
    total = 0
    for coefficient in reversed(coefficients[:-1]):
        total = (total * point + coefficient) % precision
    first = (
        -denominator * offset * pow(modulus, -1, precision) * total
        + denominator * pow(point, len(bits), precision) * coefficients[-1]
    ) % precision
    if first > precision // 2:
        first -= precision
    if first % 3 == 0:
        first += precision
    values = [first]
    for bit in bits:
        quotient, remainder = divmod(
            modulus * values[-1] + denominator * offset, point_num << bit
        )
        if remainder:
            raise ValueError('finite cylinder did not give an integer transition')
        values.append(quotient)
    return values


def check_orbit(
    checks: Checker,
    label: str,
    depth: int,
    bits: list[int],
    denominator: int,
    values: list[int],
    degree: int,
) -> tuple[list[fmpz_poly], fmpz_poly, list[fmpz_poly]]:
    """Verify all models and the telescoping carry identity for one orbit."""
    point_num, modulus, offset, _ = parameters(depth)
    num = [
        balanced_lift(-modulus * value, point_num, modulus, degree) for value in values
    ]
    den = balanced_lift(denominator * offset, point_num, modulus, degree)
    checks.check(
        label + ': shared denominator',
        den.degree() == degree
        and den[0] % 2 == 1
        and den[degree] % 3 != 0
        and height(den) <= (modulus - 1) // 2
        and homogeneous(den, point_num, modulus, degree) == denominator * offset,
    )
    for j, (poly, value) in enumerate(zip(num, values, strict=True)):
        checks.check(
            f'{label}: proper numerator {j}',
            poly.degree() == degree - 1
            and poly[degree - 1] % 3 != 0
            and height(poly) <= (modulus - 1) // 2
            and homogeneous(poly, point_num, modulus, degree) == -modulus * value,
        )
    z, linear = fmpz_poly([0, 1]), fmpz_poly([-point_num, modulus])
    carries, coefficients = [], [1]
    for j, bit in enumerate(bits):
        dividend = num[j] - den - (1 << bit) * z * num[j + 1]
        carry, remainder = divmod(dividend, linear)
        top = int(den[degree])
        expected = 0 if bit == 0 or top % 2 == 0 else -(1 if top > 0 else -1)
        checks.check(
            f'{label}: integer transition and carry {j}',
            (point_num << bit) * values[j + 1]
            == modulus * values[j] + denominator * offset
            and (values[j] + denominator) % (1 << (depth + 1)) == 1 << depth
            and not remainder
            and carry.degree() <= degree - 1
            and height(carry) <= 2
            and carry[degree - 1] == expected,
        )
        carries.append(carry)
        coefficients.append(coefficients[-1] << bit)
    weighted = sum(
        (coefficients[j] * z**j * carry for j, carry in enumerate(carries)), fmpz_poly()
    )
    checks.check(
        label + ': telescoping identity',
        den * fmpz_poly(coefficients[:-1]) - num[0]
        == -linear * weighted - coefficients[-1] * z ** len(bits) * num[-1],
    )
    checks.check(
        label + ': a unit mutation breaks divisibility',
        (num[0] - den - (1 << bits[0]) * z * num[1] + 1) % linear != 0,
    )
    return num, den, carries


def orbit_controls(checks: Checker) -> None:
    """Three nonperiodic finite cylinders and all endpoint-carry signs."""
    cases = (
        (6, [0, 1, 1, 0], 1),
        (10, [1, 0, 0, 1, 0, 1, 1], 5),
        (21, [1, 0, 1, 1, 0, 0, 0, 1, 0, 1], 7),
    )
    for depth, bits, denominator in cases:
        values = integer_orbit(depth, bits, denominator)
        modulus, degree = 3**depth, 2
        target = modulus * max([denominator] + [abs(value) for value in values])
        while modulus**degree < target:
            degree += 1
        check_orbit(
            checks, f'finite d={depth}', depth, bits, denominator, values, degree
        )

    for bit, degree in ((0, 2), (1, 2), (1, 4)):
        point_num, modulus, offset, _ = parameters(6)
        value = Fraction(-offset, modulus - (point_num << bit))
        num, den, carries = check_orbit(
            checks,
            f'periodic b={bit}, h={degree}',
            6,
            [bit] * 20,
            value.denominator,
            [value.numerator] * 21,
            degree,
        )
        if bit == 0:
            checks.check(
                'canonical contact failure: exact polynomials and nonzero carry',
                num[0] == fmpz_poly([-63, 364])
                and den == fmpz_poly([65, -302, -364])
                and all(carry == 1 for carry in carries)
                and den[0] - num[0][0] == 128,
            )
        else:
            checks.check(
                f'periodic h={degree}: nonzero top carry has the required sign',
                carries[0][degree - 1] == (-1 if degree == 2 else 1),
            )


def dilation_controls(checks: Checker) -> None:
    """Test one explicit family, with its actual first forbidden ratio."""
    z = fmpz_poly([0, 1])
    t = 2 * z * z
    left = sum((t**j for j in range(17)), fmpz_poly())
    right = sum((t**j for j in range(18)), fmpz_poly())
    num = (1 + z) * left * right + z * t**16 * right + z * t**17 * left
    den = (1 - t) * left * right
    for dilation, depth in ((1, 8), (2, 10), (5, 21)):
        expanded_num = sum((z**j for j in range(dilation)), fmpz_poly()) * num(
            z**dilation
        )
        expanded_den = den(z**dilation)
        count = 611 * dilation
        values = []
        for j in range(count + 1):
            base, _ = divmod(j, dilation)
            half, odd = divmod(base, 2)
            pulse = int((half + 1) % 17 == 0) + int((half + 1) % 18 == 0)
            values.append((1 << half) * (1 + odd * pulse))
        label = f'dilation T={dilation}'
        checks.check(
            label + ': reduced degree and fixed height',
            expanded_num.gcd(expanded_den) == 1
            and expanded_den.degree() == 68 * dilation
            and expanded_num.degree() == 68 * dilation - 1
            and max(height(expanded_num), height(expanded_den)) == 3 * (1 << 33),
        )
        residual = expanded_den * fmpz_poly(values) - expanded_num
        checks.check(
            label + ': exact contact and first failure',
            all(values[j + 1] in (values[j], 2 * values[j]) for j in range(count - 1))
            and values[count] == 3 * values[count - 1]
            and not any(residual[j] for j in range(count + 1))
            and count > 8 * expanded_den.degree(),
        )
        corrupted = values.copy()
        corrupted[-1] = 2 * corrupted[-2]
        checks.check(
            label + ': replacing the first forbidden ratio breaks the identity',
            (expanded_den * fmpz_poly(corrupted) - expanded_num)[count] != 0,
        )
        point_num, modulus, _, _ = parameters(depth)
        point = Fraction(point_num, modulus)
        value = evaluate(expanded_num, point) / evaluate(expanded_den, point)
        checks.check(
            label + ': bounded positive real value', 1 <= value < 1 / (1 - 2 * point)
        )


def divided_series_control(checks: Checker) -> None:
    """Cheap determinant division changes the series and its denominator."""
    z = fmpz_poly([0, 1])
    linear = 729 * z - 128
    model_num = -63 + 364 * z
    model_den = 65 - 302 * z - 364 * z**2
    count = 6
    prefix = sum((z**j for j in range(count)), fmpz_poly())
    nums = (fmpz_poly([1]), 1 + linear * z ** (count - 1))
    dens = (1 - z, 1 - z + linear * z ** (count - 1))
    quotients = []
    for i, (num, den) in enumerate(zip(nums, dens, strict=True)):
        quotient, remainder = divmod(model_den * num - model_num * den, linear)
        input_residual = den * prefix - num
        output_residual = quotient + den * prefix
        checks.check(
            f'divided series row {i}: both contact identities and small quotient',
            not remainder
            and not any(input_residual[j] for j in range(count))
            and not any(output_residual[j] for j in range(count))
            and quotient.degree() <= count + 1
            and height(quotient) < 6 * max(height(num), height(den)),
        )
        quotients.append(quotient)
    point = Fraction(128, 729)
    determinant = nums[0] * dens[1] - nums[1] * dens[0]
    transformed = -quotients[0] * dens[1] + quotients[1] * dens[0]
    checks.check(
        'divided series: one determinant root removed',
        determinant == linear * z**count
        and evaluate(determinant, point) == 0
        and transformed == -model_den * z**count
        and evaluate(transformed, point) != 0,
    )
    checks.check(
        'divided series: finite carry denominator differs from the literal denominator',
        evaluate(prefix, point).denominator == 729 ** (count - 1)
        and Fraction(-665, 729)
        * evaluate(model_num, point)
        / evaluate(model_den, point)
        == Fraction(-665, 601),
    )


def tropical_controls(checks: Checker) -> None:
    """A specified binary word satisfies a weak valuation test, not a row."""
    spikes = {9, 27, 81}
    valuations = [
        j // 2 + (int(j // 2 in spikes) if j % 2 == 0 else 1) for j in range(200)
    ]

    def minimum_twice(data: list[int]) -> bool:
        for j in range(len(data) - 4):
            terms = (2 + data[j], 1 + data[j + 2], data[j + 4])
            if terms.count(min(terms)) < 2:
                return False
        return True

    checks.check(
        'tropical: binary slopes and repeated minimum',
        valuations[0] == 0
        and all(valuations[j + 1] - valuations[j] in (0, 1) for j in range(199))
        and minimum_twice(valuations),
    )
    lowered = valuations.copy()
    lowered[54] -= 1
    checks.check('tropical: the raised entry is not minimal', minimum_twice(lowered))
    corrupted = valuations.copy()
    corrupted[20] += 1
    checks.check(
        'tropical: adjacent raised entries break the test', not minimum_twice(corrupted)
    )
    values = [1 << value for value in valuations]
    residual = fmpz_poly([1, 0, 2, 0, 4]) * fmpz_poly(values)
    checks.check(
        'tropical: the exact recurrence does not vanish',
        all(residual[j] > 0 for j in range(4, len(values))),
    )


def constrained_return_controls(checks: Checker) -> None:
    """Check the priced return identity and its precise nonvanishing gap."""

    def ceil_root(value: int, power: int) -> int:
        lower, upper = 0, 1 << ((value.bit_length() + power - 1) // power)
        while upper - lower > 1:
            middle = (upper + lower) // 2
            if middle**power >= value:
                upper = middle
            else:
                lower = middle
        return upper

    for columns, rows, entry_bound in ((3, 1, 2), (5, 2, 7), (2, 0, 3), (4, 3, 1)):
        target = (2 * columns * entry_bound + 1) ** rows
        bound = ceil_root(target, columns - rows)
        checks.check(
            f'pigeonhole n={columns}, m={rows}: exact rounded bound',
            (bound - 1) ** (columns - rows) < target <= bound ** (columns - rows)
            and (bound + 1) ** columns
            > (2 * columns * entry_bound * bound + 1) ** rows,
        )

    z = fmpz_poly([0, 1])
    linear = 729 * z - 128
    model_num = -63 + 364 * z
    model_den = 65 - 302 * z - 364 * z**2
    point = Fraction(128, 729)
    count, r = 20, 10
    prefix = sum((z**j for j in range(count)), fmpz_poly())
    v, w = 1 - z, linear
    columns, rows, entry_bound = r + 1, count - r - 2, 729 * 2 ** (count + 2)
    bound = ceil_root((2 * columns * entry_bound + 1) ** rows, columns - rows)
    num, den = model_num * v - w, model_den * v
    carry_residual = linear * v * prefix - w
    original_residual = den * prefix - num
    checks.check(
        'constrained return: cheap contact with zero literal numerator',
        columns > rows
        and r + 2 < count
        and height(v) <= bound
        and height(w) <= columns * entry_bound * bound
        and not any(carry_residual[j] for j in range(count))
        and not any(original_residual[j] for j in range(count))
        and num == model_den
        and evaluate(w, point) == 0,
    )
    checks.check(
        'constrained return: exact common-factor identity and mutation',
        (1 - z) * w == linear * v and ((linear * v * prefix - (w + 1))[0] != 0),
    )

    count = 6
    prefix = sum((z**j for j in range(count)), fmpz_poly())
    product = linear * prefix
    w = fmpz_poly([product[j] for j in range(count)])
    num, den = model_num - w, model_den
    residual = den * prefix - num
    degree = max(num.degree(), den.degree())
    cleared = 601 * 665 * homogeneous(num, 128, 729, degree) - 665 * 729 * homogeneous(
        den, 128, 729, degree
    )
    checks.check(
        'constrained return: nonzero numerator at the larger degree',
        not any(residual[j] for j in range(count))
        and evaluate(w, point) == -729 * point**count
        and cleared == 601 * 665 * 128**count
        and degree == count - 1 > 5 * count // 8,
    )
    checks.check(
        'constrained return: exact literal cancellation and precision',
        cleared == -601 * 665 * homogeneous(w, 128, 729, degree)
        and cleared % (1 << (7 * count + 1)) == 1 << (7 * count),
    )


def degree_controls(checks: Checker) -> None:
    """Check the eventual price at two sizes without constructing their words."""
    for n in (1024, 2048):
        start, depth = 1 << n, n + 6
        count = (16 * start + depth - 1) // depth
        log_lower = (3**depth).bit_length() - 1
        # H_0<=2^20*2^(3k+2); log_2(3H_0)<3k+24.
        numerator = 3 * start + 3 * count + 24
        degree_upper = 2 + (numerator + log_lower - 1) // log_lower
        checks.check(
            f'degree n={n}: window fits and common degree is below M/8',
            count < start and 8 * degree_upper < count,
        )
        cap = 5 * count // 8
        r = cap - degree_upper
        columns, rows = r + 1, count - r - 2
        slack = columns - rows
        checks.check(
            f'degree n={n}: constrained carry system has positive dimension',
            0 <= r <= count - 2 and slack > 0,
        )
        if slack <= 0:
            continue
        log_modulus_upper = log_lower + 1
        log_entry_upper = log_modulus_upper + count + 2
        log_base_upper = 2 + columns.bit_length() + log_entry_upper
        log_bound_upper = 1 + (rows * log_base_upper + slack - 1) // slack
        log_w_upper = columns.bit_length() + log_entry_upper + log_bound_upper
        log_height_upper = (
            1
            + max(
                (degree_upper + 1).bit_length() + log_modulus_upper,
                columns.bit_length() + log_entry_upper,
            )
            + log_bound_upper
        )
        checks.check(
            f'degree n={n}: return height and literal price fit',
            4 * log_height_upper < count * log_lower
            and (log_modulus_upper - 3) * count
            > cap * log_modulus_upper + 20 + log_modulus_upper + log_w_upper + 1,
        )
        required_w_log_lower = (
            (log_modulus_upper - 3) * count - (r + 1) * log_modulus_upper - 1
        )
        checks.check(
            f'degree n={n}: a nonzero carry numerator exceeds both height allowances',
            required_w_log_lower > log_w_upper
            and 4 * required_w_log_lower > count * log_modulus_upper,
        )


def coefficient_selection_controls(checks: Checker) -> None:
    """Check endpoint limitations on two exact binary two-run families."""
    z = fmpz_poly([0, 1])
    cases = ((64, 10, 11, 13), (1928, 17, 361, 362))
    for count, depth, ones, zeros in cases:
        period, extra = ones + zeros, zeros - ones
        cap = count - period
        point_num, modulus, _, exponent = parameters(depth)
        point = Fraction(point_num, modulus)
        linear = modulus * z - point_num
        false_factor = modulus * z - 2 * point_num
        values = [1]
        for j in range(count):
            values.append(values[-1] << int(j % period < ones))
        model_num = fmpz_poly(values[:period])
        model_den = 1 - (1 << ones) * z**period
        residual_poly = z**extra - (1 << ones)
        scale_exponent = ones * ((count + ones + extra + 1) // period)
        scalar = 1 << scale_exponent
        dividend = (
            z ** (count + extra - 1)
            * (1 - z)
            * (1 - 2 * z)
            * (1 + (1 << ones) * z**ones)
        )
        reduced = [0] * period
        for j, coefficient in enumerate(dividend.coeffs()):
            reduced[j % period] += int(coefficient) << (
                scale_exponent - ones * (j // period)
            )
        den = fmpz_poly(reduced)
        num, remainder = divmod(
            den * model_num - scalar * z**count * residual_poly, model_den
        )
        prefix = fmpz_poly(values[:count])
        contact = den * prefix - num
        label = f'endpoint M={count}, d={depth}'
        checks.check(
            label + ': integral affordable residual pair',
            not remainder
            and max(num.degree(), den.degree()) == cap + extra
            and not any(contact[j] for j in range(count))
            and model_num * den - num * model_den == scalar * z**count * residual_poly
            and max(height(num), height(den))
            <= 6 * scalar * (1 + (1 << ones)) * (1 << (cap + extra)),
        )
        primitive = false_factor * residual_poly
        first_num, first_den = false_factor * model_num, false_factor * model_den
        checks.check(
            label + ': both endpoint divisibilities with nonzero evaluation',
            primitive.content() == 1
            and primitive[0] == 1 << (exponent + ones + 1)
            and primitive[primitive.degree()] == modulus
            and evaluate(primitive, point)
            == -point_num * evaluate(residual_poly, point)
            and evaluate(primitive, point) != 0
            and first_num * den - num * first_den == scalar * z**count * primitive,
        )
        collapsed_num, collapsed_den = (
            num + linear * model_num,
            den + linear * model_den,
        )
        checks.check(
            label + ': a deliberately collapsed pair is not a uniform obstruction',
            collapsed_num * den - num * collapsed_den
            == scalar * z**count * linear * residual_poly
            and evaluate(collapsed_num, point) == evaluate(num, point)
            and evaluate(collapsed_den, point) == evaluate(den, point)
            and (evaluate(num, point) != 0 or evaluate(den, point) != 0)
            and primitive.gcd(residual_poly) == residual_poly,
        )
        row_cap = cap + extra
        normalization = 1 << row_cap
        rows = (
            (model_num, model_den),
            (num, den),
            (first_num, first_den),
            (collapsed_num, collapsed_den),
        )
        checks.check(
            label + ': normalized integer rows and coefficient allowance',
            all(
                normalization
                * row_den[j]
                % (values[row_cap + 1] // values[row_cap + 1 - j])
                == 0
                for _, row_den in rows
                for j in range(row_cap + 1)
            )
            and 4
            * max(
                (normalization * max(height(row_num), height(row_den))).bit_length()
                for row_num, row_den in rows
            )
            < count * (modulus.bit_length() - 1),
        )
        if count == 1928:
            start = 1 << 11
            checks.check(
                label + ': actual longer window fits its plateau',
                depth == 11 + 6
                and count == (16 * start + depth - 1) // depth
                and count < start
                and cap == 5 * count // 8,
            )

    count, removed, gap = 32, 2, 4
    den = 1 - z**gap
    num = sum((z**j for j in range(gap)), fmpz_poly())
    point_num, modulus, _, _ = parameters(10)
    point = Fraction(point_num, modulus)
    contact = count - removed
    weight = sum(Fraction(abs(int(den[j])), 1 << j) for j in range(den.degree() + 1))
    relative = (
        abs(evaluate(den, point)) * (1 - 2 * point) / (weight * (2 * point) ** contact)
    )
    checks.check(
        'gap row: retained contact and signed relative-width bound',
        not any(((1 - z) * num - den)[j] for j in range(gap + 1))
        and relative > 1 << (contact - 3)
        and (1 << 10) * relative / (1 + relative) > 5,
    )


def main() -> int:
    """Run the fixed exact domain with one arithmetic thread."""
    evidence_parser(__doc__ or '').parse_args()
    ctx.threads = 1
    checks = Checker()
    digit_controls(checks)
    orbit_controls(checks)
    dilation_controls(checks)
    divided_series_control(checks)
    tropical_controls(checks)
    constrained_return_controls(checks)
    degree_controls(checks)
    coefficient_selection_controls(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
