"""Exact checks for conductor obstructions and nonconstant residual rows.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick have identical full finite coverage. Expected runtime
is a few seconds. Uses Python integers, Fraction, python-flint and Checker,
on one thread. No search, source access, or cached success is used.

Reconstructs twelve conductor examples, including actual shifted plateaus
n=6,7,8,10; checks an explicit monomial complement and two residual repairs;
tests short exponent relations at both signs and zero, including noncoprime
run lengths; and checks a residual pair on the retained changing-bias word.
A separate nonbinary control tests the evaluated-conductor obstruction to
using only degree, coefficient height and determinant-root multiplicity.
A positive Fibonacci control retains continuous adjacent-ratio bounds,
testing the need for additional arithmetic structure.
Every row has its actual contact, integral normalization, evaluation,
denominator cancellation and error checked. Equal error/tail valuations
are never reported as an exact valuation.

The universal conductor, height and dimension arguments are proofs on the
owning pages. Finite checks prove neither arbitrary-choice selection nor L527.
The changing-bias inputs are the existing interval and arithmetic-selection
assets, read by path. No lattice discovery or frozen checker is run.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from fractions import Fraction
from functools import reduce
from itertools import pairwise
from math import gcd, isqrt, lcm
from pathlib import Path

from flint import ctx, fmpq_poly

from tools import Checker, evidence_parser

ctx.threads = 1
Z = fmpq_poly([0, 1])
CONSTRUCTION = Path(__file__).resolve().parents[2]


def require(ok: bool, message: str) -> None:
    """Structural guards survive optimized Python."""
    if not ok:
        raise ValueError(message)


def integers(poly: fmpq_poly) -> list[int]:
    """Read an integral polynomial without rounding rational coefficients."""
    require(all(c.denominator == 1 for c in poly.coeffs()), 'nonintegral row')
    return [int(c) for c in poly.coeffs()] or [0]


def v2(value: int) -> int:
    """Refuse a finite valuation of zero."""
    require(value != 0, 'valuation of zero')
    value = abs(value)
    return (value & -value).bit_length() - 1


def homogeneous(poly: fmpq_poly, x: int, den: int, degree: int) -> int:
    """Evaluate both entries at the same explicit homogeneous degree."""
    coefficients = integers(poly)
    require(len(coefficients) <= degree + 1, 'homogeneous degree too small')
    value, power = 0, 1
    for index in range(degree, -1, -1):
        coefficient = coefficients[index] if index < len(coefficients) else 0
        value = value * x + coefficient * power
        power *= den
    return value


def prefix(bits: list[int]) -> list[int]:
    """Include the final coefficient controlling the literal omitted tail."""
    require(set(bits) <= {0, 1}, 'nonbinary input')
    result = [1]
    for bit in bits:
        result.append(result[-1] << bit)
    return result


@dataclass
class Row:
    """Integer numerator and denominator, preserving their common z powers."""

    p: fmpq_poly
    q: fmpq_poly

    @property
    def degree(self) -> int:
        """Return the common degree used to homogenize both entries."""
        return max(self.p.degree(), self.q.degree())

    @property
    def height(self) -> int:
        """Return the largest absolute integer coefficient."""
        return max(abs(c) for poly in (self.p, self.q) for c in integers(poly))

    def primitive(self) -> tuple[Row, int]:
        """Divide only the joint integer content and return that content."""
        coefficients = integers(self.p) + integers(self.q)
        content = reduce(gcd, coefficients)
        require(content > 0, 'zero row')
        return Row(self.p / content, self.q / content), content


def contact(row: Row, coefficients: list[int], order: int) -> bool:
    """Check the defining polynomial congruence, not an expected summary."""
    return (row.q * fmpq_poly(coefficients[:order]) - row.p) % Z**order == 0


def metrics(row: Row, bits: list[int], depth: int) -> dict:
    """Price the actual cleared form and its gcd on both sides."""
    den = 3**depth
    a = den.bit_length() - 3
    x = 1 << a
    require(4 * x < den < 8 * x, 'incorrect plateau point')
    degree, length = row.degree, len(bits)
    coefficients = prefix(bits)
    ph = homogeneous(row.p, x, den, degree)
    qh = homogeneous(row.q, x, den, degree)
    hh = homogeneous(fmpq_poly(coefficients[:length]), x, den, length - 1)
    uu, vv = (den - 2**depth) * ph, den * qh
    common = gcd(uu, vv)
    require(common > 0, 'zero evaluated pair')
    size = (abs(uu) + abs(vv)) // common
    error = qh * hh - ph * den ** (length - 1)
    e = v2(error) if error else None
    tail = a * length + sum(bits) + v2(qh) if qh else None
    actual = None
    if e is not None and tail is not None and e != tail:
        actual = min(e, tail) - v2(common) - size.bit_length()
    return {
        'degree': degree,
        'bits': row.height.bit_length(),
        'formal': a * length - v2(common) - size.bit_length(),
        'actual': actual,
        'e': e,
        'tail': tail,
        'gcd_v2': v2(common),
    }


def literal_check(
    checks: Checker, row: Row, bits: list[int], depth: int, label: str
) -> None:
    """Compare direct inverse blocks, the polynomial tail and the integer form."""
    den, length = 3**depth, len(bits)
    a = den.bit_length() - 3
    x = 1 << a
    coefficients = prefix(bits)
    hh = homogeneous(fmpq_poly(coefficients[:length]), x, den, length - 1)
    ph = homogeneous(row.p, x, den, row.degree)
    qh = homogeneous(row.q, x, den, row.degree)
    ok = True
    for after in (-1, 1, 3):
        y = Fraction(
            -(den - 2**depth) * hh + x**length * coefficients[-1] * after,
            den**length,
        )
        direct = Fraction(after)
        for bit in reversed(bits):
            direct = Fraction(x * 2**bit, den) * direct - Fraction(den - 2**depth, den)
        integer = y.denominator * (den - 2**depth) * ph + y.numerator * den * qh
        size_bound = (
            2
            * max(abs(y.numerator), y.denominator)
            * (row.degree + 1)
            * row.height
            * den ** (row.degree + 1)
        )
        ok &= (
            direct == y
            and y.denominator % 2 == 1
            and (integer == 0 or v2(integer) >= a * length)
            and abs(integer) <= size_bound
        )
    checks.check(f'{label}: literal inverse blocks and cleared-form bounds', ok)


def period(h: int, ell: int, length: int) -> tuple[Row, list[int], list[int]]:
    """Construct the two-run period model and its literal coefficient prefix."""
    require(h >= 1 and ell >= 1 and length >= 2 * (h + ell), 'period scope')
    bits = [int(i % (h + ell) < h) for i in range(length)]
    coefficients = prefix(bits)
    return (
        Row(fmpq_poly(coefficients[: h + ell]), 1 - 2**h * Z ** (h + ell)),
        bits,
        coefficients,
    )


def short_relation(h: int, p: int, cap: int) -> tuple[int, int, int]:
    """Finite exact construction behind the circle pigeonhole argument."""
    candidates = []
    for t in range(1, cap + 1):
        lower = h * t // p
        for v in (lower, lower + 1):
            if 0 <= v <= t:
                r = h * t - p * v
                candidates.append((abs(r), t, v, r))
    delta, t, v, r = min(candidates)
    require(delta * (cap + 1) <= p, 'short-relation bound')
    return t, v, r


def relation_row(
    model: Row, h: int, ell: int, length: int, cap: int
) -> tuple[Row, fmpq_poly, int, int, int, tuple[int, int, int]]:
    """Construct an integral row; return its unshortened scale and content."""
    p, gamma = h + ell, 2**h
    t, v, r = short_relation(h, p, cap)
    w, delta = max(0, -r), abs(r)
    geometric = sum((gamma**j * Z ** (h * j) for j in range(t)), fmpq_poly())
    residual = 1 - gamma ** (t - v) * Z**r if r >= 0 else Z**w - gamma ** (t - v)
    multiplier = Z ** (length + w - 1) * (1 - Z) * (1 - 2 * Z) * geometric
    scale = gamma ** ((length + w + 1 + h * (t - 1)) // p)
    q = scale * (multiplier % model.q)
    numerator, remainder = divmod(q * model.p - scale * Z**length * residual, model.q)
    require(remainder == 0, 'residual division failed')
    row, content = Row(numerator, q).primitive()
    bound = 6 * scale * t * gamma ** (t - 1) * 2 ** (length - p + delta)
    return row, residual, scale, content, bound, (t, v, r)


def near_balanced(p: int) -> tuple[int, int]:
    """Choose coprime run lengths with difference at most four."""
    if p % 2:
        h = (p - 1) // 2
    elif p % 4 == 0:
        h = p // 2 - 1
    else:
        h = p // 2 - 2
    return h, p - h


def conductor_case(
    checks: Checker, h: int, ell: int, length: int, n: int | None = None
) -> None:
    """Check one compulsory divisor, its expensive complement and its repair."""
    p, degree, gamma = h + ell, length - h - ell, 2**h
    require(h >= 2 and ell >= 2 and gcd(h, ell) == 1, 'conductor scope')
    require(degree == 5 * length // 8, 'conductor degree rule')
    model, bits, coefficients = period(h, ell, length)
    cc, tt = 1 - gamma * Z**h, (1 - Z) * (1 - 2 * Z)
    label = f'conductor h={h}, ell={ell}, M={length}'
    gg, inverse, other = model.p.xgcd(model.q)
    checks.check(
        f'{label}: reduced model, switch identity and exact contact',
        gg == 1
        and inverse * model.p + other * model.q == 1
        and tt * model.p == Z * cc + (1 - 2 * Z) * model.q
        and contact(model, coefficients, length),
    )
    modulus = 2 ** (h * ell) - 1
    cancel = (2**h - 1) * (2**ell - 1)
    require(modulus % cancel == 0, 'nonintegral conductor')
    divisor = modulus // cancel
    u = pow(h, -1, ell)
    point = pow(pow(2, h * u, modulus), -1, modulus)
    checks.check(
        f'{label}: quotient-ring root and exact multiplier gcd',
        pow(point, h, modulus) * gamma % modulus == 1
        and pow(point, p, modulus) * gamma % modulus == 1
        and gcd(modulus, 1 - point) == gamma - 1
        and gcd(modulus, 1 - 2 * point) == 2**ell - 1
        and gcd(modulus, (1 - point) * (1 - 2 * point)) == cancel
        and divisor > 2 ** (h * ell - p),
    )
    q = (Z**length * inverse) % model.q
    numerator, remainder = divmod(q * model.p - Z**length, model.q)
    require(remainder == 0, 'complement division failed')
    scale = lcm(*(int(c.denominator) for poly in (numerator, q) for c in poly.coeffs()))
    complement, _ = Row(scale * numerator, scale * q).primitive()
    top = int(complement.p[degree])
    checks.check(
        f'{label}: primitive complementary row meets the necessary divisor',
        complement.p.degree() == degree
        and complement.q.degree() < p
        and top != 0
        and top % divisor == 0
        and complement.q * model.p - complement.p * model.q == gamma * top * Z**length
        and contact(complement, coefficients, length),
    )
    gap = ell - h
    require(gap in (1, 2, 4), 'near-balanced repair scope')
    residual = Z**gap - gamma
    checks.check(
        f'{label}: short residual identity',
        Z**gap * (1 + gamma * Z**h) * cc == residual + gamma * model.q,
    )
    scale_low = gamma ** ((length + h + gap + 1) // p)
    q_low = scale_low * ((Z ** (length + gap - 1) * tt * (1 + gamma * Z**h)) % model.q)
    p_low, remainder_low = divmod(
        q_low * model.p - scale_low * Z**length * residual, model.q
    )
    require(remainder_low == 0, 'short repair division failed')
    repair, content = Row(p_low, q_low).primitive()
    checks.check(
        f'{label}: integral repair with priced degree and height',
        content * (repair.q * model.p - repair.p * model.q)
        == scale_low * Z**length * residual
        and repair.p.degree() == degree + gap
        and repair.q.degree() < p
        and contact(repair, coefficients, length)
        and repair.height <= 6 * scale_low * (1 + gamma) * 2 ** (degree + gap),
    )
    if n is None:
        return
    k, depth = 2**n, n + 6
    require(length == (8 * k + depth - 1) // depth, 'actual window prescription')
    den = 3**depth
    x = 1 << (den.bit_length() - 3)
    ah, bh = homogeneous(model.p, x, den, p), homogeneous(model.q, x, den, p)
    ph = homogeneous(repair.p, x, den, repair.degree)
    qh = homogeneous(repair.q, x, den, repair.degree)
    eh = x**gap - gamma * den**gap
    checks.check(
        f'{label}: actual shifted plateau and independent evaluated rows',
        k + length - 1 <= 2 ** (n + 1) - 2
        and eh < 0
        and content * (ah * qh - ph * bh) == scale_low * x**length * eh,
    )
    data = metrics(repair, bits, depth)
    print(f'  n={n} repair={data}, formal after 3k+2={data["formal"] - 3 * k - 2}')
    if n == 7:
        checks.check(
            'finite n=7 failure is retained', data['formal'] - 3 * k - 2 == -65
        )
    if n == 10:
        cm, pm = metrics(complement, bits, depth), metrics(model, bits, depth)
        scale_old = gamma ** ((length + 1) // p)
        q_old = scale_old * ((Z ** (length - 1) * tt) % model.q)
        p_old, rem_old = divmod(q_old * model.p - scale_old * Z**length * cc, model.q)
        require(rem_old == 0, 'long residual division failed')
        old, _ = Row(p_old, q_old).primitive()
        om = metrics(old, bits, depth)
        checks.check(
            'M512: large conductor and failed monomial certificate after actual gcd',
            divisor.bit_length() == 9024
            and complement.height.bit_length() == 9119
            and top % 3 != 0
            and cm['formal'] - 3 * k - 2 == -8285
            and cm['actual'] - 3 * k - 2 == -8095,
        )
        checks.check(
            'M512: a small but over-degree residual still fails',
            old.degree == 415
            and old.height.bit_length() == 191
            and contact(old, coefficients, length)
            and om['formal'] - 3 * k - 2 == -1524
            and om['actual'] - 3 * k - 2 == -1334,
        )
        checks.check(
            'M512: short residual repairs degree, actual error and nonvanishing',
            data['degree'] == 322
            and data['bits'] == 191
            and data['e'] == 12012
            and data['tail'] == 12797
            and data['gcd_v2'] == 736
            and data['formal'] - 3 * k - 2 == 592
            and data['actual'] - 3 * k - 2 == 828,
        )
        checks.check(
            'period row: tied error valuations do not give an exact error',
            pm['e'] == pm['tail'] == 12061
            and pm['actual'] is None
            and pm['degree'] == 192
            and pm['bits'] == 96
            and pm['formal'] - 3 * k - 2 == 3831,
        )
        literal_check(checks, repair, bits, depth, 'M512 repaired row')


def relation_cases(checks: Checker) -> None:
    """Check exponent relations of both signs, zero and noncoprime periods."""
    cases = (
        (1, 17, 4),
        (17, 1, 4),
        (5, 8, 3),
        (8, 5, 3),
        (6, 10, 4),
        (9, 9, 4),
        (13, 34, 5),
        (34, 13, 5),
        (73, 119, 4),
        (119, 73, 4),
        (31, 161, 4),
    )
    signs = set()
    for h, ell, cap in cases:
        p, length = h + ell, 8 * (h + ell) // 3
        model, bits, coefficients = period(h, ell, length)
        row, residual, scale, content, bound, (t, v, r) = relation_row(
            model, h, ell, length, cap
        )
        signs.add((r > 0) - (r < 0))
        delta = abs(r)
        checks.check(
            f'relation ({h},{ell};J={cap}): integral contact, degree and height',
            1 <= t <= cap
            and 0 <= v <= t
            and r == h * t - p * v
            and delta * (cap + 1) <= p
            and content * (row.q * model.p - row.p * model.q)
            == scale * Z**length * residual
            and row.p.degree() == length - p + delta
            and row.q.degree() < p
            and row.height <= bound
            and contact(row, coefficients, length),
        )
        depth, den = 16, 3**16
        x = 1 << (den.bit_length() - 3)
        eh = homogeneous(residual, x, den, delta)
        determinant = homogeneous(model.p, x, den, p) * homogeneous(
            row.q, x, den, row.degree
        ) - homogeneous(model.q, x, den, p) * homogeneous(row.p, x, den, row.degree)
        checks.check(
            f'relation ({h},{ell};J={cap}): actual evaluated determinant',
            eh != 0 and content * determinant == scale * x**length * eh,
        )
    checks.check(
        'short-relation controls cover both signs and zero', signs == {-1, 0, 1}
    )
    depth, k = 18, 4096
    length = (8 * k + depth - 1) // depth
    p = length - 5 * length // 8
    h, cap = 2 * p // 5, isqrt(depth - 1) + 1
    model, bits, _ = period(h, p - h, length)
    smaller, _, _, _, _, _ = relation_row(model, h, p - h, length, isqrt(depth))
    smaller_data = metrics(smaller, bits, depth)
    checks.check(
        'unbalanced actual window: floor-sqrt depth failure is retained',
        smaller.degree == 1274 and smaller_data['formal'] - 3 * k - 2 == -1203,
    )
    row, _, _, _, _, relation = relation_row(model, h, p - h, length, cap)
    data = metrics(row, bits, depth)
    print(f'  unbalanced n=12 relation={relation}, metrics={data}')
    checks.check(
        'unbalanced actual window: ceil-sqrt depth repair beats the universal prefix',
        row.degree < length and data['formal'] > 3 * k + 2,
    )


def changing_bias(checks: Checker) -> None:
    """Compose two retained short rows into a direct nonconstant residual."""
    old = json.loads((CONSTRUCTION / 'evidence/assets/witnesses.json').read_text())
    span = json.loads(
        (
            CONSTRUCTION / 'arithmetic_selection/evidence/assets/spanning_witness.json'
        ).read_text()
    )
    source = next(row for row in old['plateau_rows'] if row['label'] == 'changing_bias')
    require(source['bits'] == span['bits'], 'different retained choice words')
    bits, length = list(map(int, source['bits'])), 512
    coefficients = prefix(bits)
    model = Row(fmpq_poly(source['P']), fmpq_poly(source['Q']))
    second = Row(fmpq_poly(span['P']), fmpq_poly(span['Q']))
    degree = model.q.degree()
    leading, other = model.q[degree], second.q[degree]
    row, _ = Row(
        leading * second.p - other * model.p,
        leading * second.q - other * model.q,
    ).primitive()
    determinant = row.q * model.p - row.p * model.q
    residual, rem = divmod(determinant, Z**length)
    checks.check(
        'changing bias: direct residual without inversion of the first model',
        model.p.gcd(model.q).degree() == 0
        and contact(model, coefficients, length)
        and contact(row, coefficients, length)
        and row.q.degree() < degree
        and rem == 0
        and residual != 0
        and residual.degree() <= row.degree + degree - length,
    )
    depth, den = 16, 3**16
    x = 1 << (den.bit_length() - 3)
    evaluated = homogeneous(model.p, x, den, model.degree) * homogeneous(
        row.q, x, den, row.degree
    ) - homogeneous(model.q, x, den, model.degree) * homogeneous(
        row.p, x, den, row.degree
    )
    scale_degree = row.degree + model.degree - length
    checks.check(
        'changing bias: actual residual has nonzero value at the plateau point',
        evaluated != 0
        and evaluated == x**length * homogeneous(residual, x, den, scale_degree),
    )
    first_data, second_data = metrics(model, bits, depth), metrics(row, bits, depth)
    print(f'  changing bias model={first_data}, residual row={second_data}')
    checks.check(
        'changing bias: both primitive forms beat the universal shifted-prefix bound',
        first_data['formal'] > 3 * 1024 + 2 and second_data['formal'] > 3 * 1024 + 2,
    )


def rational_point_conductor(checks: Checker) -> None:
    """A nonbinary model prevents an unqualified local correction theorem."""
    for length, p, depth, slack in ((32, 12, 8, 4), (512, 192, 16, 4)):
        degree, den = length - p, 3**depth
        x = 1 << (den.bit_length() - 3)
        root = den * Z - x
        bb = 1 - Z**p
        aa = bb + Z * root
        model = Row(aa, bb)
        quotient, remainder = divmod(Z**length, bb)
        short = Row(remainder - Z * root * quotient, remainder)
        determinant = short.q * aa - short.p * bb
        coefficients = [
            int(i == 0)
            - (x if i >= 1 and (i - 1) % p == 0 else 0)
            + (den if i >= 2 and (i - 2) % p == 0 else 0)
            for i in range(length)
        ]
        label = f'nonbinary point conductor M={length}, p={p}, d={depth}'
        checks.check(
            f'{label}: short formal pair, unit constant and nonbinary coefficients',
            model.p.gcd(model.q) == 1
            and contact(model, coefficients, length)
            and contact(short, coefficients, length)
            and model.degree == p
            and short.degree == degree + 2
            and max(model.height, short.height) <= den + 1
            and coefficients[0] == 1
            and coefficients[1] == -x,
        )
        evaluated = homogeneous(short.q, x, den, short.degree) * homogeneous(
            aa, x, den, p
        ) - homogeneous(short.p, x, den, short.degree) * homogeneous(bb, x, den, p)
        checks.check(
            f'{label}: exactly one determinant root and collapsed evaluation',
            determinant == Z ** (length + 1) * root
            and root.gcd(Z) == 1
            and evaluated == 0
            and homogeneous(bb, x, den, p) != 0,
        )
        conductor = den**p - x**p
        inverse_numerator = fmpq_poly([den**j * x ** (p - 1 - j) for j in range(p)])
        checks.check(
            f'{label}: explicit complementary residual at the conductor price',
            root * inverse_numerator == den**p * Z**p - x**p
            and gcd(conductor, x * den) == 1,
        )
        qq = (Z ** (length - 1) * inverse_numerator) % bb
        pp, rem = divmod(qq * aa - conductor * Z**length, bb)
        require(rem == 0, 'point-conductor complement division failed')
        complement = Row(pp, qq)
        integers(pp)
        integers(qq)
        residual = complement.q * aa - complement.p * bb
        lower = Fraction(
            (den - x) * conductor,
            (den + x + 4) * den ** (slack + 1),
        )
        checks.check(
            f'{label}: integral nonzero complement and compulsory height bound',
            complement.p.degree() == degree
            and complement.q.degree() < p
            and residual == conductor * Z**length
            and contact(complement, coefficients, length)
            and complement.height >= lower
            and 2 * lower > den ** (p - slack - 2),
        )
        shift = length % p
        scalar = x**shift * den ** (p - shift)
        corrected_p, rem_p = divmod(conductor * short.p - scalar * aa, root)
        corrected_q, rem_q = divmod(conductor * short.q - scalar * bb, root)
        corrected = Row(corrected_p, corrected_q)
        integers(corrected_p)
        integers(corrected_q)
        checks.check(
            f'{label}: local elimination removes the root without degree growth',
            rem_p == 0
            and rem_q == 0
            and corrected.degree <= degree + 1
            and corrected.q * aa - corrected.p * bb == conductor * Z ** (length + 1)
            and contact(corrected, coefficients, length)
            and corrected.height >= lower,
        )
        print(
            f'  point conductor M={length}: input bits={short.height.bit_length()}, '
            f'complement bits={complement.height.bit_length()}, '
            f'forced height at degree <=L+{slack} exceeds '
            f'2^{lower.numerator.bit_length() - lower.denominator.bit_length() - 1}'
        )


def positive_point_conductor(checks: Checker) -> None:
    """Keep positivity and ratio bounds while testing the discrete constraint."""
    for length, p, depth in ((128, 46, 8), (512, 190, 16)):
        den = 3**depth
        x = 1 << (den.bit_length() - 3)
        root, base, cycle = den * Z - x, 1 - Z - Z**2, 1 - Z**p
        fib = [1, 1]
        while len(fib) <= length:
            fib.append(fib[-1] + fib[-2])
        start = next(i for i in range(5, length) if fib[i - 2] >= den + 2 * x)
        require(p >= start + 4, 'positive conductor pulse separation')
        aa, bb = cycle + Z**start * root * base, cycle * base
        model = Row(aa, bb)
        quotient, remainder = divmod(Z ** (length - start), cycle)
        short = Row(remainder - Z**start * root * base * quotient, remainder * base)
        coefficients = [
            fib[i]
            - (x if i >= start and (i - start) % p == 0 else 0)
            + (den if i >= start + 1 and (i - start - 1) % p == 0 else 0)
            for i in range(length + 1)
        ]
        label = f'positive point conductor M={length}, p={p}, d={depth}'
        checks.check(
            f'{label}: positive coefficients and adjacent ratios in [1,2]',
            coefficients[0] == 1
            and all(0 < a <= b <= 2 * a for a, b in pairwise(coefficients))
            and coefficients[2:4] == [2, 3],
        )
        checks.check(
            f'{label}: reduced short formal rows with exact contact',
            aa.gcd(bb) == 1
            and model.degree == p + 2
            and short.degree == length - p + 3
            and max(model.height, short.height) <= den + x + 1
            and contact(model, coefficients, length)
            and contact(short, coefficients, length)
            and short.q * aa - short.p * bb == Z**length * root * base**2,
        )
        checks.check(
            f'{label}: single root and nonzero proportional evaluations',
            homogeneous(base, x, den, 2) == den**2 - x * den - x**2 > 0
            and homogeneous(bb, x, den, p + 2) != 0
            and homogeneous(short.q, x, den, short.degree) != 0,
        )
        conductor, slack = den**p - x**p, 6
        lower = Fraction(
            (den - x) * conductor,
            (8 + 3 * (den + x)) * den ** (slack + 1),
        )
        shift = (length - start) % p
        scalar = x**shift * den ** (p - shift)
        pp, rem_p = divmod(conductor * short.p - scalar * aa, root)
        qq, rem_q = divmod(conductor * short.q - scalar * bb, root)
        corrected = Row(pp, qq)
        integers(pp)
        integers(qq)
        checks.check(
            f'{label}: explicit priced correction with unchanged order',
            rem_p == 0
            and rem_q == 0
            and corrected.degree <= length - p + 2
            and contact(corrected, coefficients, length)
            and corrected.q * aa - corrected.p * bb == conductor * Z**length * base**2
            and corrected.height >= lower
            and gcd(conductor, x * den) == 1,
        )
        print(
            f'  positive conductor M={length}: s={start}, '
            f'input bits={max(model.height, short.height).bit_length()}, '
            f'corrected bits={corrected.height.bit_length()}, '
            f'forced height at degree <=L+{slack} exceeds '
            f'2^{lower.numerator.bit_length() - lower.denominator.bit_length() - 1}'
        )


def main() -> int:
    """Run the complete finite evidence set without discovery or cached output."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    for h in (2, 3, 4, 7, 8, 15, 31, 47):
        conductor_case(checks, h, h + 1, 8 * (2 * h + 1) // 3)
    for n in (6, 7, 8, 10):
        depth, k = n + 6, 2**n
        length = (8 * k + depth - 1) // depth
        h, ell = near_balanced(length - 5 * length // 8)
        conductor_case(checks, h, ell, length, n)
    relation_cases(checks)
    changing_bias(checks)
    rational_point_conductor(checks)
    positive_point_conductor(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
