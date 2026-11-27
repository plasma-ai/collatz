"""Exact finite evidence for priced source images and their failed shortcuts.

Used by the local main.py entry point. Uses Python integers/Fraction
and python-flint HNF, SNF and LLL. Every
obligation remains active under python -O. No quick mode or output cache.
Finite witnesses do not establish any cofinal price bound.
"""

from __future__ import annotations

import json
import random
from fractions import Fraction as F
from math import gcd, lcm, log2
from pathlib import Path

from flint import fmpq, fmpq_mat, fmpz_mat, fmpz_poly as Poly

from tools import Checker

CHECKER = Checker(quiet=True)
ASSETS = Path(__file__).with_name('assets')
XI = F(2, 3)


def ck(value: object, label: str) -> None:
    """Fail immediately on a false obligation, including optimized runs."""
    if not CHECKER.check(label, bool(value)):
        raise ArithmeticError(label)


def v2(value: int) -> int:
    """Return exact order, with a sentinel for zero beyond all test precisions."""
    value = abs(int(value))
    return (value & -value).bit_length() - 1 if value else 10**9


def eye(size: int) -> fmpz_mat:
    """Return an integral identity matrix."""
    return fmpz_mat([[int(i == j) for j in range(size)] for i in range(size)])


def rows(matrix: fmpz_mat) -> list[list[int]]:
    """Convert an exact matrix to nested integer rows."""
    return [
        [int(matrix[i, j]) for j in range(matrix.ncols())]
        for i in range(matrix.nrows())
    ]


def basis(matrix: fmpz_mat) -> fmpz_mat:
    """Return the nonzero rows of row HNF."""
    h = matrix.hnf()
    return fmpz_mat([row for row in rows(h) if any(row)])


def kernel(c: list[int], degree: int, contact: int) -> fmpz_mat:
    """Compute the full integral coefficient kernel of the contact equations."""
    equations = []
    for n in range(degree + 1, contact):
        row = [c[n - i] for i in range(degree + 1)]
        common = gcd(*row)
        if common:
            equations.append([x // common for x in row])
    if not equations:
        return eye(degree + 1)
    matrix = fmpz_mat(equations).transpose()
    h, transform = matrix.hnf(transform=True)
    ck(transform * matrix == h, 'contact HNF transformation')
    selected = [rows(transform)[i] for i, row in enumerate(rows(h)) if not any(row)]
    answer = fmpz_mat(selected)
    ck(not any(answer * matrix), 'exact integral contact kernel')
    return answer


def source(kind: str, cutoff: int) -> tuple[list[int], int]:
    """Reconstruct each declared infinite source through a certified cutoff."""
    c = [0] * cutoff
    p = clock = j = 0
    x = int(kind[4:]) if kind.startswith('seed') else 0
    depth = v2(x + 1) if x else 6
    r, one = -27, -1
    if kind == 'bank8':
        depth = 3
    while p < cutoff:
        if kind == 'bank8':
            gap = j + 7
            unit = (r - 2 ** (gap + 1)) % 2 ** (gap + 2)
            choices = []
            for candidate in (unit, unit + 2 ** (gap + 2)):
                rn = 3**gap * (r - candidate) // 2 ** (gap + 1)
                on = (one - candidate) // 2
                if (rn - on + 2) % 4 == 0:
                    choices.append((candidate, rn, on))
            ck(len(choices) == 1, 'unique two-anchor coefficient')
            unit, r, one = choices[0]
            ck(r < 0 and one < 0 and r % 2 and one % 2, 'two-anchor odd residuals')
            c[p] = 2**j * unit
            p += gap
            j += 1
            continue
        if x:
            d = v2(x + 1)
            even = 3**d * ((x + 1) >> d) - 1
            g = v2(even)
            xn = even >> g
            gap = v2(xn + 1)
        elif kind == 'paired':
            m = (j + 1) // 2
            pn = 2 * m * m + 14 * m if (j + 1) % 2 == 0 else 2 * m * m + 16 * m + 8
            gap, g = pn - p, 1
        else:
            gap = j + 7
            if kind == 'thue':
                gap += (j + 1).bit_count() % 2
            elif kind == 'single12':
                gap += int(j + 1 == 12)
            elif kind == 'period12':
                gap += int((j + 1) % 12 == 0)
            g = (
                (3 ** (p + gap)).bit_length() - 1 - (p + gap) - 2 * (j + 1) - clock
                if kind == 'critical'
                else 1
            )
        ck(g > 0 and gap > 0, 'positive literal gaps')
        c[p] = (2**g - 1) * 2**clock
        p, clock, j = p + gap, clock + g, j + 1
        if x:
            x = xn
    if kind != 'bank8':
        ck(1 + sum(c) == 2**clock, 'finite ordinary cumulative power')
    else:
        ck(c[0] == 741, 'nonliteral bank-eight control')
    return c, depth


def phi_mod(c: list[int], bits: int) -> int:
    """Use only terms that can affect the requested dyadic value."""
    ck(len(c) >= bits, 'source cutoff certifies omitted terms')
    modulus = 2**bits
    return (
        sum(a * 2**p * pow(3, -p, modulus) for p, a in enumerate(c[:bits]) if a)
        % modulus
    )


def eval_rows(kern: fmpz_mat, c: list[int], degree: int, depth: int = 0) -> fmpz_mat:
    """Evaluate every source row, retaining the complete fixed prefix."""
    result = []
    poly = Poly(c[: degree + 1])
    for row in rows(kern):
        product = Poly(row) * poly
        u = 3**depth * sum(b * 2**i * 3 ** (degree - i) for i, b in enumerate(row))
        v = 2**depth * sum(
            int(product[i]) * 2**i * 3 ** (degree - i) for i in range(degree + 1)
        )
        result.append([u, v])
    return fmpz_mat(result)


def residuals(kern: fmpz_mat, c: list[int], degree: int, bits: int) -> list[int]:
    """Return the exact residual homomorphism modulo a certified power."""
    residue, modulus = phi_mod(c, bits), 2**bits
    return [(u * residue - v) % modulus for u, v in rows(eval_rows(kern, c, degree))]


def impose(kern: fmpz_mat, values: list[int], target: int) -> fmpz_mat:
    """Take the full kernel of one finite congruence."""
    modulus = 2**target
    values = [value % modulus for value in values]
    common = gcd(modulus, *values)
    if common == modulus:
        return kern
    matrix = fmpz_mat([[value // common] for value in values] + [[modulus // common]])
    h, transform = matrix.hnf(transform=True)
    ck(transform * matrix == h, 'precision HNF transformation')
    coeff = fmpz_mat([rows(transform)[i][:-1] for i in range(h.nrows()) if not h[i, 0]])
    ck(coeff.nrows() == kern.nrows(), 'precision filter preserves rank')
    ck(
        all(int(x) % modulus == 0 for x in coeff * fmpz_mat([[v] for v in values])),
        'precision filter congruence',
    )
    return coeff * kern


def odd_sat(h: fmpz_mat) -> fmpz_mat:
    """Remove exactly the odd index of a full-rank lattice."""
    size = h.ncols()
    ck(h.nrows() == size, 'full-rank saturation domain')
    exponent = v2(int(h.det()))
    answer = basis(fmpz_mat(rows(h) + rows(2**exponent * eye(size))))
    ck(abs(int(answer.det())) == 2**exponent, 'exact two-primary index')
    ck(
        all(int(x.denominator) % 2 for x in fmpq_mat(answer) * fmpq_mat(h).inv()),
        'odd saturation lift',
    )
    return answer


def image(
    c: list[int], depth: int, degree: int, contact: int, target: int | None = None
) -> dict:
    """Construct the actual Abel image, retaining full contact and precision."""
    kern = kernel(c, degree, contact)
    bits = min(len(c), max(4 * contact + 200, 4 * degree + 200))
    values = residuals(kern, c, degree, bits)
    common = min(map(v2, values))
    target = common if target is None else target
    ck(target < bits, 'finite common precision determined')
    kern = impose(kern, values, target)
    points = sorted({degree - p for p, a in enumerate(c[: degree + 1]) if a} | {degree})
    raw = fmpz_mat(
        [
            [sum(row[i] * 2**i * 3 ** (n - i) for i in range(n + 1)) for n in points]
            for row in rows(kern)
        ]
    )
    h = basis(raw)
    weights = [
        (3**depth if n == degree else 0) + 2**depth * c[degree - n] * 2 ** (degree - n)
        for n in points
    ]
    result = dict(
        K=kern,
        points=points,
        weights=weights,
        V=target,
        rank=h.nrows(),
        dimension=len(points),
        J=h,
    )
    if h.nrows() == len(points):
        result['H'] = odd_sat(h)
    return result


def priced_basis(h: fmpz_mat, weights: list[int]) -> tuple[int, fmpz_mat]:
    """Return an exact weighted basis and its full l1 cost."""
    weighted = fmpz_mat(
        [[value * weight for value, weight in zip(row, weights)] for row in rows(h)]
    )
    reduced, transform = weighted.lll(transform=True)
    ck(transform * weighted == reduced, 'weighted LLL transformation')
    return sum(abs(int(x)) for x in reduced), transform * h


def positive_box(h: fmpz_mat) -> tuple[int, int]:
    """Round a rank-two basis into its positive integer box."""
    reduced, transform = h.lll(transform=True)
    ck(transform * h == reduced, 'value LLL transformation')
    widths = [sum(abs(int(reduced[i, j])) for i in range(2)) for j in range(2)]
    center = fmpq_mat([[fmpq(w + 1, 2) for w in widths]])
    coeff = center * fmpq_mat(reduced).inv()
    rounded = fmpz_mat([[int((x + fmpq(1, 2)).floor()) for x in coeff]]) * reduced
    u, v = map(int, rounded)
    ck(u > 0 and v > 0 and u + v <= sum(widths), 'positive-box full price')
    return u, v


def lift_point(raw: fmpz_mat, point: list[int], kern: fmpz_mat) -> list[F]:
    """Lift one retained integral image point through the full coefficient kernel."""
    h, transform = raw.hnf(transform=True)
    ck(transform * raw == h, 'image lift HNF transformation')
    indices = [i for i, row in enumerate(rows(h)) if any(row)]
    image_basis = fmpz_mat([rows(h)[i] for i in indices])
    coeff_basis = fmpz_mat([rows(transform)[i] for i in indices])
    ck(image_basis.nrows() == image_basis.ncols(), 'full image rank for retained lift')
    coeff = fmpq_mat([point]) * fmpq_mat(image_basis).inv() * fmpq_mat(coeff_basis)
    ck(
        all(int(x.denominator) % 2 for x in coeff),
        'retained point has an odd image lift',
    )
    lifted = coeff * fmpq_mat(kern)
    return [F(int(x.numerator), int(x.denominator)) for x in lifted]


def witness_checks() -> None:
    """Replay retained source polynomials without repeating their discovery."""
    cases = json.loads((ASSETS / 'source_lifts.json').read_text())
    ck(len(cases) == 16, 'complete retained source-witness set')
    for case in cases:
        degree, contact, depth, target = (case[key] for key in ('D', 'L', 'k', 'V'))
        c, actual_depth = source(case['kind'], max(2 * contact + 100, target + 100))
        ck(depth == actual_depth, 'original initial depth')
        kern = kernel(c, degree, contact)
        kern = impose(kern, residuals(kern, c, degree, target + 80), target)
        if case['abel']:
            points = sorted(
                {degree - p for p, a in enumerate(c[: degree + 1]) if a} | {degree}
            )
            raw = fmpz_mat(
                [
                    [
                        sum(row[i] * 2**i * 3 ** (n - i) for i in range(n + 1))
                        for n in points
                    ]
                    for row in rows(kern)
                ]
            )
            point = [int(x) for x in case['y']]
            ck(
                len(point) == len(points) and min(point) > 0,
                'retained positive Abel coordinates',
            )
        else:
            raw = eval_rows(kern, c, degree, depth)
            point = [int(case['u']), int(case['v'])]
        b = lift_point(raw, point, kern)
        ck(
            len(b) == degree + 1 and all(x.denominator % 2 for x in b),
            'complete odd rational source lift',
        )
        denominator = lcm(*(x.denominator for x in b))
        integral_b = [int(x * denominator) for x in b]
        product = Poly(integral_b) * Poly(c)
        ck(
            not any(product[i] for i in range(degree + 1, contact)),
            'full formal contact',
        )
        u = F(
            3**depth
            * sum(x * 2**i * 3 ** (degree - i) for i, x in enumerate(integral_b)),
            denominator,
        )
        v = F(
            2**depth
            * sum(
                int(product[i]) * 2**i * 3 ** (degree - i) for i in range(degree + 1)
            ),
            denominator,
        )
        ck(u.denominator == v.denominator == 1, 'both evaluated values integral')
        u, v = int(u), int(v)
        ck(
            [u, v] == [int(case['u']), int(case['v'])] and u > 0 and v >= 0,
            'exact positive value witness',
        )
        ck(u + v == int(case['price']), 'full evaluated price')
        residue = phi_mod(c, target)
        modular_b = sum(
            int(x.numerator)
            * pow(int(x.denominator), -1, 2**target)
            * 2**i
            * 3 ** (degree - i)
            for i, x in enumerate(b)
        )
        # Use the actual odd lift; v/2^k need not be an ordinary integer.
        av = F(v, 2**depth)
        ck(
            av.denominator % 2 == 1,
            'unshifted evaluated intercept is dyadically integral',
        )
        modular_a = av.numerator * pow(av.denominator, -1, 2**target)
        ck(
            (modular_b * residue - modular_a) % 2**target == 0,
            'exact imposed source precision',
        )
        if case['abel']:
            points = sorted(
                {degree - p for p, a in enumerate(c[: degree + 1]) if a} | {degree}
            )
            ck(
                all(sum(b[i] * XI**i for i in range(n + 1)) > 0 for n in points),
                'strict finite Abel positivity',
            )
        odd = gcd(u, v) >> v2(gcd(u, v))
        ck(odd == int(case['odd']), 'charged odd evaluated content')
        if case['kind'].startswith('seed') or case['kind'] == 'bank8':
            bank = int(case['kind'][4:]) + 1 if case['kind'].startswith('seed') else 8
            ck(v2(bank * u + v) >= target + depth, 'compatible bank divisor retained')
            ck(
                2 ** (target + depth) * odd <= bank * (u + v),
                'compatible bank price ceiling',
            )
        print(
            f'lift {case["kind"]} D{degree} L{contact} V{target}: raw saving {target + depth - log2(u + v):.6f}'
        )


def finite_images() -> None:
    """Check exact single-congruence images only at the six stated cuts."""
    for kind, degree, contact, target in (
        ('quadratic', 32, 56, 61),
        ('thue', 32, 56, 60),
        ('thue', 64, 112, 121),
        ('thue', 187, 264, 276),
        ('critical', 71, 98, 138),
        ('single12', 93, 174, 187),
    ):
        c, depth = source(kind, max(6 * contact + 500, 6 * degree + 500))
        data = image(c, depth, degree, contact, target)
        h = odd_sat(basis(eval_rows(data['K'], c, degree, depth)))
        ck(
            h[0, 0] == 1 and h[1, 0] == 0 and h[1, 1] == 2 ** (target + depth),
            'tested value image has exactly one congruence',
        )
        modulus = 2 ** (target + depth)
        alpha = (
            2**depth * pow(3, -depth, modulus) * phi_mod(c, target + depth) % modulus
        )
        ck(int(h[0, 1]) == alpha, 'tested value congruence uses complete source')
        u, v = positive_box(h)
        ck((v - alpha * u) % modulus == 0, 'positive point belongs to value image')
        cost, _ = priced_basis(data['H'], data['weights'])
        print(
            f'image {kind} D{degree}: Abel basis log {log2(cost):.6f}, value saving {target + depth - log2(u + v):.6f}'
        )


def literal_extension(data: dict, cutoff: int = 800) -> list[int]:
    """Extend a saved literal prefix with clock one and growing support gaps."""
    c, clock, expected = [0] * cutoff, 0, 0
    for p, coefficient, gap, g in data['prefix']:
        ck(p == expected and gap > 0 and g > 0, 'literal prefix support and gaps')
        ck(coefficient == (2**g - 1) * 2**clock, 'literal prefix coefficient rule')
        c[p] = coefficient
        expected, clock = p + gap, clock + g
    gap = 20
    while expected < cutoff:
        c[expected] = 2**clock
        expected, clock, gap = expected + gap, clock + 1, gap + 1
    ck(1 + sum(c) == 2**clock, 'literal extension cumulative powers')
    return c


def filter_check(h: fmpz_mat, alpha: int, bits: int, targets: list[int]) -> int:
    """Check both inclusions of the canonical filtration by exact HNF equality."""
    a0, b = v2(h[0, 0]), v2(h[1, 1])
    ck(h[0, 0] == 2**a0 and h[1, 1] == 2**b and h[1, 0] == 0, 'two-primary HNF')
    d = v2((int(h[0, 1]) - 2**a0 * alpha) % 2**bits)
    a = a0 + max(0, b - d)
    for target in targets:
        ck(max(a, b) <= target < bits, 'canonical filtration threshold')
        values = [(v - alpha * u) % 2**target for u, v in rows(h)]
        actual = basis(impose(h, values, target))
        expected = 2**a * fmpz_mat(
            [[1, alpha % 2 ** (target - a)], [0, 2 ** (target - a)]]
        )
        ck(actual == expected, 'canonical filtration exact equality')
    return a


def counterexamples() -> None:
    """Replay both literal excess-index witnesses and fixed-image filters."""
    cases = json.loads((ASSETS / 'literal_images.json').read_text())
    ck(len(cases) == 2, 'complete literal excess-index witness set')
    for data in cases:
        c = literal_extension(data)
        degree, contact, depth = (data[key] for key in ('D', 'L', 'k'))
        kern = kernel(c, degree, contact)
        h = odd_sat(basis(eval_rows(kern, c, degree, depth)))
        ck(
            rows(h) == [[int(x) for x in row] for row in data['H']],
            'reconstructed literal value HNF',
        )
        common = min(map(v2, residuals(kern, c, degree, 600))) + depth
        ck(
            common == data['V'] and v2(h.det()) == data['index'],
            'exact common precision and excess index',
        )
        ck(
            min(v2(x) for x in h) == data['common_bits'],
            'primitive two-content retained',
        )
        modulus = 2**160
        alpha = 2**depth * pow(3, -depth, modulus) * phi_mod(c, 160) % modulus
        a = filter_check(h, alpha, 160, [64, 80, 96, 128])
        ck(a == data['filter_scale'], 'predicted fixed precision overhead')
    rng = random.Random(239671)
    for _ in range(20):
        a0, b = rng.randint(0, 8), rng.randint(1, 16)
        h = fmpz_mat([[2**a0, rng.randrange(2**b)], [0, 2**b]])
        filter_check(h, rng.randrange(2**120), 120, [32, 64, 96])
    filter_check(fmpz_mat([[1, 1], [0, 16]]), -8, 160, [32, 64, 128])


def controls() -> None:
    """Preserve literal odd index, cyclic roots, and rational price ceilings."""
    c = [0] * 160
    for p, coefficient in ((0, 1), (10, 6), (15, 56), (19, 448), (22, 1536)):
        c[p] = coefficient
    data = image(c, 3, 16, 25, 0)
    determinant = abs(int(data['J'].det()))
    ck(
        data['rank'] == 3 and determinant >> v2(determinant) == 3,
        'literal Abel image has odd index three',
    )
    ck(
        8 * (1 - 2 * XI) + XI**3 + 4 * XI**4 + 44 * XI**5 - 48 * XI**6 == 0,
        'seed-seven original-bank root',
    )
    ck(4 * (1 - 2 * XI**2) - XI**2 == 0, 'minus-sign cyclic root')
    xi5 = F(2, 5)
    ck(4 * (1 - 8 * xi5**2) + 7 * xi5**2 == 0, 'multiplier-five cyclic root')
    c, depth = source('seed7', 200)
    kern = kernel(c, 8, 16)
    ev = eval_rows(kern, c, 8, depth)
    ck(
        kern.nrows() == 6 and all(8 * u + v == 0 for u, v in rows(ev)),
        'seed-seven legal space retains every root',
    )
    for degree, contact in ((32, 56), (64, 112)):
        c, depth = source('bank8', 6 * contact + 500)
        data = image(c, depth, degree, contact)
        cost, _ = priced_basis(data['H'], data['weights'])
        precision = data['V'] + depth
        ck(precision == (64 if degree == 32 else 124), 'bank-eight image precision')
        ck(8 * cost >= 2**precision, 'bank-eight basis price ceiling')
        h = odd_sat(basis(eval_rows(data['K'], c, degree, depth)))
        ck(
            rows(h) == [[1, (-8) % 2**precision], [0, 2**precision]],
            'bank-eight value image retains its negative rational',
        )
        mean = (v2(data['H'].det()) + sum(log2(w) for w in data['weights'])) / len(
            data['weights']
        )
        print(
            f'bank-eight D{degree}: weighted mean {mean:.6f}, basis log {log2(cost):.6f}'
        )
    for numerator, denominator in ((-8, 1), (-4, 1), (-8, 5), (1, 1), (0, 1)):
        for target in (32, 64, 128):
            residue = numerator * pow(denominator, -1, 2**target) % 2**target
            h = fmpz_mat([[1, residue], [0, 2**target]])
            u, v = positive_box(h)
            ck(
                (denominator * v - numerator * u) % 2**target == 0,
                'rational control exact congruence',
            )
            if numerator < 0:
                ck(
                    2**target
                    <= -numerator * u + denominator * v
                    <= max(-numerator, denominator) * (u + v),
                    'negative rational price ceiling',
                )
            else:
                ck(
                    (numerator - residue * denominator) % 2**target == 0,
                    'nonnegative rational fixed positive ray',
                )


def coefficient_cover() -> None:
    """Reconstruct the exact last-minimum obstruction at the critical cut."""
    degree, contact, depth = 71, 98, 6
    c, _ = source('critical', 800)
    kern = kernel(c, degree, contact)
    rank = kern.nrows()
    ck(rank == 46, 'critical full coefficient rank')
    wrows = []
    for row in rows(kern):
        acc, partial = 0, []
        for i, coefficient in enumerate(row):
            acc += coefficient * 2**i * 3 ** (degree - i)
            partial.append(acc)
        wrows.append(partial)
    w = fmpz_mat(wrows)
    reduced, transform = w.lll(transform=True)
    ck(transform * w == reduced, 'full partial-evaluation LLL transformation')
    gram = reduced * reduced.transpose()
    determinant = int(gram.det())
    previous = int(
        fmpz_mat([[gram[i, j] for j in range(rank - 1)] for i in range(rank - 1)]).det()
    )
    precision = min(map(v2, residuals(kern, c, degree, 400))) + depth
    ck(precision == 122, 'whole-lattice common original precision')
    ck(
        2 ** (2 * precision) * (degree + 1) * previous
        <= rank**2 * 3 ** (2 * depth) * determinant,
        'optimistic unfiltered covering inequality fails',
    )
