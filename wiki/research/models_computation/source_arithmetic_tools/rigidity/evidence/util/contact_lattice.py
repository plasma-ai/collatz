"""Exact integral contact lattice, projected index, and paid quotient lifts.

HNF computes saturated kernels; LLL only supplies candidate upper bounds.
Every finite native word is lifted once per family, then held fixed.
"""

from .checks import require
import json
import math
import random
from fractions import Fraction as F
from pathlib import Path
from flint import fmpz_mat, fmpq_poly as Poly
from . import bordered_carries as ac
from . import module_pairs as mp

OUT = Path(__file__).resolve().parents[1] / 'output'


def contact(word, d):
    m = 2 * d
    rows = [
        [word[k - i] if 0 <= k - i < m else 0 for k in range(d + 1, m)]
        for i in range(d + 1)
    ]
    if d == 1:
        kernel = [[1, 0], [0, 1]]
    else:
        T = fmpz_mat(rows)
        H, U = T.hnf(transform=True)
        require(
            H == U * T and abs(int(U.det())) == 1,
            'H == U * T and abs(int(U.det())) == 1',
        )
        kernel = [
            [int(U[i, j]) for j in range(d + 1)]
            for i in range(d + 1)
            if all((H[i, j] == 0 for j in range(d - 1)))
        ]
    pairs = []
    for a in kernel:
        pp = [sum((a[i] * word[k - i] for i in range(k + 1))) for k in range(d + 1)]
        require(
            all(
                (
                    sum((a[i] * word[k - i] for i in range(d + 1))) == 0
                    for k in range(d + 1, m)
                )
            ),
            'all((sum((a[i] * word[k - i] for i in range(d + 1))) == 0 for k in range(d + 1, m)))',
        )
        pairs.append(a + pp)
    return pairs


def evaluate(row, p, q, c, d):
    w = [p ** (d - i) * q**i for i in range(d + 1)]
    return (
        p * sum((row[i] * w[i] for i in range(d + 1))),
        c * sum((row[d + 1 + i] * w[i] for i in range(d + 1))),
    )


def bill(row, p, q, c, y0, d):
    w = [p ** (d - i) * q**i for i in range(d + 1)]
    return p * abs(y0) * sum((abs(row[i]) * w[i] for i in range(d + 1))) + abs(c) * sum(
        (abs(row[d + 1 + i]) * w[i] for i in range(d + 1))
    )


def combine(coords, basis):
    return [
        sum((coords[i] * basis[i][j] for i in range(len(basis))))
        for j in range(len(basis[0]))
    ]


def one(p, q, c, es, ys, d, name):
    m = 2 * d
    e = es[: m + 1]
    y = ys[: m + 2]
    pairs = contact(e, d)
    images = [evaluate(row, p, q, c, d) for row in pairs]
    result = dict(
        name=name,
        p=p,
        q=q,
        c=c,
        d=d,
        m=m,
        y0=str(y[0]),
        contact_rank=len(pairs),
        image_rank=fmpz_mat(images).rank(),
    )
    if len(pairs) != 2 or result['image_rank'] != 2:
        return result
    a, b = pairs
    W = Poly(a[: d + 1]) * Poly(b[d + 1 :]) - Poly(b[: d + 1]) * Poly(a[d + 1 :])
    kappa = int(W[m])
    require(
        kappa and W == Poly([0] * m + [kappa]), 'kappa and W == Poly([0] * m + [kappa])'
    )
    image_det = int(fmpz_mat(images).det())
    require(image_det == p * c * kappa * q**m, 'image_det == p * c * kappa * q ** m')
    require(
        all(((aa * y[0] + bb) % q**m == 0 for aa, bb in images)),
        'all(((aa * y[0] + bb) % q ** m == 0 for aa, bb in images))',
    )
    H, U = fmpz_mat(images).hnf(transform=True)
    require(
        H == U * fmpz_mat(images) and abs(int(U.det())) == 1,
        'H == U * fmpz_mat(images) and abs(int(U.det())) == 1',
    )
    lifts = [
        [int(x) for x in combine([int(U[i, j]) for j in range(2)], pairs)]
        for i in range(2)
    ]
    for row, projection in zip(
        lifts, [[int(H[i, j]) for j in range(2)] for i in range(2)]
    ):
        require(
            evaluate(row, p, q, c, d) == tuple(projection),
            'evaluate(row, p, q, c, d) == tuple(projection)',
        )
    weights = [p * abs(y[0]) * p ** (d - i) * q**i for i in range(d + 1)]
    weights += [abs(c) * p ** (d - i) * q**i for i in range(d + 1)]
    weighted = fmpz_mat([[r[j] * weights[j] for j in range(2 * d + 2)] for r in pairs])
    L, T = weighted.lll(transform=True)
    require(
        T * weighted == L and abs(int(T.det())) == 1,
        'T * weighted == L and abs(int(T.det())) == 1',
    )
    reduced = [combine([int(T[i, j]) for j in range(2)], pairs) for i in range(2)]
    candidates = []
    for x in range(-12, 13):
        for z in range(-12, 13):
            if not (x or z) or math.gcd(x, z) != 1:
                continue
            row = combine([x, z], reduced)
            av, bv = evaluate(row, p, q, c, d)
            value = av * y[0] + bv
            if not value:
                continue
            price = bill(row, p, q, c, y[0], d)
            require(
                price >= abs(value) >= q**m and value % q**m == 0,
                'price >= abs(value) >= q ** m and value % q ** m == 0',
            )
            candidates.append((price, row, value))
    price, best, value = min(candidates, key=lambda x: x[0])
    require(math.gcd(*best) == 1, 'math.gcd(*best) == 1')
    av, bv = evaluate(best, p, q, c, d)
    projection_content = math.gcd(av, bv)
    K = ac.v2(value // projection_content)
    affine_bill = abs(av * y[0]) + abs(bv)
    require(
        F(price, projection_content) >= F(affine_bill, projection_content) >= 2**K,
        'F(price, projection_content) >= F(affine_bill, projection_content) >= 2 ** K',
    )
    module = mp.one(p, q, c, e, y, name)
    module_bill = None
    if module['reduced_degree'] <= d:
        module_row = []
        for r in module['primitive_pair']:
            rr = [int(F(v)) for v in r]
            module_row += rr + [0] * (d + 1 - len(rr))
        require(len(module_row) == 2 * d + 2, 'len(module_row) == 2 * d + 2')
        module_bill = bill(module_row, p, q, c, y[0], d)
        require(
            F(module_bill) == F(module['bill']) * p ** (d - module['reduced_degree']),
            "F(module_bill) == F(module['bill']) * p ** (d - module['reduced_degree'])",
        )
    n = d + 1
    Delta = ac.det([[y[i + j + 1] for j in range(n)] for i in range(n)])
    if Delta:
        require(module_bill is not None, 'module_bill is not None')
        delta = Delta // c**d
        D = ac.det(
            [
                [q * e[i + j] - p * e[i + j - 1] for j in range(1, n)]
                for i in range(1, n)
            ]
        )
        target = (p * D, q ** (2 * n - 1) * delta - p * y[0] * D)
        hg = math.gcd(*target)
        target = tuple((x // hg for x in target))
        (a0, b0), (a1, b1) = images
        coords = [
            F(target[0] * b1 - target[1] * a1, image_det),
            F(a0 * target[1] - b0 * target[0], image_det),
        ]
        clearing = math.lcm(*(t.denominator for t in coords))
        border_lift = combine([int(clearing * t) for t in coords], pairs)
        require(
            evaluate(border_lift, p, q, c, d) == tuple((clearing * x for x in target)),
            'evaluate(border_lift, p, q, c, d) == tuple((clearing * x for x in target))',
        )
        require(math.gcd(*border_lift) == 1, 'math.gcd(*border_lift) == 1')
        border_bill = bill(border_lift, p, q, c, y[0], d)
        result.update(
            border_minimal_lift_multiplier=str(clearing),
            border_polynomial_bill=str(border_bill),
            border_affine_bill=str(clearing * (abs(y[0] * target[0]) + abs(target[1]))),
            border_lift_over_module=str(F(border_bill, module_bill)),
        )
    result.update(
        kappa=str(kappa),
        image_index=str(abs(kappa)),
        image_hnf=[[str(H[i, j]) for j in range(2)] for i in range(2)],
        hnf_lift_bills=[str(bill(r, p, q, c, y[0], d)) for r in lifts],
        best_polynomial_bill=str(price),
        best_value=str(value),
        best_quotient=str(value // q**m),
        best_pair=best,
        module_bill=str(module_bill),
        improvement_over_module=str(F(module_bill, price)) if module_bill else None,
        projection_content=str(projection_content),
        primitive_K=K,
        primitive_affine_bill=str(F(affine_bill, projection_content)),
        projection_discount=str(F(price, affine_bill)),
        exact_excess=math.log2(price) - math.log2(projection_content) - K,
    )
    return result


def main():
    rng = random.Random(11284)
    rows = []
    count = 65
    for p, q, c0 in [(9, 8, 0), (243, 128, 106), (2187, 2048, 0)]:
        for kind, es in [
            ('native_random', [rng.randrange(2) for _ in range(count)]),
            ('native_thue_morse', [i.bit_count() % 2 for i in range(count)]),
        ]:
            ys = ac.lift(es, p, q, c0)
            for d in [1, 2, 3, 4, 6, 8, 11, 15, 23, 31]:
                rows.append(one(p, q, p - q, es, ys, d, kind))
    for p, q in [(3, 2), (9, 8), (243, 128), (2187, 2048)]:
        ys, es = ac.full_digits(p, q, count)
        for d in [1, 2, 3, 4, 6, 8, 11, 15, 23, 31]:
            rows.append(one(p, q, 1, es, ys, d, 'fixed_positive_full_digits'))
    full = [r for r in rows if 'kappa' in r]
    summary = dict(
        cases=len(rows),
        rank_two_images=len(full),
        nonunit_index=sum((abs(int(r['kappa'])) != 1 for r in full)),
        improved_module=sum(
            (
                F(r['improvement_over_module']) > 1
                for r in full
                if r['improvement_over_module']
            )
        ),
        worst_projection_discount=max(
            (float(F(r['projection_discount'])) for r in full)
        ),
        maximum_improvement=max(
            (
                float(F(r['improvement_over_module']))
                for r in full
                if r['improvement_over_module']
            )
        ),
        minimum_paid_excess=min((r['exact_excess'] for r in full)),
    )
    (OUT / 'contact_lattice.json').write_text(
        json.dumps(dict(summary=summary, rows=rows), indent=2) + '\n'
    )
    print(json.dumps(summary))


if __name__ == '__main__':
    main()
