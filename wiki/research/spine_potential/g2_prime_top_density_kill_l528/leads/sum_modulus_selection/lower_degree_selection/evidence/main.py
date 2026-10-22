"""Check the lower-degree scalar-image witness and polynomial cancellation.

The full input is assets/lower_degree_control.json: one 387-bit source at
r=129,s=194 and 66 independent integral centered order vectors of degree
at most 226. Reconstruct the source, lift, paired numerators, rational
normal plane, complete integer scalar-image lattice, and a Gauss shortest
vector certificate. Check the finite coefficient-cost failure, including
the larger allowance obtained from the actual 41-bit input norm.

Also check the six alignment/rounding boundaries at r=128,...,131 and
four simultaneous polynomial repairs at r=129 with e=1,2,4,8. Arithmetic
is exact integer/rational arithmetic with one FLINT thread. Default and
--quick have identical coverage. No file is written. Run from the root:
uv run --no-sync python -O <this path>
Expected runtime is under a minute. Only tools.Checker, the Python
standard library, python-flint and the named asset are dependencies.

This finite normal prefix has evaluated rank two in its actual bounded
span. It is not a forced-line counterexample or an infinite positive
source. No eventual uniform bound or original SM hypothesis is tested.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import gcd, lcm
from pathlib import Path
from time import monotonic

from flint import ctx, fmpq, fmpq_poly, fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
POINT = fmpq(512, 729)
C = fmpz_poly([-512, 729])
X = fmpz_poly([0, 1])
KAPPA = 217 * 729


def require(checker: Checker, name: str, condition: bool) -> None:
    """Refuse an invalid prerequisite even under python -O."""
    if not checker.check(name, condition):
        raise ValueError(name)


def counts(bits: list[int]) -> list[int]:
    """Return exclusive counts, including the terminal count."""
    result = [0]
    for bit in bits:
        result.append(result[-1] + bit)
    return result


def source_data(bits: list[int], r: int) -> tuple:
    """Keep the original degree-2r center even for lower-degree pairs."""
    totals = counts(bits)
    degree = 2 * r
    center = degree + (r + 1) // 2
    minimum = min(totals[center - k] - totals[degree - k] for k in range(degree + 1))
    lift = [
        2 ** (totals[center] - totals[center - k]) * 3 ** (totals[center - k] - minimum)
        for k in range(degree + 1)
    ]
    denominator = 3 ** totals[-1]
    numerator = fmpz_poly([2**j * 3 ** (totals[-1] - j) for j in totals])
    return totals, lift, numerator, denominator


def pair_degree(pair: tuple) -> int:
    """Use the maximum of the two actual polynomial degrees."""
    return max(int(poly.degree()) for poly in pair)


def determinant(first: tuple, second: tuple) -> fmpz_poly | fmpq_poly:
    """Take the determinant with pairs ordered as (Q,P)."""
    return first[0] * second[1] - first[1] * second[0]


def combine(
    a: int | fmpz_poly | fmpq_poly,
    first: tuple,
    b: int | fmpz_poly | fmpq_poly,
    second: tuple,
) -> tuple:
    """Form a polynomial linear combination of two paired rows."""
    return tuple(a * u + b * v for u, v in zip(first, second, strict=True))


def order_holds(
    pair: tuple, numerator: fmpz_poly, denominator: int, order: int
) -> bool:
    """Check every formal coefficient below the specified order."""
    remainder = pair[0] * numerator - denominator * pair[1]
    return all(remainder[j] == 0 for j in range(order))


def centered_coordinates(pair: tuple, lift: list[int]) -> list[int]:
    """Recover integral coordinates in the unchanged original lift."""
    if pair_degree(pair) >= len(lift):
        raise ValueError('pair exceeds original degree')
    if any(pair[0][j] % value for j, value in enumerate(lift)):
        raise ValueError('nonintegral centered coordinate')
    return [int(pair[0][j]) // value for j, value in enumerate(lift)]


def primitive_pair(row: tuple) -> tuple:
    """Clear one rational row and divide its complete integer content."""
    coefficients = [[Fraction(str(v)) for v in p] for p in row]
    denominator = lcm(*(v.denominator for p in coefficients for v in p))
    integers = [[int(denominator * v) for v in p] for p in coefficients]
    content = gcd(*(v for p in integers for v in p))
    return tuple(fmpz_poly([v // content for v in p]) for p in integers)


def normal_rows(numerator: fmpz_poly, denominator: int, order: int) -> list[tuple]:
    """Polynomial row reduction; its outputs receive independent exact checks."""
    rows = [
        (fmpq_poly([1]), fmpq_poly(numerator) / denominator),
        (fmpq_poly([]), fmpq_poly([0] * order + [1])),
    ]

    def leading(row: tuple) -> tuple[int, int]:
        degrees = [int(p.degree()) for p in row]
        return max(degrees), int(degrees[1] >= degrees[0])

    while leading(rows[0])[1] == leading(rows[1])[1]:
        high = int(leading(rows[1]) > leading(rows[0]))
        low = 1 - high
        degree, position = leading(rows[high])
        lower_degree, _ = leading(rows[low])
        scalar = rows[high][position][degree] / rows[low][position][lower_degree]
        multiplier = fmpq_poly([0] * (degree - lower_degree) + [scalar])
        rows[high] = combine(fmpq_poly([1]), rows[high], -multiplier, rows[low])
        if leading(rows[high]) >= (degree, position):
            raise ValueError('row reduction did not decrease its leading term')
    return [primitive_pair(row) for row in rows]


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    """Return the positive gcd and its integer Bezout coefficients."""
    old, new, x0, x1, y0, y1 = a, b, 1, 0, 0, 1
    while new:
        quotient = old // new
        old, new = new, old - quotient * new
        x0, x1 = x1, x0 - quotient * x1
        y0, y1 = y1, y0 - quotient * y1
    sign = -1 if old < 0 else 1
    return sign * old, sign * x0, sign * y0


def saturated_plane(checker: Checker, images: list[list[int]]) -> fmpz_mat:
    """Return the entire rational image plane intersected with Z^M."""
    content = gcd(*images[0])
    require(checker, 'first image is nonzero', content > 0)
    u = [v // content for v in images[0]]
    v = images[1]
    running, pairing = 0, 0
    covector = [0] * len(u)
    for j, value in enumerate(u):
        previous = running
        running, left, right = extended_gcd(running, value)
        if left * previous + right * value != running:
            raise ValueError('invalid Bezout identity')
        covector = [left * z for z in covector]
        covector[j] += right
        pairing = left * pairing + right * v[j]
        if running == 1:
            break
    require(
        checker,
        'primitive image and integral covector certificate',
        running == gcd(*u) == 1
        and sum(a * b for a, b in zip(covector, u, strict=True)) == 1
        and sum(a * b for a, b in zip(covector, v, strict=True)) == pairing,
    )
    residual = [b - pairing * a for a, b in zip(u, v, strict=True)]
    index = gcd(*residual)
    require(checker, 'image rank two', index > 0)
    w = [value // index for value in residual]
    require(
        checker,
        'primitive complementary direction and integral reconstruction',
        gcd(*w) == 1
        and sum(a * b for a, b in zip(covector, w, strict=True)) == 0
        and all(b == pairing * a + index * c for a, b, c in zip(u, v, w, strict=True)),
    )
    # Reducing this representative controls intermediate sizes, not the index.
    shift = pairing // index
    w = [b + shift * a for a, b in zip(u, w, strict=True)]
    full = fmpz_mat([u, w])
    reduced, transform = full.lll(transform=True)
    require(
        checker,
        'integer reduction preserves the full saturated image',
        transform * full == reduced and abs(transform.det()) == 1,
    )
    return reduced


def gauss_minimum(checker: Checker, basis: fmpz_mat) -> tuple[int, int, int]:
    """Reduce an entire rank-two lattice and certify its first minimum."""
    rows = [[int(v) for v in row] for row in basis.tolist()]
    while True:
        aa = sum(v * v for v in rows[0])
        bb = sum(u * v for u, v in zip(*rows, strict=True))
        cc = sum(v * v for v in rows[1])
        if cc < aa:
            rows.reverse()
            continue
        if 2 * abs(bb) <= aa:
            break
        quotient = (2 * bb + aa) // (2 * aa)
        rows[1] = [v - quotient * u for u, v in zip(*rows, strict=True)]
    require(
        checker,
        'exact Gauss shortest-vector inequalities',
        0 < aa <= cc and 2 * abs(bb) <= aa,
    )
    return aa, bb, cc


def literal_cylinder(bits: list[int]) -> bool:
    """Construct one positive seed and check every prescribed individual depth."""
    itinerary = [
        step for bit in bits for depth in (2 + bit, 2, 2) for step in [1] * depth + [0]
    ]
    carry, odd_count = 0, 0
    for j, step in enumerate(itinerary):
        carry = 3**step * carry + step * (1 << j)
        odd_count += step
    modulus = 1 << len(itinerary)
    value = (-carry * pow(3**odd_count, -1, modulus)) % modulus + 1 + modulus
    for bit in bits:
        for depth in (2 + bit, 2, 2):
            if value % 2 ** (depth + 1) != 2**depth:
                return False
            numerator = 3**depth * value + 2**depth
            value, remainder = divmod(numerator, 2 ** (depth + 1))
            if remainder or value <= 0:
                return False
    return True


def check_image(checker: Checker) -> None:
    """Reconstruct the finite source and bound every integral scalar map."""
    witness = json.loads(
        (Path(__file__).parent / 'assets/lower_degree_control.json').read_text()
    )
    r, s, low, t = (witness[key] for key in ('r', 's', 'D0', 't'))
    bits = [int(v) for v in witness['eta']]
    basis = witness['basis']
    n, order = 2 * r + 1, 3 * r + 1
    require(
        checker,
        'declared normal-prefix domain and literal integer vectors',
        (r, s, low, t) == (129, 194, 226, 32)
        and order == 2 * s
        and len(bits) == 3 * r
        and set(bits) == {0, 1}
        and len(basis) == 66
        and all(
            len(row) == low + 1 and all(type(v) is int for v in row) for row in basis
        ),
    )
    _, lift, numerator, denominator = source_data(bits, r)
    high = max(abs(v) for row in basis for v in row)
    hmid, h4 = n**7 * 3 ** ((7 * r + 3) // 4), n**16 * 3 ** (4 * r)
    require(
        checker,
        'all retained generators are in the actual lower-degree box',
        high == 1930755167550 and high < hmid,
    )
    pairs = []
    for row in basis:
        q = fmpz_poly([v * lift[k] for k, v in enumerate(row)])
        product = q * numerator
        if any(product[j] % denominator for j in range(low + 1)):
            raise ValueError('nonintegral paired numerator')
        p = fmpz_poly([int(product[j]) // denominator for j in range(low + 1)])
        pairs.append((q, p))
    require(
        checker,
        'every paired degree, centered coordinate and order equation',
        all(
            pair_degree(pair) <= low
            and centered_coordinates(pair, lift)[: low + 1] == row
            and order_holds(pair, numerator, denominator, order)
            for row, pair in zip(basis, pairs, strict=True)
        ),
    )
    require(
        checker, '66 independent short integer inputs', fmpz_mat(basis).rank() == 66
    )
    normal = normal_rows(numerator, denominator, order)
    normal_det = determinant(*normal)
    require(
        checker,
        'normal rows span the full order module and have degree 194',
        all(
            order_holds(row, numerator, denominator, order) and pair_degree(row) == s
            for row in normal
        )
        and normal_det.degree() == order
        and normal_det[order] != 0
        and all(normal_det[j] == 0 for j in range(order))
        and normal[0][0][s] * normal[1][1][s] - normal[0][1][s] * normal[1][0][s] != 0,
    )
    # Inclusion and determinant c X^N certify a full Q[X] basis. Its
    # independent degree-s leading rows imply normality and slice dimension.
    require(
        checker,
        'whole lower-degree rational span is supplied',
        2 * low - order + 2 == len(basis),
    )
    values = [tuple(fmpq_poly(p)(POINT) for p in row) for row in pairs]
    require(
        checker,
        'actual bounded family has evaluated rank two',
        any(a * b1 != b * a1 for a, b in values for a1, b1 in values),
    )
    checker.check('387-macro positive literal finite cylinder', literal_cylinder(bits))
    images = []
    for normal_row in normal:
        image = []
        for pair in pairs:
            minor = determinant(normal_row, pair)
            if any(minor[j] for j in range(order)) or minor.degree() > order + t:
                raise ValueError('invalid scalar polynomial degree or order')
            # This is 2^t psi(Y). The common scalar does not change the
            # rational image plane, whose complete integral lattice is used.
            image.extend(int(minor[order + j]) * 2 ** (t - j) for j in range(t + 1))
        images.append(image)
    require(
        checker,
        'complete two-dimensional scalar-map image',
        len(images[0]) == 2178 and len(normal) == 2,
    )
    saturated = saturated_plane(checker, images)
    aa, _, _ = gauss_minimum(checker, saturated)
    ambient = 2178
    budget_mid = h4 * KAPPA**t // (2 * hmid)
    budget_actual = h4 * KAPPA**t // (2 * high)
    checker.check(
        'all nonzero integral maps exceed the stated coefficient bound',
        aa > ambient * 2**3102,
    )
    checker.check(
        'even the actual-input, largest-multiplicity budget fails',
        aa > ambient * budget_actual**2,
    )
    checker.check(
        'original intermediate-box map budget fails', aa > ambient * budget_mid**2
    )
    checker.check(
        'stated exact size comparisons',
        aa.bit_length() == 3115
        and budget_actual.bit_length() == 1457
        and budget_mid.bit_length() == 1084,
    )
    altered = (pairs[0][0] + lift[0], pairs[0][1])
    checker.check(
        'mutated denominator fails the same-pair order condition',
        not order_holds(altered, numerator, denominator, order),
    )
    print(
        f'Full scalar image: dimension 2 in Z^{ambient}; squared minimum has {aa.bit_length()} bits.'
    )


def check_rounding(checker: Checker) -> None:
    """Check each parity/alignment boundary of the lower-degree formula."""
    cases = 0
    for r in range(128, 132):
        for alignment in (-1, 0, 1):
            if (3 * r + alignment) % 2:
                continue
            s = (3 * r + alignment) // 2
            d, n = 2 * r, 2 * r + 1
            h, t = (d - s + 1) // 2, (d - s) // 2
            low, center, k0 = d - h, d + (r + 1) // 2, s - r - h
            sigma = r * r // 4 + h * ((r + 1) // 2) + h * (h - 1) // 2
            hmid = n**7 * 3 ** ((7 * r + 3) // 4)
            checker.check(
                f'paid degree, count and shift boundary r={r},s={s}',
                (2 * s + 1) // 3 == r
                and low == s + t >= s + 2
                and sigma == sum(abs(j - center) for j in range(low + 1, 3 * r + 1))
                and hmid**k0 > (low + 1) ** (r + h) * 3**sigma
                and k0 - 1 <= t
                and low + t <= d
                and 3**t * hmid <= n**8 * 3 ** (2 * r),
            )
            cases += 1
    checker.check('all six alignment boundary cases included', cases == 6)


def check_polynomial_repairs(checker: Checker) -> None:
    """Test paired polynomial cancellation on four one-event controls."""
    r, s, low = 129, 194, 226
    order, n = 3 * r + 1, 2 * r + 1
    bits = [int(j == s - 1) for j in range(3 * r)]
    _, lift, numerator, denominator = source_data(bits, r)
    first = (3 * (1 - X), 3 - X**s)
    second = (2 * X**s - 3, -3 * fmpz_poly([1] * s))
    hmid, h4 = n**7 * 3 ** ((7 * r + 3) // 4), n**16 * 3 ** (4 * r)
    require(
        checker,
        'one-event normal basis and centered normalization',
        determinant(first, second) == 2 * X**order
        and all(
            order_holds(row, numerator, denominator, order) for row in (first, second)
        )
        and all(
            max(map(abs, centered_coordinates(row, lift))) == 1
            for row in (first, second)
        ),
    )
    kk = 2 * C
    for e in (1, 2, 4, 8):
        big = hmid // (8 * 3211 ** (e + 1))
        row0 = combine(big, first, kk**e, second)
        row1 = combine(big * kk - 1, first, kk**e * X, second)
        input_coordinates = [centered_coordinates(row, lift) for row in (row0, row1)]
        checker.check(
            f'lower-degree integral short paired inputs e={e}',
            big > 0
            and all(
                pair_degree(row) <= low
                and order_holds(row, numerator, denominator, order)
                for row in (row0, row1)
            )
            and all(max(map(abs, u)) <= hmid for u in input_coordinates),
        )
        scalars = []
        for row in (row0, row1):
            minor = determinant(second, row)
            if any(minor[j] for j in range(order)):
                raise ValueError('scalar-map order failed')
            scalars.append(
                fmpz_poly(
                    [
                        int(minor[order + j])
                        for j in range(int(minor.degree()) - order + 1)
                    ]
                )
            )
        weights = []
        for scalar in scalars:
            if any(scalar[j] % 2**j for j in range(len(scalar))):
                raise ValueError('scalar is not integral in Y')
            weights.append(
                sum(abs(int(scalar[j])) * 3**j // 2**j for j in range(len(scalar)))
            )
        root = combine(scalars[0], row1, -scalars[1], row0)
        input_minor = determinant(row0, row1)
        g = 1 + big * (X - kk)
        output = tuple(-(2 ** (e + 1)) * g * poly for poly in second)
        coordinates = centered_coordinates(output, lift)
        root_coordinates = centered_coordinates(root, lift)
        degree = pair_degree(output)
        off_line = fmpq_poly(determinant(first, output))(POINT)
        checker.check(
            f'bilinear identity and exact escaping joint quotient e={e}',
            all(a == C**e * b for a, b in zip(root, output, strict=True))
            and all(
                X**order * value == -input_minor * direction
                for value, direction in zip(root, second, strict=True)
            )
            and order_holds(output, numerator, denominator, order)
            and off_line != 0
            and pair_degree(root) <= 2 * r
            and degree <= 2 * r - e,
        )
        checker.check(
            f'complete map and actual-output costs e={e}',
            2 * hmid * max(weights) <= h4 * KAPPA**e
            and max(map(abs, root_coordinates)) <= 2 * hmid * max(weights)
            and 217**e * max(map(abs, coordinates)) <= max(map(abs, root_coordinates))
            and max(map(abs, coordinates)) <= 729 ** (2 * r - degree) * h4,
        )
        wrong = fmpz_poly([int(v) * 2**j for j, v in enumerate(scalars[1])])
        wrong_root = combine(scalars[0], row1, -wrong, row0)
        checker.check(
            f'confusing X coefficients with Y coefficients destroys the root e={e}',
            any(fmpq_poly(poly)(POINT) != 0 for poly in wrong_root),
        )


def main() -> int:
    """Run the complete declared domain, including under python -O."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    started = monotonic()
    check_rounding(checker)
    check_image(checker)
    check_polynomial_repairs(checker)
    print(
        f'Exact replay completed in {monotonic() - started:.3f}s; no uniform selector claimed.'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
