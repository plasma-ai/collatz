"""Exact signed-renewal witnesses and rotated conductor controls.

Default and --quick have identical coverage and write no files. Inputs are
one retained full binary word and denominator, the existing overlap duals,
and formula-defined rotated and retry-delay words. Integer and rational arithmetic,
one python-flint thread; expected runtime is a few seconds. No optimizer,
recurrence census or discovery search runs. The unbounded conclusions are
the written proofs, not extrapolations from these finite checks.
"""

from __future__ import annotations

import json
import lzma
import math
from fractions import Fraction
from pathlib import Path

from flint import ctx, fmpq, fmpq_mat, fmpq_poly, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
ASSETS = Path(__file__).resolve().parent / 'assets'
OVERLAP = ASSETS.parents[2] / 'binary_feedback/evidence/assets/overlap_controls.json'
Z = fmpz_poly([0, 1])


def coefficients(bits: str) -> list[int]:
    """Recover the literal positive coefficients of the binary word."""
    values = [1]
    for bit in bits:
        values.append(values[-1] << int(bit))
    return values


def survival(values: list[int]) -> fmpz_poly:
    """Return 1-(1-2z)H truncated at the full input length."""
    return fmpz_poly(
        [0] + [2 * values[n - 1] - values[n] for n in range(1, len(values))]
    )


def height(*polys: fmpz_poly) -> int:
    """Joint integer coefficient height."""
    return max(abs(int(value)) for poly in polys for value in poly)


def content(*polys: fmpz_poly) -> int:
    """Joint integer content."""
    return math.gcd(*(int(value) for poly in polys for value in poly))


def contact(p: fmpz_poly, q: fmpz_poly, values: list[int], order: int) -> bool:
    """Check all contact coefficients by exact fast multiplication."""
    return not (q * fmpz_poly(values) - p).truncate(order)


def cone(poly: fmpz_poly, margin: Fraction = Fraction(1)) -> bool:
    """Check the strict radius-1/7 coefficient cone, without floating point."""
    degree = poly.degree()
    mass = sum(abs(int(poly[j])) * 7 ** (degree - j) for j in range(1, degree + 1))
    return poly[0] > 0 and margin.denominator * mass < (
        margin.numerator * int(poly[0]) * 7**degree
    )


def homogeneous(poly: fmpz_poly, x: int, den: int) -> int:
    """Return den^degree times poly(x/den) with no rational reductions."""
    degree = poly.degree()
    value, power = int(poly[degree]), den
    for j in range(degree - 1, -1, -1):
        value = value * x + int(poly[j]) * power
        power *= den
    return value


def escapes(poly: fmpz_poly, x: int, den: int, order: int) -> bool:
    """The strict literal relative inequality after clearing denominators."""
    degree = poly.degree()
    if not (0 < 2 * x < den and degree < order):
        return False
    value = homogeneous(poly, x, den)
    scaled_norm = sum(abs(int(poly[j])) << (degree - j) for j in range(degree + 1))
    return abs(value) * den ** (order - degree - 1) * (den - 2 * x) > (
        scaled_norm * 2 ** (order - degree) * x**order
    )


def rotated(
    order: int,
    runs: tuple[int, int] | None = None,
) -> tuple[str, fmpz_poly, fmpz_poly, fmpz_poly, int, int, int]:
    """Construct the exact L755 row by its coefficient formula and one rotation."""
    degree = 5 * order // 8
    period = order - degree
    if period % 2:
        h = (period - 1) // 2
    elif period % 4 == 0:
        h = period // 2 - 1
    else:
        h = period // 2 - 2
    ell = period - h
    if runs is not None:
        h, ell = runs
        period = h + ell
    exponent = order - h - 1
    clearing = (exponent + ell * (period - 1) + 1) // period
    raw = [0] * period
    for i in range(period):
        for epsilon, sign in ((0, 1), (1, -1)):
            quotient, residue = divmod(exponent + ell * i + epsilon, period)
            raw[residue] += sign << (h * (clearing - quotient))
    pivot = max(range(period), key=lambda j: abs(raw[j]) << (period - 1 - j))
    phase = (-pivot) % period
    turned = [0] * period
    for j, value in enumerate(raw):
        quotient, residue = divmod(j + phase, period)
        turned[residue] = value << (h * (1 - quotient))
    if turned[0] < 0:
        turned = [-value for value in turned]
    pattern = '1' * h + '0' * ell
    bits = ''.join(pattern[(phase + i) % period] for i in range(order - 1))
    v = fmpz_poly(turned)
    u = (v * survival(coefficients(bits))).truncate(order)
    common = content(u, v)
    u, v = (fmpz_poly([int(value) // common for value in poly]) for poly in (u, v))
    return bits, v - u, (1 - 2 * Z) * v, v, h, ell, phase


def rotated_controls(checks: Checker) -> None:
    """Check the formula, conductor, all cancellations and the cheap replacement."""
    for order in (64, 65, 67, 128, 512):
        bits, p, q, v, h, ell, phase = rotated(order)
        degree, period = 5 * order // 8, h + ell
        values = coefficients(bits)
        b = 1 - 2**h * Z**period
        a = fmpz_poly(values[:period])
        cs = b - (1 - 2 * Z) * a
        u = v - p
        label = f'rotated M={order}'
        checks.check(
            label + ': literal domain and binary contact',
            len(bits) == order - 1
            and set(bits) == {'0', '1'}
            and period == order - degree
            and math.gcd(h, ell) == 1
            and h * ell >= period**2 // 4 - 4
            and period >= 24
            and order >= 2 * period
            and degree >= period + 1
            and 0 <= phase < period
            and p.degree() == degree
            and q.degree() <= period
            and contact(p, q, values, order),
        )
        checks.check(
            label + ': canonical line determinant and primitive final pair',
            u.degree() == degree
            and v.degree() < period
            and v[0] > 0
            and cs.gcd(b) == 1
            and v * cs - u * b == 2**h * int(u[degree]) * Z**order
            and q * a - p * b == 2**h * int(p[degree]) * Z**order
            and content(u, v) == content(p, q) == 1
            and u.gcd(v) == p.gcd(q) == 1,
        )
        checks.check(
            label + ': weighted rotation and strict final-row cone',
            all(abs(int(v[j])) <= int(v[0]) << j for j in range(period))
            and cone(v, Fraction(2, 5))
            and cone(q, Fraction(4, 5)),
        )
        modulus = 2 ** (h * ell) - 1
        loss = (2**h - 1) * (2**ell - 1)
        conductor = modulus // loss
        inverse = pow(h, -1, ell)
        t = pow(2, -h * inverse, modulus)
        checks.check(
            label + ': modular conductor and final coefficient price',
            modulus % loss == 0
            and pow(t, ell, modulus) == 1
            and (2**h * pow(t, h, modulus) - 1) % modulus == 0
            and math.gcd(modulus, 1 - t) == 2**h - 1
            and math.gcd(modulus, 1 - 2 * t) == 2**ell - 1
            and int(p[degree]) != 0
            and int(p[degree]) % conductor == 0
            and height(p, q) >= conductor > 2 ** (h * ell - period),
        )
        checks.check(
            label + ': full-interval bound and exact evaluations',
            2 ** (order - period - 2) > period
            and all(
                homogeneous(q, x, den) > 0 and escapes(q, x, den, order)
                for x, den in ((1, 8), (251, 2000), (1, 4))
            ),
        )
        checks.check(
            label + ': cheap next-degree period replacement after cancellation',
            a.degree() < period <= degree
            and b.degree() == period
            and height(a, b) == 2**h
            and content(a, b) == 1
            and a.gcd(b) == 1
            and contact(a, b, values, order)
            and b - cs == (1 - 2 * Z) * a
            and (b - cs).gcd((1 - 2 * Z) * b) == 2 * Z - 1
            and all(
                escapes(b, x, den, order) for x, den in ((1, 8), (251, 2000), (1, 4))
            ),
        )
        checks.check(
            label + ': a changed coefficient is rejected',
            not contact(p, q + Z, values, order),
        )


def support_obstruction(bits: str, degree: int, rank: int) -> bool:
    """Check every valuation and every positive feedback lag in the finite word."""
    holds = sum(1 << n for n, bit in enumerate(bits, 1) if bit == '0')
    block = (1 << rank) - 1
    for m in range(1, degree + 1):
        window = block << (m + 1)
        if not holds & window:
            return False
        for lag in range(1, m):
            if not (holds << lag) & ~holds & window:
                return False
    return True


def retry_controls(checks: Checker) -> None:
    """Check the whole-degree conductor mechanism and its explicit period repair."""
    for order, gap in (
        (64, 4),
        (65, 4),
        (67, 4),
        (70, 4),
        (128, 8),
        (512, 8),
        (512, 16),
    ):
        degree = 5 * order // 8
        rank = order - degree - 1
        h = 2 * ((rank // 2 - 1) // 2) + 1
        ell, period = h + gap, 2 * h + gap
        bits, p0, q0, v0, _, _, _ = rotated(order, (h, ell))
        values = coefficients(bits)
        a, b = fmpz_poly(values[:period]), 1 - 2**h * Z**period
        residual_cap = period - rank - 1
        modulus = 2 ** (h * ell) - 1
        conductor = modulus // ((2**h - 1) * (2**ell - 1))
        tau = pow(2, -h * pow(h, -1, ell), modulus)
        binomial = Z**gap - 2**h
        label = f'retry M={order}, t={gap}'
        checks.check(
            label + ': exact parameters and modular binomial root',
            gap >= 4
            and gap & (gap - 1) == 0
            and gap <= h
            and h % 2 == 1
            and math.gcd(h, gap) == 1
            and 0 <= rank - 2 * h <= 3
            and period <= degree - 1
            and residual_cap < gap
            and pow(tau, gap, modulus) == 2**h % modulus,
        )
        checks.check(
            label + ': an expensive final retry and cheap next degree',
            v0.degree() == period - 1
            and p0.degree() == order - period
            and q0.degree() == period
            and p0.gcd(q0) == 1
            and cone(q0, Fraction(4, 5))
            and contact(p0, q0, values, order)
            and a.gcd(b) == 1
            and content(a, b) == 1
            and height(a, b) == 2**h
            and contact(a, b, values, order)
            and escapes(b, 1, 4, order),
        )
        # Multiply the inverse row by a prescribed nonconstant residual and
        # reduce modulo B. This tests the resultant beyond the scalar case.
        multiplier = fmpz_poly([(-1) ** j for j in range(residual_cap + 1)])
        product = v0 * multiplier
        reduced = [0] * period
        for j, value in enumerate(product):
            quotient, residue = divmod(j, period)
            reduced[residue] += int(value) << (h * (1 - quotient))
        v1 = fmpz_poly(reduced)
        u1 = (v1 * survival(values)).truncate(order)
        common = content(v1, u1)
        v1, u1 = (
            fmpz_poly([int(value) // common for value in poly]) for poly in (v1, u1)
        )
        variants = [('scalar', p0, q0)]
        if residual_cap:
            variants.append(('mixed', v1 - u1, (1 - 2 * Z) * v1))
        extra_factor = 1 + Z if residual_cap else fmpz_poly([1])
        for loss, extra in ((1, extra_factor), (degree - period, fmpz_poly([1]))):
            # Lower contact in the same word, then restore a common monomial
            # and optionally a factor with nonzero constant coefficient.
            shifted = [0] * period
            for j, value in enumerate(v0):
                quotient, residue = divmod(j - loss, period)
                shifted[residue] = int(value) << (-h * quotient)
            vc = fmpz_poly(shifted)
            uc = (vc * survival(values)).truncate(order - loss)
            common = content(vc, uc)
            vc, uc = (
                fmpz_poly([int(value) // common for value in poly]) for poly in (vc, uc)
            )
            factor = Z**loss * extra
            variants.append(
                (
                    f'valuation {loss}, factor degree {factor.degree()}',
                    factor * (vc - uc),
                    factor * (1 - 2 * Z) * vc,
                )
            )
        for variant, raw_p, raw_q in variants:
            divisor = raw_p.gcd(raw_q)
            valuation = next(j for j, value in enumerate(divisor) if value)
            p, q = raw_p // divisor, raw_q // divisor
            contact_order = order - valuation
            determinant = q * a - p * b
            residual = fmpz_poly(
                [determinant[j] for j in range(contact_order, len(determinant))]
            )
            price, residual_price = height(p, q), height(residual)
            resultant = int(binomial.resultant(residual))
            checks.check(
                label + ' ' + variant + ': contact and final residual degree',
                max(raw_p.degree(), raw_q.degree()) <= degree
                and contact(raw_p, raw_q, values, order)
                and contact(p, q, values, contact_order)
                and p.gcd(q) == 1
                and content(p, q) == 1
                and residual
                and residual.degree() <= residual_cap < gap
                and determinant == Z**contact_order * residual,
            )
            checks.check(
                label + ' ' + variant + ': nonzero divisible resultant and height',
                int(residual(tau) % conductor) == 0
                and resultant != 0
                and resultant % conductor == 0
                and abs(resultant) < (2 * residual_price) ** gap * 2 ** (h * (gap - 1))
                and residual_price <= (period + 2) * 2**h * price
                and (price * (period + 2) * 2 ** (h + 2)) ** gap > 2 ** (h * h - h),
            )

    for n in (11, 14, 20, 28):
        d, k = n + 6, 2**n
        order = (16 * k + d - 1) // d
        degree = 5 * order // 8
        rank, slack = order - degree - 1, (order + d - 1) // d
        u = rank + slack + 1
        image_bits = rank * (2 * u).bit_length() + rank * (rank - 1) // 2
        kernel_bits = image_bits // (slack + 1) + 1
        price_bits = degree + 1 + (u + 1).bit_length() + kernel_bits
        checks.check(
            f'upper price n={n}: exact conservative counting and full height budget',
            u - 1 <= degree - 1
            and kernel_bits * (slack + 1) > image_bits
            and 4 * (price_bits + 2 * degree + 1 + (degree + 1).bit_length())
            < order * d,
        )
        if n >= 14:
            h = 2 * ((rank // 2 - 1) // 2) + 1
            gap = 1 << ((order // (64 * d)).bit_length() - 1)
            period = 2 * h + gap
            lower_bits = (h * h - h) // gap - h - 2 - (period + 2).bit_length()
            checks.check(
                f'lower price n={n}: delay and a strict actual-scale price barrier',
                gap >= 4
                and gap <= h
                and period <= degree - 1
                and 64 * d * gap <= order < 128 * d * gap
                and period - rank >= gap - 3
                and 5 * (lower_bits - order) > 2 * order * d
                and 3**5 < 2**8,
            )


def signed_control(checks: Checker) -> None:
    """Check the retained full M=1928 row directly; no rational system is solved."""
    with lzma.open(ASSETS / 'signed_row.json.xz', 'rt') as stream:
        data = json.load(stream)
    order, degree, rank = data['M'], data['L'], data['r']
    bits = data['bits']
    values = coefficients(bits)
    v = fmpz_poly([int(value, 16) for value in data['V']])
    u = (v * survival(values)).truncate(order)
    p, q = v - u, (1 - 2 * Z) * v
    checks.check(
        'signed row: complete actual logarithmic-window input',
        data['coefficient_encoding'] == 'signed hexadecimal'
        and (data['n'], data['k'], data['d'], data['D'], data['x'])
        == (11, 2048, 17, 3**17, 2**24)
        and (order, degree, rank) == (1928, 1205, 722)
        and order == (16 * data['k'] + data['d'] - 1) // data['d']
        and degree == 5 * order // 8
        and rank == order - degree - 1
        and len(bits) == order - 1
        and set(bits) == {'0', '1'},
    )
    checks.check(
        'signed row: every contact coefficient and all primitive cancellations',
        p.degree() == u.degree() == degree
        and v.degree() == rank
        and q.degree() == rank + 1
        and q[0] == v[0] > 0
        and content(p, q) == 1
        and p.gcd(q) == 1
        and contact(p, q, values, order),
    )
    price = height(p, q)
    checks.check(
        'signed row: exact integer price including normalized-kernel entry',
        price.bit_length() == 10132
        and price**4 < data['D'] ** order
        and (values[degree + 1] * price) ** 4 < data['D'] ** order,
    )
    checks.check(
        'signed row: signed feedback, strict renewal cone and actual relative escape',
        any(value > 0 for value in list(v)[1:])
        and any(value < 0 for value in list(v)[1:])
        and cone(v)
        and homogeneous(q, data['x'], data['D']) > 0
        and escapes(q, data['x'], data['D'], order),
    )
    checks.check(
        'signed row: every nonnegative-feedback support obstruction',
        support_obstruction(bits, degree, rank),
    )
    checks.check(
        'signed row: coefficient and binary-word corruption are rejected',
        not contact(p, q + Z, values, order)
        and not contact(
            p, q, coefficients(('1' if bits[0] == '0' else '0') + bits[1:]), order
        ),
    )
    checks.check(
        'support proof: rational base bound and both decreasing ratios',
        Fraction(517**2, 2) * Fraction(3, 4) ** 85 + Fraction(517, 2**170) < 1
        and Fraction(523, 517) ** 2 * Fraction(3, 4) < 1
        and Fraction(523, 4 * 517) < 1,
    )


def contact_module_control(checks: Checker) -> None:
    """Read the original primal/dual witnesses and check the new determinant use."""
    data = json.loads(OVERLAP.read_text())
    values = coefficients(data['bits'])
    rows: list[tuple[fmpq_poly, fmpq_poly]] = []
    checks.check(
        'contact module: exact word, both failed degrees and rank',
        data['bits'] == '0010111101100001011111011'
        and data['rank'] == 12
        and [row['degree'] for row in data['failures']] == [12, 13]
        and fmpq_mat([[values[i + j] for i in range(1, 13)] for j in range(12)]).det()
        != 0,
    )
    for row in data['failures']:
        degree = row['degree']
        qq = [Fraction(value) for value in row['Q']]
        dual = [Fraction(value) for value in row['dual']]
        q = fmpq_poly([fmpq(value.numerator, value.denominator) for value in qq])
        p = (q * fmpq_poly(values)).truncate(degree + 1)
        rows.append((p, q))
        cost = Fraction(row['cost'])
        checks.check(
            f'contact module degree {degree}: primal contact and exact dual optimum',
            qq[0] == 1
            and row['order'] == degree + 13
            and not (q * fmpq_poly(values) - p).truncate(row['order'])
            and sum(abs(qq[j]) / 7**j for j in range(1, degree + 1)) == cost > 1
            and all(
                abs(sum(dual[t] * values[degree + 1 - j + t] for t in range(12)))
                <= Fraction(1, 7**j)
                for j in range(1, degree + 1)
            )
            and -sum(dual[t] * values[degree + 1 + t] for t in range(12)) == cost,
        )
    p0, q0 = rows[0]
    p1, q1 = rows[1]
    discrepancy = (q0 * fmpq_poly(values) - p0)[25]
    checks.check(
        'contact module: nonzero discrepancy and distinct-function determinant',
        discrepancy == fmpq(9129984, 157)
        and p0 * q1 - p1 * q0 == -discrepancy * fmpq_poly([0, 1]) ** 25
        and data['failures'][0]['cost'] == '11517912378352/2173082090557'
        and data['failures'][1]['cost'] == '1138152282596068/266735445650471',
    )


def clock_controls(checks: Checker) -> None:
    """Check the quadratic binary prefix and the two failed unstable couplings."""
    t = 2 * Z**2
    for p, q in ((6, 7), (13, 14), (31, 32)):
        sp = sum((t**j for j in range(p)), fmpz_poly())
        sq = sum((t**j for j in range(q)), fmpz_poly())
        den = (1 - t) * sp * sq
        num = (1 + Z) * sp * sq + Z * (t ** (p - 1) * sq + t ** (q - 1) * sp)
        order, delta = 2 * p * q - 1, 2 * (p + q - 1)
        bits = ''.join(
            str(a) + str(1 - a)
            for m in range(p * q - 1)
            for a in [int((m + 1) % p == 0) + int((m + 1) % q == 0)]
        )
        values = coefficients(bits)
        next_value = 3 * 2 ** (p * q - 1)
        scaled_norm = Fraction(
            sum(abs(int(den[j])) << (delta - j) for j in range(delta + 1)), 2**delta
        )
        label = f'clocks p={p}, q={q}'
        checks.check(
            label + ': complete proper model and first forbidden ratio',
            math.gcd(p, q) == 1
            and len(bits) == order - 1
            and set(bits) == {'0', '1'}
            and num.degree() == delta - 1
            and den.degree() == delta
            and delta <= order - 5 * order // 8 - 1
            and num.gcd(den) == 1
            and content(num, den) == 1
            and contact(num, den, values, order)
            and contact(num, den, values + [next_value], order + 1)
            and next_value == 3 * values[-1]
            and order == delta**2 // 8 + delta // 2 - 1,
        )
        checks.check(
            label + ': affordable full-interval relative row',
            height(num, den) <= (p + 2) * 2 ** (p + q - 1)
            and scaled_norm == 2 * (1 - Fraction(1, 2**p)) * (1 + Fraction(1, 2**q)) < 2
            and 8 * homogeneous(den, 1, 4) >= 7 * 4**delta
            and escapes(den, 1, 4, order),
        )
        if p == 31:
            checks.check(
                'clocks: literal actual M=1928 prefix',
                contact(num, den, values[:1928], 1928)
                and escapes(den, 2**24, 3**17, 1928)
                and height(num, den) ** 4 < (3**17) ** 1928,
            )
        # The scalar coupled feedback is tested in the independent t variable.
        delay = p + q - 2
        b0 = (1 - Z**p) * (1 - Z**q)
        base_num = Z ** (p - 1) * (1 - Z**q) + Z ** (q - 1) * (1 - Z**p)
        coefficient = 49**delay
        coupled_den = b0 - coefficient * Z**delay
        full_den = b0 * coupled_den
        full_num = base_num * coupled_den + coefficient * Z**delay * b0
        response: list[int] = []
        for n in range(delay + 1):
            response.append(
                int(full_num[n])
                - sum(int(full_den[j]) * response[n - j] for j in range(1, n + 1))
            )
        checks.check(
            label + ': low-degree unstable coupling violates the first binary return',
            response[delay] == 1 + coefficient > 1
            and all(
                response[n] == int((n + 1) % p == 0) + int((n + 1) % q == 0)
                for n in range(delay)
            )
            and homogeneous(coupled_den, 2, 49) < 0
            and 2 * delay + 1 < order
            and 2 * coupled_den.degree() <= 5 * order // 8,
        )
        delayed_den = 1 - Z ** (p * q) - 49 ** (p * q - 1) * Z ** (p * q - 1)
        checks.check(
            label + ': delayed unstable pole survives but exceeds contact degree',
            delayed_den.gcd(b0) == 1
            and delayed_den[0] == 1
            and homogeneous(delayed_den, 2, 49) < 0
            and 2 * delayed_den.degree() == order + 1 > 5 * order // 8,
        )


def main() -> int:
    """Run the complete declared author check with optimization-safe failures."""
    evidence_parser(__doc__ or '').parse_args()
    checks = Checker()
    rotated_controls(checks)
    retry_controls(checks)
    signed_control(checks)
    contact_module_control(checks)
    clock_controls(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
