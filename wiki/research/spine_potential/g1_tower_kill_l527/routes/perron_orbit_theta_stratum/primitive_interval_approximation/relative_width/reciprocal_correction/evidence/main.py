"""Exact finite controls for priced reciprocal numerator correction.

Default and --quick have identical coverage. Reconstruct the two-run
repair at M=128 and the prescribed n=13 scale M=6899; check its complete
binary contact, exact jet, prefix cone, coefficient price and cancellation.
Also reconstruct the repair with only two nonzero low-jet exceptions,
checking their exact positions and its independent price and relative bound.
Check the retained coprime fixed-jet row at M=128. Check all 18 retained
integer contact rows on one complete M=64 word, its exact positive-prefix
direction, and the rounded integer row with all stated prices.

Integer/rational arithmetic, one python-flint thread, no optimizer or
discovery dependency, no private input and no file writes. The runtime
is a few seconds. These finite checks do not prove uniform selection.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import ceil, floor, gcd
from pathlib import Path

from flint import ctx, fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
ASSETS = Path(__file__).resolve().parent / 'assets'
Z = fmpz_poly([0, 1])
POINT = Fraction(251, 2000)


def coefficients(poly: fmpz_poly) -> list[int]:
    """Read every integer coefficient in increasing degree."""
    return [int(x) for x in poly.coeffs()]


def height(*polys: fmpz_poly) -> int:
    """Joint integer coefficient height."""
    return max(abs(x) for poly in polys for x in coefficients(poly))


def value(values: list[int] | list[Fraction], point: Fraction) -> Fraction:
    """Exact rational Horner evaluation."""
    result = Fraction()
    for x in reversed(values):
        result = result * point + x
    return result


def norm(values: list[int] | list[Fraction]) -> Fraction:
    """Weighted l1 norm at radius one half."""
    return sum((Fraction(abs(x), 2**j) for j, x in enumerate(values)), Fraction())


def prefix(values: list[int] | list[Fraction], degree: int) -> list[Fraction]:
    """All coordinates in the degree-L prefix cone."""
    result = []
    old = Fraction()
    for j in range(degree + 1):
        old = 7 * old + (values[j] if j < len(values) else 0)
        result.append(old)
    return result


def binary_coefficients(bits: str) -> list[int]:
    """Expand a complete literal binary word."""
    if set(bits) - {'0', '1'}:
        raise ValueError('nonbinary input')
    c = [1]
    for bit in bits:
        c.append(c[-1] << int(bit))
    return c


def contact(p: fmpz_poly, q: fmpz_poly, c: list[int]) -> bool:
    """Check every coefficient through the declared contact order."""
    return (q * fmpz_poly(c) - p).truncate(len(c)) == 0


def inverse(c: list[int]) -> list[int]:
    """Invert the unit-constant series; used only for the small witness."""
    g = [1]
    for n in range(1, len(c)):
        g.append(-sum(c[j] * g[n - j] for j in range(1, n + 1)))
    return g


def formula_case(check: Checker, order: int, extra: int) -> dict:
    """Reconstruct the sharp repair independently of the stored rows."""
    degree = 5 * order // 8
    rank = order - degree - 1
    h = rank // 2
    h -= 1 - h % 2
    period = 2 * h + extra
    m = degree - period
    jet = degree - rank
    label = f'M={order}'
    hypotheses = (
        order >= 64 and extra >= 4 and extra & (extra - 1) == 0
        and extra <= h and period <= degree - 1 and h + 1 <= m <= 2 * h
    )
    if not check.check(label + ': formula hypotheses', hypotheses):
        raise ValueError('invalid formula parameters')
    bits = (('1' * h + '0' * (h + extra)) * ((order + period - 1) // period))[: order - 1]
    c = binary_coefficients(bits)
    a = fmpz_poly([2 ** min(i, h) for i in range(period)])
    b = 1 - 2**h * Z**period
    tv = [0] * (m + 1)
    tv[0], tv[1], tv[h + 1] = 1, -2, 2**h
    for j in range(h + 2, m + 1):
        tv[j] = -2**h
    t = fmpz_poly(tv)
    p, q = a * t, b * t
    check.check(label + ': complete binary period contact', contact(a, b, c))
    check.check(label + ': repaired contact', contact(p, q, c))
    check.check(label + ': complete inverse jet through m+1',
                (a * (t - 2**h * Z**(m + 1))).truncate(m + 2) == 1)
    check.check(label + ': sharp numerator jet',
                p.truncate(m + 1) == 1 and int(p[m + 1]) == 2**h)
    check.check(label + ': excluded longer jet and release',
                jet - m == period - rank == extra - (rank - 2 * h) and jet > m)
    check.check(label + ': degree prices', p.degree() <= degree - 1 and q.degree() == degree)
    check.check(label + ': coefficient price', height(p, q) <= (m + 1) * 2 ** (2 * h))
    check.check(label + ': numerator prefix cone', min(prefix(coefficients(p), degree)) >= 0)
    check.check(label + ': unit constant coefficients', int(p[0]) == int(q[0]) == 1)
    check.check(label + ': exact common-factor removal', p // t == a and q // t == b)
    # The known coprimality proof uses this short polynomial identity.
    jpoly = (1 - Z) * (1 - 2 * Z)
    check.check(label + ': period coprimality identity',
                jpoly * a == Z * (1 - 2**h * Z**h) + (1 - 2 * Z) * b)
    check.check(label + ': no monomial loss at cancellation', int(t[0]) == 1)
    check.check(label + ': multiplier quarter-point and norm bounds',
                value(tv, Fraction(1, 4)) >= Fraction(1, 2) and norm(tv) <= 3)
    check.check(label + ': period quarter-point and norm bounds',
                value(coefficients(b), Fraction(1, 4)) > Fraction(1, 2)
                and norm(coefficients(b)) < 2)
    check.check(label + ': uniform relative margin comparison',
                Fraction(1, 24) > Fraction(1, 2 ** (order - 1)))
    check.check(label + ': normalized-kernel scale price', c[degree + 1] <= 2 ** (degree + 1))
    sparse_t = (1 - Z) * (1 - 2 * Z)
    sparse_p, sparse_q = a * sparse_t, b * sparse_t
    check.check(label + ': sparse repair parameter margin', h + 1 <= jet < period and period + 2 <= degree)
    check.check(label + ': sparse numerator identity',
                sparse_p == 1 - Z - 2**h * Z**(h + 1) - 2**h * Z**period
                + 2 ** (h + 1) * Z**(period + 1))
    check.check(label + ': exactly two arbitrary low-jet exceptions',
                [j for j in range(1, jet + 1) if sparse_p[j]] == [1, h + 1])
    check.check(label + ': sparse complete contact and degrees',
                contact(sparse_p, sparse_q, c) and max(sparse_p.degree(), sparse_q.degree()) <= degree)
    check.check(label + ': sparse joint coefficient price', height(sparse_p, sparse_q) <= 3 * 2**h)
    check.check(label + ': sparse numerator prefix cone', min(prefix(coefficients(sparse_p), degree)) >= 0)
    check.check(label + ': sparse exact common-factor removal',
                sparse_p // sparse_t == a and sparse_q // sparse_t == b and int(sparse_t[0]) == 1)
    check.check(label + ': sparse multiplier value and norm',
                value(coefficients(sparse_t), Fraction(1, 4)) >= Fraction(3, 8)
                and norm(coefficients(sparse_t)) == 3)
    check.check(label + ': sparse uniform relative comparison',
                Fraction(1, 32) > Fraction(1, 2 ** (order - 1)))
    return {'M': order, 'L': degree, 'r': rank, 'h': h, 't': extra,
            'p': period, 'm': m, 'J': jet, 'bits': bits, 'c': c,
            'A': a, 'B': b, 'T': t, 'P': p, 'Q': q}


def jet_checks(check: Checker) -> None:
    """Check the retained high-price jet and the actual-scale repair."""
    small = formula_case(check, 128, 4)
    record = json.loads((ASSETS / 'jet_rows.json').read_text())
    check.check('jet asset: all parameters and the complete word',
                all(record[key] == small[key] for key in ('M', 'L', 'r', 'h', 't', 'p', 'm', 'J', 'bits')))
    check.check('jet asset: both complete repair polynomials',
                record['repair_P'] == coefficients(small['P'])
                and record['repair_Q'] == coefficients(small['Q']))
    p, q = fmpz_poly(record['fixed_P']), fmpz_poly(record['fixed_Q'])
    check.check('fixed jet: complete contact and degree',
                contact(p, q, small['c']) and max(p.degree(), q.degree()) <= small['L'])
    check.check('fixed jet: longer constant numerator prefix',
                int(p[0]) > 0 and all(p[j] == 0 for j in range(1, small['J'] + 1)))
    check.check('fixed jet: nonnegative prefix coordinates',
                min(prefix(coefficients(p), small['L'])) >= 0)
    check.check('fixed jet: coprime and joint content one',
                p.gcd(q).degree() == 0 and gcd(*(coefficients(p) + coefficients(q))) == 1)
    check.check('fixed jet: different rational function', q * small['A'] != p * small['B'])
    g = inverse(coefficients(small['A']))
    j = small['m'] + 1
    functional = sum(int(p[i]) * g[j - i] for i in range(j + 1))
    check.check('fixed jet: exact nonzero affordable-space functional',
                functional == -2**small['h'] * int(p[0]) and functional != 0)
    check.check('fixed jet: stated finite heights',
                height(p, q).bit_length() == 388 and height(small['P'], small['Q']).bit_length() == 49)

    n = 13
    depth = n + 6
    order = (16 * 2**n + depth - 1) // depth
    extra = 1 << ((order // (64 * depth)).bit_length() - 1)
    actual = formula_case(check, order, extra)
    check.check('actual scale: parameters',
                (depth, order, actual['L'], actual['h'], extra, actual['p'], actual['m'])
                == (19, 6899, 4311, 1293, 4, 2590, 1721))
    # Raise the comparison to the 4t power to avoid logarithms and roots.
    h, t = actual['h'], actual['t']
    exponent = 4 * (h * h - h - t * (h + 2) - 5 * t * order)
    check.check('actual scale: conductor exceeds D^(M/4) 2^(5M)',
                exponent > 0 and 2**exponent > (actual['p'] + 2) ** (4 * t) * (3**depth) ** (order * t))
    check.check('actual scale: quantitative necessary release',
                actual['J'] - actual['m'] > Fraction(order, 128 * depth) - 3)


def span_checks(check: Checker) -> None:
    """Verify the free-span witness directly, without LLL or an optimizer."""
    data = json.loads((ASSETS / 'short_span_row.json').read_text())
    order, degree = data['M'], data['L']
    if not check.check('span: scope and complete binary word',
                       order == 64 and degree == 40 and len(data['bits']) == order - 1
                       and set(data['bits']) <= {'0', '1'}):
        raise ValueError('invalid retained word')
    c = binary_coefficients(data['bits'])
    rows = data['rows']
    if not check.check('span: all 18 rows have full coefficient vectors',
                       len(rows) == 18 and all(len(row[k]) == degree + 1 for row in rows for k in ('P', 'Q'))):
        raise ValueError('invalid retained rows')
    check.check('span: every retained row has complete contact',
                all(contact(fmpz_poly(row['P']), fmpz_poly(row['Q']), c) for row in rows))
    check.check('span: independent retained rows', fmpz_mat([row['Q'] for row in rows]).rank() == len(rows))
    high = max(abs(x) for row in rows for key in ('P', 'Q') for x in row[key])
    check.check('span: complete generator height price', high < 2**26)
    weights = [Fraction(x) for x in data['weights']]
    if not check.check('span: all real combination weights retained', len(weights) == len(rows)):
        raise ValueError('missing weights')
    p0, q0 = [[sum((weights[i] * rows[i][key][j] for i in range(len(rows))), Fraction())
               for j in range(degree + 1)] for key in ('P', 'Q')]
    up = prefix(p0, degree)
    check.check('span: exact nonzero numerator-cone direction', min(up) >= 0 and sum(up) == 1)
    check.check('span: single-generator scope', sum(bool(x) for x in weights) == 1)
    check.check('span: exact rational contact equations',
                all(sum(q0[j] * c[n - j] for j in range(degree + 1)) == 0 for n in range(degree + 1, order)))
    point = Fraction(data['q'])
    epsilon = (2 * point)**order / (1 - 2 * point)
    qnorm = norm(q0)
    check.check('span: evaluation point is the stated band endpoint', point == POINT)
    check.check('span: transferred factor-two relative margin', value(q0, point) > 2 * epsilon * qnorm)
    scale = ceil(4 * len(rows) * high / epsilon)
    integers = [floor(scale * x / qnorm + Fraction(1, 2)) for x in weights]
    check.check('span: exact rounding scale and every integer weight',
                data['rounding_scale'] == scale and data['integer_weights'] == integers)
    p, q = [[sum(integers[i] * rows[i][key][j] for i in range(len(rows)))
             for j in range(degree + 1)] for key in ('P', 'Q')]
    check.check('span: both complete rounded polynomials', p == data['P'] and q == data['Q'])
    check.check('span: rounded contact and strict escape',
                contact(fmpz_poly(p), fmpz_poly(q), c)
                and value(q, point) > epsilon * norm(q))
    rounded_height = max(abs(x) for x in p + q)
    check.check('span: complete rounding price',
                rounded_height < 2**181 and rounded_height <= 6 * len(rows) * high * 2**(2 * order + degree))
    content = gcd(*(p + q))
    pp, qq = [x // content for x in p], [x // content for x in q]
    valuation = next(i for i, x in enumerate(qq) if x)
    p1, q1 = pp[valuation:], qq[valuation:]
    check.check('span: common valuation and remaining polynomial gcd',
                all(x == 0 for x in pp[:valuation]) and fmpz_poly(p1).gcd(fmpz_poly(q1)).degree() == 0)
    check.check('span: cancellation contact and relative covariance',
                contact(fmpz_poly(p1), fmpz_poly(q1), c[:order - valuation])
                and value(qq, point) / (epsilon * norm(qq))
                == value(q1, point) / (((2 * point) ** (order - valuation) / (1 - 2 * point)) * norm(q1)))
    check.check('span: no evaluation zero after cancellation', value(q1, point) > 0)
    check.check('span: normalized-kernel height price', c[degree + 1] <= 2**(degree + 1))


def main() -> int:
    """Run all declared finite checks and return their failure status."""
    evidence_parser(__doc__).parse_args()
    check = Checker()
    jet_checks(check)
    span_checks(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
