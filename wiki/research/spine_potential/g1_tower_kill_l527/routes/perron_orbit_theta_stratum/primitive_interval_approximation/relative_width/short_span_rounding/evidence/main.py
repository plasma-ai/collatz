"""Exact controls for rounding a real direction in a short contact span.

Default and --quick have identical coverage and write no files. The inputs
are two existing rows on one fixed 64-coefficient binary word, plus the
formula-defined constant word at actual n=11. Checks cover complete contact,
relative norms, integer rounding, height, content and common factors. One
control changes the leading valuation and fails if the scale is omitted.
An explicitly nonbinary rational model checks the price of an evaluated
combination after exact division; it is not a binary obstruction.
Exact integer/rational arithmetic, one python-flint thread, a few seconds.
These controls do not prove a uniform real-width or short-span premise.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path

from flint import ctx, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
BASE = Path(__file__).resolve().parents[2]
GOOD = BASE / 'signed_selection/evidence/assets/signed_cone_row.json'
BAD = BASE / 'evidence/assets/coprime_slab_rows.json'
Z = fmpz_poly([0, 1])


def height(*polys: fmpz_poly) -> int:
    """Return the joint coefficient height."""
    return max(abs(int(a)) for poly in polys for a in poly)


def norm(poly: fmpz_poly) -> Fraction:
    """Return the exact weighted coefficient norm at radius 1/2."""
    degree = poly.degree()
    if degree < 0:
        return Fraction(0)
    return Fraction(
        sum(abs(int(poly[j])) << (degree - j) for j in range(degree + 1)),
        1 << degree,
    )


def value(poly: fmpz_poly, x: int, den: int) -> Fraction:
    """Evaluate by homogenization before one rational reduction."""
    degree = poly.degree()
    if degree < 0:
        return Fraction(0)
    total, power = int(poly[degree]), den
    for j in range(degree - 1, -1, -1):
        total = total * x + int(poly[j]) * power
        power *= den
    return Fraction(total, den**degree)


def contact(p: fmpz_poly, q: fmpz_poly, values: list[int]) -> bool:
    """Check every contact coefficient, including the numerator."""
    return not (q * fmpz_poly(values) - p).truncate(len(values))


def epsilon(order: int, x: int, den: int) -> Fraction:
    """Return the actual relative tolerance."""
    ratio = Fraction(2 * x, den)
    return ratio**order / (1 - ratio)


def escapes(poly: fmpz_poly, x: int, den: int, order: int) -> bool:
    """Test strict relative escape, with no floating point."""
    return abs(value(poly, x, den)) > epsilon(order, x, den) * norm(poly)


def nearest(number: Fraction) -> int:
    """Round with the convention floor(number+1/2), also for negatives."""
    return (2 * number.numerator + number.denominator) // (2 * number.denominator)


def ceil_fraction(number: Fraction) -> int:
    """Return the exact ceiling of a rational number."""
    return -(-number.numerator // number.denominator)


def primitive(p: fmpz_poly, q: fmpz_poly) -> tuple[fmpz_poly, fmpz_poly, int]:
    """Remove content and the polynomial gcd; return the removed degree."""
    common = math.gcd(*(int(a) for poly in (p, q) for a in poly))
    p = fmpz_poly([int(a) // common for a in p])
    q = fmpz_poly([int(a) // common for a in q])
    factor = p.gcd(q)
    return p // factor, q // factor, factor.degree()


def fixed_word_rounding(check: Checker) -> None:
    """Price a real perturbation without clearing its large denominator."""
    good = json.loads(GOOD.read_text())
    bad = json.loads(BAD.read_text())
    bad_row = next(row for row in bad['rows'] if row['label'] == 'negative_quotient')
    order, degree = good['M'], good['L']
    x, den = good['x'], good['D']
    bits = good['bits'][: order - 1]
    check.check(
        'fixed full word agrees across both assets', bits == bad['bits'][: order - 1]
    )
    check.check(
        'fixed word has exactly the required binary transitions',
        len(bits) == order - 1 and set(bits) <= {'0', '1'},
    )
    values = [1]
    for bit in bits:
        values.append(values[-1] << int(bit))
    p0, q0 = fmpz_poly(good['P']), fmpz_poly(good['Q'])
    p1, q1 = fmpz_poly(bad_row['P']), fmpz_poly(bad_row['Q'])
    check.check('first retained pair has complete contact', contact(p0, q0, values))
    check.check('second retained pair has complete contact', contact(p1, q1, values))
    check.check(
        'retained pairs have different rational functions', bool(p0 * q1 - p1 * q0)
    )
    check.check(
        'retained denominator degrees fit',
        max(p0.degree(), q0.degree(), p1.degree(), q1.degree()) <= degree,
    )
    check.check('first retained pair escapes', escapes(q0, x, den, order))
    check.check('second retained pair fails escape', not escapes(q1, x, den, order))

    clearing = (1 << (order * order)) + 1
    pc, qc = clearing * p0 + p1, clearing * q0 + q1
    target_norm = norm(qc)
    # The normalized real direction is (clearing*R0+R1)/N(qc).
    alpha = [Fraction(clearing, 1) / target_norm, 1 / target_norm]
    tol = epsilon(order, x, den)
    check.check(
        'real perturbation has the factor-two margin',
        abs(value(qc, x, den)) >= 2 * tol * target_norm,
    )
    cleared_p, cleared_q, removed = primitive(pc, qc)
    check.check('large clearing has no polynomial cancellation', removed == 0)

    bound = height(p0, q0, p1, q1)
    scale = ceil_fraction(Fraction(8 * bound, 1) / tol)
    multipliers = [nearest(scale * a) for a in alpha]
    pr = multipliers[0] * p0 + multipliers[1] * p1
    qr = multipliers[0] * q0 + multipliers[1] * q1
    price = 12 * bound * (1 << (2 * order + degree))
    check.check(
        'rounded coefficient errors are at most one half',
        all(
            abs(Fraction(n) - scale * a) <= Fraction(1, 2)
            for n, a in zip(multipliers, alpha, strict=True)
        ),
    )
    check.check('rounded perturbation retains full contact', contact(pr, qr, values))
    check.check(
        'rounded perturbation passes the actual relative test',
        escapes(qr, x, den, order),
    )
    check.check(
        'rounded perturbation pays the proved height bound', height(pr, qr) <= price
    )
    check.check(
        'direct primitive clearing costs more than that bound',
        height(cleared_p, cleared_q) > price,
    )
    pf, qf, _ = primitive(pr, qr)
    check.check('final perturbation quotient retains contact', contact(pf, qf, values))
    check.check(
        'final perturbation quotient is tested for relative escape',
        escapes(qf, x, den, order),
    )
    changed = pf + fmpz_poly([1])
    check.check(
        'a changed numerator fails the full contact check',
        not contact(changed, qf, values),
    )
    print(
        f'fixed control: clearing {height(cleared_p, cleared_q).bit_length()} bits; rounded {height(pr, qr).bit_length()} bits; final {height(pf, qf).bit_length()} bits'
    )


def changed_valuation(check: Checker) -> None:
    """At actual n=11, rounding introduces a nonzero constant coefficient."""
    n = 11
    k, d = 1 << n, n + 6
    den = 3**d
    a = den.bit_length() - 3
    x = 1 << a
    order = (16 * k + d - 1) // d
    degree = 5 * order // 8
    v = degree - 2
    h = (2 * order + 2 + a - 1) // a
    mask = fmpz_poly([1 - x, den]) ** h
    power = Z**v
    p0, p1 = mask + power, 2 * mask + power
    q0, q1 = (1 - Z) * p0, (1 - Z) * p1
    values = [1] * order  # The full word is 0^(M-1).
    check.check(
        'actual logarithmic parameters are (1928,1205)', (order, degree) == (1928, 1205)
    )
    check.check(
        'actual evaluation point is in the required interval',
        Fraction(1, 8) < Fraction(x, den) < Fraction(1, 4),
    )
    check.check(
        'both mixed generators have full contact',
        contact(p0, q0, values) and contact(p1, q1, values),
    )
    check.check(
        'both mixed generators fit the degree cap',
        max(p0.degree(), q0.degree(), p1.degree(), q1.degree()) <= degree,
    )
    check.check(
        'each mixed generator fails relative escape',
        not escapes(q0, x, den, order) and not escapes(q1, x, den, order),
    )

    normalizer = Fraction(1 << (v + 1), 3)
    alpha = [2 * normalizer, -normalizer]
    # 2R0-R1=(z^v,(1-z)z^v), whose Q norm is 3/2^(v+1).
    target_q = (1 - Z) * power
    tol = epsilon(order, x, den)
    check.check(
        'target has normalized denominator norm one', normalizer * norm(target_q) == 1
    )
    check.check(
        'high-valuation real target has factor-two escape',
        normalizer * abs(value(target_q, x, den)) >= 2 * tol,
    )
    bound = height(p0, q0, p1, q1)
    scale = ceil_fraction(Fraction(8 * bound, 1) / tol)
    # At most two increments enforce an explicit nonzero rounding error.
    while (scale * (1 << (v + 1))) % 3 != 1:
        scale += 1
    multipliers = [nearest(scale * z) for z in alpha]
    pr = multipliers[0] * p0 + multipliers[1] * p1
    qr = multipliers[0] * q0 + multipliers[1] * q1
    check.check(
        'rounding introduces exactly one copy of the mask',
        multipliers[0] + 2 * multipliers[1] == 1,
    )
    check.check(
        'the rounded row has valuation zero instead of v',
        int(pr[0]) != 0 and int(qr[0]) != 0 and v > 0,
    )
    check.check(
        'rounding still retains every contact equation', contact(pr, qr, values)
    )
    check.check(
        'rounding still gives strict relative escape', escapes(qr, x, den, order)
    )
    check.check(
        'the small extra scale increments retain the bound',
        height(pr, qr) <= 12 * bound * (1 << (2 * order + degree)),
    )
    check.check('the actual row is below D^(M/4)', height(pr, qr) ** 4 < den**order)
    check.check(
        'normalization into the integer kernel costs one here', values[degree + 1] == 1
    )

    short_multipliers = [nearest(z) for z in alpha]
    short_q = short_multipliers[0] * q0 + short_multipliers[1] * q1
    check.check(
        'rounding without the prescribed scale fails escape',
        not escapes(short_q, x, den, order),
    )
    pf, qf, removed = primitive(pr, qr)
    check.check(
        'general cancellation is explicit on this control',
        removed == pr.degree() and pf == 1 and qf == 1 - Z,
    )
    check.check(
        'cancelled control has full contact and strict escape',
        contact(pf, qf, values) and escapes(qf, x, den, order),
    )
    print(
        f'valuation control: v={v} becomes 0; generator {bound.bit_length()} bits; rounded {height(pr, qr).bit_length()} bits'
    )


def evaluated_combination(check: Checker) -> None:
    """Check the separate nonbinary saturation price control at actual n=8."""
    n = 8
    k, d = 1 << n, n + 6
    den = 3**d
    x = 1 << (den.bit_length() - 3)
    order = (16 * k + d - 1) // d
    degree = 5 * order // 8
    period = order - degree + 2
    root = fmpz_poly([-x, den])
    b = 1 - Z**period
    a = b + Z * root
    quotient, remainder = divmod(Z**order, b)
    p1, q1 = remainder - Z * root * quotient, remainder
    values = [0] * order
    values[0] = 1
    for j in range(1, order, period):
        values[j] = -x
        if j + 1 < order:
            values[j + 1] = den
    check.check('comparison explicitly fails the positive binary domain', values[1] < 0)
    check.check(
        'comparison parameters fit the claimed degree range',
        order >= 2 * period and period >= 3 and degree == order - period + 2,
    )
    check.check('comparison model is primitive', a.gcd(b).degree() == 0)
    check.check(
        'both comparison rows have complete contact',
        contact(a, b, values) and contact(p1, q1, values),
    )
    check.check(
        'both comparison rows fit the degree cap',
        max(a.degree(), b.degree(), p1.degree(), q1.degree()) <= degree,
    )
    check.check(
        'both comparison rows have the small stated height',
        height(a, b, p1, q1) <= den + x + 4,
    )
    check.check(
        'the comparison determinant has one evaluation factor',
        q1 * a - p1 * b == Z ** (order + 1) * root,
    )
    check.check(
        'the original comparison rows evaluate proportionally',
        value(q1 * a - p1 * b, x, den) == 0,
    )

    r = order % period
    multiplier = den**period - x**period
    f = -(x**r) * den ** (period - r)
    check.check(
        'the evaluated multipliers are already coprime', math.gcd(f, multiplier) == 1
    )
    combined_p = f * a + multiplier * p1
    combined_q = f * b + multiplier * q1
    pn, rem_p = divmod(combined_p, root)
    qn, rem_q = divmod(combined_q, root)
    check.check(
        'evaluation-factor division is exact over the integers', not rem_p and not rem_q
    )
    check.check(
        'the divided comparison keeps full contact and degree',
        contact(pn, qn, values) and max(pn.degree(), qn.degree()) <= degree - 1,
    )
    residual = qn * a - pn * b
    check.check(
        'the new comparison is evaluated independently',
        residual == multiplier * Z ** (order + 1) and value(residual, x, den) != 0,
    )
    cost = height(pn, qn)
    lower = Fraction((den - x) * multiplier, (den + x + 4) * den**3)
    check.check('the divided row obeys the conductor lower bound', cost >= lower)
    check.check(
        'the divided row exceeds the unmodified height budget', cost**4 > den**order
    )
    check.check(
        'the evaluated multiplier is included in the upper price',
        cost * (den - x) <= 2 * height(a, b, p1, q1) * max(abs(f), multiplier),
    )
    print(
        f'nonbinary combination: M={order}, p={period}; multiplier {max(abs(f), multiplier).bit_length()} bits; divided height {cost.bit_length()} bits'
    )


def main() -> int:
    """Run every exact control and propagate failed obligations."""
    evidence_parser(__doc__).parse_args()
    check = Checker()
    theta8 = Fraction(251, 1000) ** 8 * Fraction(7, 2) ** 5
    check.check(
        'cone margin per eight contacts is below 1/64', theta8 < Fraction(1, 64)
    )
    check.check('cone prefactor is below 32', Fraction(4000000, 243 * 749) < 32)
    check.check(
        'renewal multiplier preserves the cone margin', Fraction(4000, 5243) < 1
    )
    fixed_word_rounding(check)
    changed_valuation(check)
    evaluated_combination(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
