"""Check selective weighted divisions and the large-literal conductor controls.

All arithmetic assertions are exact. The finite controls test the displayed
constructions, not a uniform binary supplier. The all-row lower bounds and
quadratic propagation conclusions also require their owning prose proofs.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations, product
from math import gcd

from flint import ctx, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
Z = fmpz_poly([0, 1])
Row = tuple[fmpz_poly, fmpz_poly]


def require(checks: Checker, name: str, condition: bool) -> None:
    """Stop on a failed prerequisite, including under optimized Python."""
    if not checks.check(name, condition):
        raise RuntimeError(name)


def maximum(poly: fmpz_poly) -> int:
    """Return the maximum absolute coefficient."""
    return max((abs(int(c)) for c in poly), default=0)


def one_norm(poly: fmpz_poly) -> int:
    """Return the sum of absolute coefficients."""
    return sum(abs(int(c)) for c in poly)


def add(v: Row, w: Row) -> Row:
    """Add two polynomial contact rows."""
    return v[0] + w[0], v[1] + w[1]


def multiply(f: fmpz_poly, v: Row) -> Row:
    """Multiply both coordinates by an integer polynomial."""
    return f * v[0], f * v[1]


def determinant(v: Row, w: Row) -> fmpz_poly:
    """Return the oriented minor of two contact rows."""
    return v[0] * w[1] - v[1] * w[0]


def at(poly: fmpz_poly, q: Fraction) -> Fraction:
    """Evaluate an integer polynomial at a rational point exactly."""
    result = Fraction(0)
    for c in reversed(list(poly)):
        result = result * q + int(c)
    return result


def homogeneous(poly: fmpz_poly, degree: int, x: int, den: int) -> int:
    """Return den**degree times poly(x/den), without growing Fractions."""
    result, power = 0, 1
    for j in range(degree, -1, -1):
        result = result * x + int(poly[j]) * power
        power *= den
    return result


def exact_divide(
    checks: Checker, name: str, poly: fmpz_poly, divisor: fmpz_poly
) -> fmpz_poly:
    """Check exact integer polynomial division and return its quotient."""
    quotient, remainder = divmod(poly, divisor)
    require(checks, name, not remainder)
    return quotient


def root_order(poly: fmpz_poly, root: fmpz_poly) -> int:
    """Count the multiplicity of a primitive linear factor."""
    if not poly:
        raise ValueError('root order needs a nonzero polynomial')
    order = 0
    while True:
        quotient, remainder = divmod(poly, root)
        if remainder:
            return order
        poly = quotient
        order += 1


def valuation_two(value: int) -> int:
    """Return the exponent of two in a nonzero integer."""
    if not value:
        raise ValueError('2-adic valuation needs a nonzero integer')
    value = abs(value)
    return (value & -value).bit_length() - 1


def weighted_height(
    checks: Checker, label: str, row: Row, c: list[int], cap: int, contact: int
) -> int:
    """Check membership and return the actual integer weight height."""
    weights = [
        Fraction(int(row[1][j]) * c[cap + 1 - j], c[cap + 1]) for j in range(cap + 1)
    ]
    residual = row[1] * fmpz_poly(c[:contact]) - row[0]
    require(
        checks,
        label + ' cap, contact and integer weights',
        max(poly.degree() for poly in row) <= cap
        and all(a.denominator == 1 for a in weights)
        and all(not residual[j] for j in range(contact)),
    )
    return max(abs(a.numerator) for a in weights)


def several_row_controls(checks: Checker) -> None:
    """Test useful three-row relations and every contracting division."""
    for p, d, mu in product((5, 7, 9), (6, 8, 12), (1, 2, 3)):
        contact, cap = 2 * p, p + mu
        den = 3**d
        x = 1 << (den.bit_length() - 3)
        q, root = Fraction(x, den), den * Z - x
        c = [1 if j < p else 2 for j in range(max(contact, cap + 2))]
        v = (fmpz_poly([1] * p), 1 - 2 * Z**p)
        w = (1 + Z**p, 1 - Z)
        label = f'three rows p={p}, d={d}, mu={mu}'
        require(
            checks, label + ' base determinant', determinant(v, w) == 2 * Z**contact
        )
        big = den ** (2 * mu)
        scales, masks = (big, big + 1, 2 * big + 1), (1, 1, 3)
        rows = [
            multiply(
                fmpz_poly([2]),
                add(multiply(fmpz_poly([a]), v), multiply(b * root**mu, w)),
            )
            for a, b in zip(scales, masks, strict=True)
        ]
        heights = [
            weighted_height(checks, f'{label} row {i}', row, c, cap, contact)
            for i, row in enumerate(rows)
        ]
        require(
            checks,
            label + ' supplied-list minimum root order',
            min(
                root_order(determinant(rows[i], rows[j]), root)
                for i, j in combinations(range(3), 2)
            )
            == mu,
        )
        values = [at(row[1], q) for row in rows]
        eta = [
            at(
                exact_divide(
                    checks,
                    f'{label} leading minor {i}',
                    determinant(rows[0], row),
                    Z**contact * root**mu,
                ),
                q,
            )
            for i, row in enumerate(rows)
        ]
        require(
            checks,
            label + ' relation selects the leading minor',
            values[0] + values[1] - values[2] == 0 and eta[0] + eta[1] - eta[2] != 0,
        )
        checks.check(
            label + ' every two-row constant coefficient relation is large',
            all(
                gcd(scales[i], scales[j]) == 1 and scales[i] + scales[j] >= 2 * big + 1
                for i, j in combinations(range(3), 2)
            ),
        )
        combined = add(add(rows[0], rows[1]), multiply(fmpz_poly([-1]), rows[2]))
        require(
            checks,
            label + ' exact three-row cancellation',
            combined == multiply(-2 * root**mu, w),
        )
        current = combined
        last_height = sum(heights)
        for step in range(mu):
            require(
                checks,
                f'{label} zero evaluation {step}',
                at(current[0], q) == at(current[1], q) == 0,
            )
            current = tuple(
                Z
                * exact_divide(
                    checks, f'{label} integral division {step}/{i}', poly, root
                )
                for i, poly in enumerate(current)
            )
            height = weighted_height(
                checks, f'{label} division {step}', current, c, cap, contact
            )
            require(
                checks,
                f'{label} weighted contraction {step}',
                height * (den - 2 * x) <= last_height,
            )
            checks.check(
                f'{label} exact order decrease {step}',
                root_order(determinant(rows[0], current), root) == mu - step - 1,
            )
            last_height = height
        checks.check(
            label + ' terminal independence and height',
            current == multiply(-2 * Z**mu, w)
            and at(determinant(rows[0], current), q) != 0
            and last_height <= max(heights),
        )
        checks.check(
            label + ' full-span scope has cheap bounded model',
            0 < at(v[0], q) / at(v[1], q) < 2,
        )


def binary_overlaps_and_budget(checks: Checker) -> None:
    """Test the common ordered bit and the complete conditional price."""
    contact, cap = 9, 5
    q = Fraction(128, 729)
    for bits in product((0, 1), repeat=contact - 1):
        c = [1]
        for bit in bits:
            c.append(c[-1] * 2**bit)
        r = contact - cap - 1
        matrix = [
            [Fraction(c[cap + 1 + h - j], c[cap + 1 - j]) for j in range(cap + 1)]
            for h in range(r)
        ]
        ee = [Fraction(c[cap + 1], c[cap + 1 - j]) * q**j for j in range(cap + 1)]
        ff = [
            ee[j] * sum(c[t] * q**t for t in range(cap - j + 1)) for j in range(cap + 1)
        ]
        checks.check(
            f'binary overlap {bits}',
            all(
                all(
                    matrix[h + 1][j + 1] == 2 ** bits[cap - j] * matrix[h][j]
                    for h in range(r - 1)
                )
                and ee[j + 1] == 2 ** bits[cap - j] * q * ee[j]
                and ff[j + 1]
                == 2 ** bits[cap - j] * q * ff[j] - c[cap + 1] * q ** (cap + 1)
                for j in range(cap)
            ),
        )
    for n in range(9, 81):
        contact, d = 2**n, n + 6
        r = (7 * contact + d - 1) // d
        width = contact - r
        log_width = (width - 1).bit_length()
        defect = Fraction(r * log_width + r * (r - 1) // 2, contact)
        prefix = Fraction(2 * contact + width + log_width, 2)
        checks.check(
            f'complete descent budget n={n}',
            prefix + defect * Fraction(d * d, 16) < 4 * contact,
        )


def conductor_control(checks: Checker, n: int, balanced: bool) -> None:
    """Reconstruct a proper full-module control and its genuine past."""
    contact, d = 2**n, n + 6
    r = (7 * contact + d - 1) // d
    cap = contact - r - 1
    p = contact // 2 if balanced else r + 5
    den = 3**d
    x = 1 << (den.bit_length() - 3)
    f0, hops = den - 2**d, contact // (16 * d)
    old_d = d - 1
    old_den = 3**old_d
    old_x = 1 << (old_den.bit_length() - 3)
    old_f0 = old_den - 2**old_d
    past_modulus = old_den**hops
    inverse_x = pow(old_x, -1, past_modulus)
    residue = (
        -old_f0
        * pow(f0, -1, past_modulus)
        * sum(old_den**j * pow(inverse_x, j + 1, past_modulus) for j in range(hops))
    ) % past_modulus
    k0 = residue + past_modulus * (
        (pow(den, -1, x) - residue) * pow(past_modulus, -1, x) % x
    )
    modulus, target = x * past_modulus, 1 << (2 * contact)
    multiple = (f0 * k0 + target + f0 * modulus - 1) // (f0 * modulus)
    kval = k0 - multiple * modulus
    xi = -f0 * kval
    label = f'conductor n={n}, p={p}'
    require(
        checks,
        label + ' actual CRT and literal interval',
        0 <= k0 < modulus
        and k0 % past_modulus == residue
        and (den * kval - 1) % x == 0
        and kval < 0
        and target <= xi < target + f0 * modulus < 2 * target,
    )
    require(
        checks,
        label + ' anchor depth and 3-unit',
        valuation_two(xi + 1) == d and gcd(xi, 3) == 1,
    )
    current = xi
    gap = old_x.bit_length() - 1 - old_d
    for step in range(hops):
        previous, remainder = divmod(old_x * current - old_f0, old_den)
        require(
            checks,
            f'{label} preceding anchor {step}',
            remainder == 0 and previous > 0 and valuation_two(previous + 1) == old_d,
        )
        even_exit = old_den * (previous + 1) // 2**old_d - 1
        require(
            checks,
            f'{label} exact shortcut block {step}',
            valuation_two(even_exit) == gap and even_exit // 2**gap == current,
        )
        current = previous
    kappa = den * ((den * kval - 1) // x)
    root = den * Z - x
    b = 1 - Z**p
    a = b + Z * root
    quotient, remainder = divmod(Z ** (contact - 1), b)
    v, w = (a, b), (remainder - Z * root * quotient, remainder)

    def transform(row: Row) -> Row:
        numerator = row[0] + kappa * Z * row[1]
        return numerator, row[1] + Z * root * numerator

    model, companion = transform(v), transform(w)
    require(
        checks,
        label + ' exact determinant and contact witness',
        determinant(model, companion) == Z**contact * root
        and model[0][0] == model[1][0] == 1,
    )
    checks.check(
        label + ' first coefficient fails binary condition',
        model[0][1] - model[1][1] == kappa < 0,
    )
    require(
        checks,
        label + ' proper paid model and companion',
        model[0].degree() < model[1].degree() == p + 3
        and companion[0].degree() < companion[1].degree() == contact - p + 3
        and max(p + 3, contact - p + 3) <= cap
        and max(map(maximum, model + companion)) < 2 ** (5 * contact // 2),
    )
    for index, row in enumerate((model, companion)):
        degree = max(poly.degree() for poly in row)
        ph, qh = (homogeneous(poly, degree, x, den) for poly in row)
        checks.check(
            f'{label} exact common literal value {index}',
            qh != 0 and ph == den * kval * qh and f0 * ph + den * xi * qh == 0,
        )
    supply = one_norm(model[0]) + one_norm(model[1])
    conductor = den**p - x**p
    error_degree = cap + p + 3 - contact
    lower = Fraction((den - x) * conductor, supply * den ** (error_degree + 1))
    checks.check(
        label + ' conductor coprime to evaluation numerator and denominator',
        gcd(conductor, x * den) == 1,
    )
    checks.check(
        label + ' every independent row costs above full cube',
        lower > 2 ** (6 * contact),
    )
    checks.check(
        label + ' affordable independent shifts have defect six',
        2 * cap + 2 - contact - ((cap - (p + 3) + 1) + (cap - (contact - p + 3) + 1))
        == 6,
    )
    if balanced:
        checks.check(
            label + ' untransformed row-reduced degrees',
            max(poly.degree() for poly in v) == p
            and max(poly.degree() for poly in w) == p + 1
            and v[0][p] * w[1][p + 1] - v[1][p] * w[0][p + 1] != 0,
        )
    # Check the low-degree comparison by a determinant identity, avoiding
    # enormous Taylor coefficients in this explicitly nonbinary family.
    low_model = transform((1 + Z * root, fmpz_poly([1])))
    checks.check(
        label + ' exact low-degree prefix identity',
        determinant(model, low_model) == Z ** (p + 1) * root
        and low_model[0].degree() <= 5
        and low_model[1].degree() <= 5,
    )
    print(
        f'    M={contact}; prior blocks={hops}; literal bits={xi.bit_length()}; '
        f'input bits={max(map(maximum, model + companion)).bit_length()}; '
        f'conservative lower-price bits='
        f'{lower.numerator.bit_length() - lower.denominator.bit_length() - 1}; '
        f'full budget bits={6 * contact}'
    )


def triangular_coefficients(
    c: list[int], x: int, den: int
) -> tuple[list[int], list[int]]:
    """Compute f=H/(1-zR H) and T=f-(1+zR) to the available order."""
    values = [1]
    for n in range(1, len(c)):
        value = c[n] - x * sum(c[j] * values[n - 1 - j] for j in range(n))
        if n >= 2:
            value += den * sum(c[j] * values[n - 2 - j] for j in range(n - 1))
        values.append(value)
    upper = values.copy()
    upper[0] -= 1
    if len(upper) >= 2:
        upper[1] += x
    if len(upper) >= 3:
        upper[2] -= den
    return values, upper


def triangular_repair_controls(checks: Checker) -> None:
    """Test the forced coefficient cost when the lower shear stays fixed."""
    prefixes = list(product((0, 1), repeat=8))
    prefixes.extend(((0,) * 256, (1,) * 256, (0, 1) * 128))
    den, x = 3**6, 128
    root = den * Z - x
    for index, bits in enumerate(prefixes):
        c = [1]
        for bit in bits:
            c.append(c[-1] * 2**bit)
        values, upper = triangular_coefficients(c, x, den)
        h, f = fmpz_poly(c), fmpz_poly(values)
        residual = f * (1 - Z * root * h) - h
        checks.check(
            f'triangular repair prefix {index}: inverse and every forced coefficient',
            all(not residual[j] for j in range(len(c)))
            and all(
                abs(values[j]) >= (x - 12) * abs(values[j - 1])
                for j in range(1, len(c))
            )
            and upper[1] in (1, 2)
            and all(abs(upper[j]) >= (x - 12) ** j for j in range(2, len(c))),
        )


if __name__ == '__main__':
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    several_row_controls(checks)
    binary_overlaps_and_budget(checks)
    for n, balanced in product((9, 10, 11, 12), (False, True)):
        conductor_control(checks, n, balanced)
    triangular_repair_controls(checks)
    raise SystemExit(checks.finish())
