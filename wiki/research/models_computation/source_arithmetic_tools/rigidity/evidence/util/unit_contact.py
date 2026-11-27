"""Unit contact orders supply a full-conductor useful polynomial pair.

Exact finite tests of the general lattice argument. No asymptotic upper
height estimate is inferred from finite positive lifts.
"""

from .checks import require
import json
import math
import random
from fractions import Fraction as F
from pathlib import Path
from flint import fmpz_mat, fmpq_poly as Poly
from . import bordered_carries as ac
from . import contact_lattice as pl

OUT = Path(__file__).resolve().parents[1] / 'output'


def exact_odd_minimum(reduced, weights, epsilon, incumbent):
    """Exact 2-D weighted L1 minimum in epsilon+2 Z^2.

    A Gram bound makes the second coordinate finite. For each such
    coordinate, convexity puts an integer minimum next to a breakpoint.
    """
    v = [[r[j] * weights[j] for j in range(len(weights))] for r in reduced]
    A = sum((t * t for t in v[0]))
    B = sum((x * z for x, z in zip(*v)))
    C = sum((t * t for t in v[1]))
    determinant = A * C - B * B
    require(determinant > 0, 'determinant > 0')
    zmax = math.isqrt(incumbent * incumbent * A // determinant)
    require(zmax < 10000, ('unexpected enumeration', zmax))
    best = (incumbent, pl.combine(epsilon, reduced), epsilon)
    checked = 0
    for z in range(-zmax, zmax + 1):
        if z % 2 != epsilon[1]:
            continue
        xs = {epsilon[0]}
        for aa, bb in zip(*v):
            if aa:
                root = (F(-z * bb, aa) - epsilon[0]) / 2
                below = epsilon[0] + 2 * (root.numerator // root.denominator)
                xs.update([below, below + 2])
        for x in xs:
            checked += 1
            price = sum((abs(x * aa + z * bb) for aa, bb in zip(*v)))
            if price < best[0]:
                best = (price, pl.combine([x, z], reduced), (x, z))
    return (best, zmax, checked)


def one(p, q, c, es, ys, d, shift, chart, name):
    m = 2 * d
    e = es[shift : shift + m]
    y = ys[shift : shift + m + 1]
    digit_det = ac.det([[e[i + j + 1] for j in range(d)] for i in range(d)])
    if not digit_det:
        return dict(name=name, p=p, q=q, d=d, shift=shift, normal=False)
    pairs = pl.contact(e, d)
    require(len(pairs) == 2, 'len(pairs) == 2')
    W = Poly(pairs[0][: d + 1]) * Poly(pairs[1][d + 1 :]) - Poly(
        pairs[1][: d + 1]
    ) * Poly(pairs[0][d + 1 :])
    kappa = int(W[m])
    require(
        W == Poly([0] * m + [kappa]) and kappa, 'W == Poly([0] * m + [kappa]) and kappa'
    )
    if d == 1:
        gT = 1
    else:
        T = fmpz_mat([[e[k - i] for k in range(d + 1, m)] for i in range(d + 1)])
        H = T.hnf()
        gT = abs(math.prod((int(H[i, i]) for i in range(d - 1))))
    require(abs(kappa) * gT == abs(digit_det), 'abs(kappa) * gT == abs(digit_det)')
    row = dict(
        name=name,
        p=p,
        q=q,
        d=d,
        shift=shift,
        normal=True,
        digit_det=str(digit_det),
        kappa=str(kappa),
        row_content=str(gT),
        unit=bool(digit_det % 2),
    )
    if not digit_det % 2:
        return row
    require(kappa % 2 and gT % 2, 'kappa % 2 and gT % 2')
    weights = [p * abs(y[0]) * p ** (d - i) * q**i for i in range(d + 1)]
    weights += [abs(c) * p ** (d - i) * q**i for i in range(d + 1)]
    weighted = fmpz_mat([[r[j] * weights[j] for j in range(2 * d + 2)] for r in pairs])
    L, U = weighted.lll(transform=True)
    require(
        L == U * weighted and abs(int(U.det())) == 1,
        'L == U * weighted and abs(int(U.det())) == 1',
    )
    reduced = [pl.combine([int(U[i, j]) for j in range(2)], pairs) for i in range(2)]
    images = [pl.evaluate(r, p, q, c, d) for r in reduced]
    quotients = []
    for aa, bb in images:
        value = aa * y[0] + bb
        require(value % q**m == 0, 'value % q ** m == 0')
        quotients.append(value // q**m)
    determinant = images[0][0] * quotients[1] - images[1][0] * quotients[0]
    require(
        abs(determinant) == abs(p * c * kappa) and determinant % 2,
        'abs(determinant) == abs(p * c * kappa) and determinant % 2',
    )
    chosen = []
    for coords in [(1, 0), (0, 1), (1, 1)]:
        r = pl.combine(coords, reduced)
        aa, bb = pl.evaluate(r, p, q, c, d)
        value = aa * y[0] + bb
        if aa % 2 and value // q**m % 2:
            chosen.append((pl.bill(r, p, q, c, y[0], d), r, aa, bb, value, coords))
    require(len(chosen) == 1, 'len(chosen) == 1')
    initial_price, _, _, _, _, epsilon = chosen[0]
    (price, poly, coords), zmax, checked = exact_odd_minimum(
        reduced, weights, epsilon, initial_price
    )
    aa, bb = pl.evaluate(poly, p, q, c, d)
    value = aa * y[0] + bb
    require(
        price == pl.bill(poly, p, q, c, y[0], d),
        'price == pl.bill(poly, p, q, c, y[0], d)',
    )
    require(
        aa % 2 and value % q**m == 0 and value // q**m % 2,
        'aa % 2 and value % q ** m == 0 and value // q ** m % 2',
    )
    require(math.gcd(*poly) == 1, 'math.gcd(*poly) == 1')
    require(
        aa % 2 and ac.v2(value) == ac.v2(q) * m,
        'aa % 2 and ac.v2(value) == ac.v2(q) * m',
    )
    a, b, den = chart
    original = F(den * ys[0] - b, a)
    require(original.denominator == 1, 'original.denominator == 1')
    original = int(original)
    bank = q**shift * y[0] - p**shift * ys[0]
    ao = aa * p**shift * a
    bo = aa * (p**shift * b + den * bank) + bb * q**shift * den
    g = math.gcd(ao, bo)
    raw_value = ao * original + bo
    require(
        raw_value == q**shift * den * value, 'raw_value == q ** shift * den * value'
    )
    require(ao % 2 and g % 2, 'ao % 2 and g % 2')
    K = (shift + m) * ac.v2(q) + ac.v2(den)
    require(ac.v2(raw_value // g) == K, 'ac.v2(raw_value // g) == K')
    primitive_bill = (abs(ao * original) + abs(bo)) // g
    require(
        primitive_bill >= abs(raw_value // g) >= 2**K,
        'primitive_bill >= abs(raw_value // g) >= 2 ** K',
    )
    row.update(
        source=str(ys[0]),
        original=str(original),
        quotient=str(value // q**m),
        polynomial_bill=str(price),
        polynomial_pair=poly,
        original_A=str(ao // g),
        original_B=str(bo // g),
        complete_content=str(g),
        K=K,
        primitive_bill=str(primitive_bill),
        exact_coset_minimum=True,
        initial_price=str(initial_price),
        optimum_coordinates=coords,
        second_coordinate_bound=zmax,
        candidates_checked=checked,
        lift_bit_excess=math.log2(price) - m * ac.v2(q),
        original_bit_excess=math.log2(primitive_bill) - K,
    )
    return row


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
                    rows.append(one(p, q, p - q, word, ys, d, shift, chart, name))
    ys, word = ac.full_digits(3, 2, count)
    for shift in [0, 3, 7]:
        for d in range(1, 33):
            rows.append(
                one(3, 2, 1, word, ys, d, shift, (1, 0, 1), 'positive_q2_control')
            )
    units = [r for r in rows if r.get('unit')]
    summary = dict(
        cases=len(rows),
        normal=sum((r['normal'] for r in rows)),
        unit_cases=len(units),
        full_conductor_passes=len(units),
        primitive_odd_content_passes=len(units),
        exact_coset_minima=len(units),
        improved_selectors=sum(
            (int(r['initial_price']) > int(r['polynomial_bill']) for r in units)
        ),
        maximum_second_coordinate_bound=max(
            (r['second_coordinate_bound'] for r in units)
        ),
        minimum_original_excess=min((r['original_bit_excess'] for r in units)),
        minimum_polynomial_excess=min((r['lift_bit_excess'] for r in units)),
    )
    (OUT / 'unit_contact.json').write_text(
        json.dumps(dict(summary=summary, rows=rows), indent=2) + '\n'
    )
    print(json.dumps(summary))


if __name__ == '__main__':
    main()
