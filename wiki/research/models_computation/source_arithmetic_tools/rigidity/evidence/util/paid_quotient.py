"""Exact minimum of the full primitive original-source quotient lift.

The minimization is over contact pairs of degree <=d, precision 2d, with
primitive original slope odd and primitive value of exact valuation K.
All rational coefficient denominators are cleared and full affine content
is divided explicitly. LLL changes coordinates only; the minimum is exact.
"""

from .checks import require
import json
import math
import random
from fractions import Fraction as F
from pathlib import Path
from flint import fmpz_mat
from . import bordered_carries as ac
from . import contact_lattice as pl
from . import unit_contact as ul

OUT = Path(__file__).resolve().parents[1] / 'output'


def one(p, q, c, es, ys, d, shift, chart, name):
    m = 2 * d
    e = es[shift : shift + m]
    y = ys[shift : shift + m + 1]
    digit_det = ac.det([[e[i + j + 1] for j in range(d)] for i in range(d)])
    if not digit_det % 2:
        return None
    pairs = pl.contact(e, d)
    require(len(pairs) == 2, 'len(pairs) == 2')
    images = [pl.evaluate(row, p, q, c, d) for row in pairs]
    quotients = [(aa * y[0] + bb) // q**m for aa, bb in images]
    require(
        all((aa * y[0] + bb == q**m * k for (aa, bb), k in zip(images, quotients))),
        'all((aa * y[0] + bb == q ** m * k for (aa, bb), k in zip(images, quotients)))',
    )
    (a0, b0), (a1, b1) = images
    k0, k1 = quotients
    det = a0 * k1 - a1 * k0
    require(det % 2, 'det % 2')
    ca, cb, den = chart
    original = F(den * ys[0] - cb, ca)
    require(
        original.denominator == 1 and original > 0,
        'original.denominator == 1 and original > 0',
    )
    original = int(original)
    den_odd = den >> ac.v2(den)
    K = (shift + m) * ac.v2(q) + ac.v2(den)
    rational = [
        [F(k1 * x - k0 * z, det * ca * p**shift) for x, z in zip(*pairs)],
        [F(-a1 * x + a0 * z, det * den_odd) for x, z in zip(*pairs)],
    ]
    D = math.lcm(*(x.denominator for r in rational for x in r))
    require(D % 2, 'D % 2')
    integer = [[int(D * x) for x in r] for r in rational]
    bank = q**shift * y[0] - p**shift * ys[0]

    def original_image(poly):
        aa, bb = pl.evaluate(poly, p, q, c, d)
        return (
            aa * p**shift * ca,
            aa * (p**shift * cb + den * bank) + bb * q**shift * den,
        )

    require(
        original_image(integer[0]) == (D, -D * original),
        'original_image(integer[0]) == (D, -D * original)',
    )
    require(
        original_image(integer[1]) == (0, D * 2**K),
        'original_image(integer[1]) == (0, D * 2 ** K)',
    )
    weights = [p * y[0] * p ** (d - i) * q**i for i in range(d + 1)]
    weights += [c * p ** (d - i) * q**i for i in range(d + 1)]
    weighted = fmpz_mat(
        [[r[j] * weights[j] for j in range(2 * d + 2)] for r in integer]
    )
    L, U = weighted.lll(transform=True)
    require(
        L == U * weighted and abs(int(U.det())) == 1,
        'L == U * weighted and abs(int(U.det())) == 1',
    )
    reduced = [pl.combine([int(U[i, j]) for j in range(2)], integer) for i in range(2)]
    choices = []
    for epsilon in [(1, 0), (0, 1), (1, 1)]:
        aa = sum((epsilon[i] * int(U[i, 0]) for i in range(2)))
        kk = sum((epsilon[i] * int(U[i, 1]) for i in range(2)))
        if aa % 2 and kk % 2:
            row = pl.combine(epsilon, reduced)
            choices.append((pl.bill(row, p, q, c, y[0], d), epsilon))
    require(len(choices) == 1, 'len(choices) == 1')
    initial, epsilon = choices[0]
    (price, raw, coords), zmax, checked = ul.exact_odd_minimum(
        reduced, weights, epsilon, initial
    )
    aa = sum((coords[i] * int(U[i, 0]) for i in range(2)))
    kk = sum((coords[i] * int(U[i, 1]) for i in range(2)))
    require(
        aa % 2 and kk % 2 and (math.gcd(aa, kk) == 1),
        'aa % 2 and kk % 2 and (math.gcd(aa, kk) == 1)',
    )
    require(
        math.gcd(aa, 2**K * kk - original * aa) == 1,
        'math.gcd(aa, 2 ** K * kk - original * aa) == 1',
    )
    coefficient_content = math.gcd(*raw)
    require(D % coefficient_content == 0, 'D % coefficient_content == 0')
    primitive_poly = [x // coefficient_content for x in raw]
    clearing = D // coefficient_content
    require(clearing % 2, 'clearing % 2')
    ao, bo = original_image(primitive_poly)
    g = math.gcd(ao, bo)
    require(
        g == clearing and (ao // g, bo // g) == (aa, 2**K * kk - original * aa),
        'g == clearing and (ao // g, bo // g) == (aa, 2 ** K * kk - original * aa)',
    )
    require(
        ac.v2((ao * original + bo) // g) == K, 'ac.v2((ao * original + bo) // g) == K'
    )
    paid = F(den * q**shift * price, D)
    require(
        paid == F(den * q**shift * pl.bill(primitive_poly, p, q, c, y[0], d), g),
        'paid == F(den * q ** shift * pl.bill(primitive_poly, p, q, c, y[0], d), g)',
    )
    affine = abs(aa * original) + abs(2**K * kk - original * aa)
    require(
        paid >= affine >= 2**K * abs(kk) >= 2**K,
        'paid >= affine >= 2 ** K * abs(kk) >= 2 ** K',
    )
    require(
        p**shift * abs(ca * original) + abs(p**shift * cb + den * bank)
        == den * q**shift * y[0],
        'p ** shift * abs(ca * original) + abs(p ** shift * cb + den * bank) == den * q ** shift * y[0]',
    )
    return dict(
        name=name,
        p=p,
        q=q,
        c=c,
        source=str(ys[0]),
        original=str(original),
        d=d,
        shift=shift,
        digit_determinant=str(digit_det),
        image_odd_determinant=str(det),
        rational_basis_common_denominator=str(D),
        coefficient_content=str(coefficient_content),
        primitive_polynomial=primitive_poly,
        complete_affine_content=str(g),
        original_A=str(aa),
        original_B=str(2**K * kk - original * aa),
        odd_value_quotient=str(kk),
        K=K,
        paid_lift_bill=str(paid),
        affine_bill=str(affine),
        exact_coset_minimum=True,
        second_coordinate_bound=zmax,
        candidates_checked=checked,
        paid_ratio=str(paid / 2**K),
        paid_excess_bits=math.log2(paid.numerator) - math.log2(paid.denominator) - K,
        lift_discount=str(paid / affine),
    )


def main():
    rng = random.Random(11285)
    rows = []
    count = 79
    for p, q, c0, chart in [
        (9, 8, 0, (1, 5, 2)),
        (243, 128, 106, (115, 251, 36)),
        (2187, 2048, 0, (139, 2363, 128)),
    ]:
        for name, word in [
            ('native_random', [rng.randrange(2) for _ in range(count)]),
            ('native_thue_morse', [i.bit_count() % 2 for i in range(count)]),
        ]:
            ys = ac.lift(word, p, q, c0)
            for shift in [0, 3, 7]:
                for d in range(1, 33):
                    r = one(p, q, p - q, word, ys, d, shift, chart, name)
                    if r:
                        rows.append(r)
    ys, word = ac.full_digits(3, 2, count)
    for shift in [0, 3, 7]:
        for d in range(1, 33):
            r = one(3, 2, 1, word, ys, d, shift, (1, 0, 1), 'positive_q2_control')
            if r:
                rows.append(r)
    summary = dict(
        exact_paid_primitive_minima=len(rows),
        full_conductor_and_odd_content_passes=len(rows),
        maximum_second_coordinate_bound=max(
            (r['second_coordinate_bound'] for r in rows)
        ),
        minimum_paid_excess=min((r['paid_excess_bits'] for r in rows)),
        maximum_paid_excess=max((r['paid_excess_bits'] for r in rows)),
        maximum_lift_discount=max((float(F(r['lift_discount'])) for r in rows)),
    )
    (OUT / 'paid_quotient.json').write_text(
        json.dumps(dict(summary=summary, rows=rows), indent=2) + '\n'
    )
    print(json.dumps(summary))


if __name__ == '__main__':
    main()
