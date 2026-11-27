"""One residual equation: an exact zero-image repair and its full norm cost."""

from .body_bounds import c, b, Q, flint, OUT, lg, area, hull, facets, gauge
import json
import math


def load_data(d):
    for k in ['F', 'inner_area', 'outer_area', 'comparison_factor']:
        d[k] = Q(d[k])
    for k in ['inner', 'outer', 'inner_facets', 'outer_facets']:
        d[k] = [tuple(map(Q, p)) for p in d[k]]
    return d


def repair(old, new, f):
    L, M = (old['L'], old['M'])
    if not (new['L'] == L and new['M'] == M + 1):
        raise AssertionError(
            "Exact obligation failed: new['L'] == L and new['M'] == M + 1"
        )
    n = M + 1
    V = flint.fmpz_mat(old['lift_basis'])
    Y = flint.fmpz_mat(old['image_basis'])
    weights = [2**i * 3 ** (L - i) for i in range(L + 1)] + [
        2**i * 3 ** (L - i) for i in range(L)
    ]
    R = flint.fmpz_mat(
        [[int(v) * w for v, w in zip(row, weights)] for row in V.tolist()]
    )
    f2 = c.multiply(f, f, n + 1)
    ell = [f.get(n - i, 0) for i in range(L + 1)] + [
        3 * f2.get(n - i - 1, 0) - 2 * f2.get(n - i, 0) for i in range(L)
    ]
    ellrow = flint.fmpz_mat([[x] for x in ell])
    vals = V * ellrow
    zero = b.integer_kernel(Y)
    if not zero.nrows() == V.nrows() - 2:
        raise AssertionError('Exact obligation failed: zero.nrows() == V.nrows() - 2')
    fiber, change = (zero * R).lll(transform=True)
    lifts = change * zero * V
    fiber_values = lifts * ellrow
    if not change * zero * Y == flint.fmpz_mat(zero.nrows(), 2):
        raise AssertionError(
            'Exact obligation failed: change * zero * Y == flint.fmpz_mat(zero.nrows(), 2)'
        )
    choices = [
        (Q(sum((abs(int(v)) for v in row)), abs(int(fiber_values[i, 0]))), i)
        for i, row in enumerate(fiber.tolist())
        if fiber_values[i, 0]
    ]
    if not choices:
        if not all((int(x[0]) == 0 for x in vals.tolist())):
            raise AssertionError(
                'Exact obligation failed: all((int(x[0]) == 0 for x in vals.tolist()))'
            )
        return {'cost_factor': '1', 'cost_bits': 0, 'redundant': True}
    hnorm, which = min(choices)
    denominator = int(fiber_values[which, 0])
    h = [Q(int(x), denominator) for x in lifts.tolist()[which]]
    if not sum((a * v for a, v in zip(ell, h))) == 1:
        raise AssertionError(
            'Exact obligation failed: sum((a * v for a, v in zip(ell, h))) == 1'
        )
    if not sum((abs(x) * w for x, w in zip(h, weights))) == hnorm:
        raise AssertionError(
            'Exact obligation failed: sum((abs(x) * w for x, w in zip(h, weights))) == hnorm'
        )
    F = flint.fmpq_mat(R)
    dual = F.transpose() * (F * F.transpose()).inv() * flint.fmpq_mat(vals)
    u = [Q(str(row[0])) for row in dual.tolist()]
    raw = [Q(v, w) for v, w in zip(ell, weights)]
    if not F * flint.fmpq_mat([[str(v)] for v in u]) == flint.fmpq_mat(vals):
        raise AssertionError(
            'Exact obligation failed: F * flint.fmpq_mat([[str(v)] for v in u]) == flint.fmpq_mat(vals)'
        )
    if max(map(abs, raw)) < max(map(abs, u)):
        u = raw
    beta = max(map(abs, u))
    hw = [v * w for v, w in zip(h, weights)]
    projection = max(
        (
            abs(1 - u[j] * hw[j]) + abs(u[j]) * (hnorm - abs(hw[j]))
            for j in range(len(weights))
        )
    )
    if not projection <= 1 + beta * hnorm:
        raise AssertionError('Exact obligation failed: projection <= 1 + beta * hnorm')
    cost = []
    images = old['image_basis']
    corrected = []
    for i, row in enumerate(old['lift_basis']):
        l = int(vals[i, 0])
        vv = [Q(v) - l * z for v, z in zip(row, h)]
        if not sum((v * z for v, z in zip(vv, ell))) == 0:
            raise AssertionError(
                'Exact obligation failed: sum((v * z for v, z in zip(vv, ell))) == 0'
            )
        den = math.lcm(*(v.denominator for v in vv))
        A1 = c.sparse([int(v * den) for v in vv[: L + 1]])
        C = c.sparse([int(v * den) for v in vv[L + 1 :]])
        A2 = c.add(c.shifted(C, 1, 3), c.shifted(C, 0, -2))
        B = c.add(c.multiply(A1, f, n + 1), c.multiply(A2, f2, n + 1))
        if not all((j <= L for j in B)):
            raise AssertionError('Exact obligation failed: all((j <= L for j in B))')
        if not [c.evaluate(A1, L), c.evaluate(B, L)] == [den * v for v in images[i]]:
            raise AssertionError(
                'Exact obligation failed: [c.evaluate(A1, L), c.evaluate(B, L)] == [den * v for v in images[i]]'
            )
        w = sum((abs(v) * ww for v, ww in zip(vv, weights)))
        if not w <= projection * old['weighted_basis_norms'][i]:
            raise AssertionError(
                "Exact obligation failed: w <= projection * old['weighted_basis_norms'][i]"
            )
        cost.append(w)
        if w:
            corrected.extend([tuple((s * Q(v, w) for v in images[i])) for s in [-1, 1]])
    transported = hull(corrected)
    t_area = area(transported)
    if not t_area >= old['inner_area'] / projection**2:
        raise AssertionError(
            "Exact obligation failed: t_area >= old['inner_area'] / projection ** 2"
        )
    if not t_area <= new['inner_area'] * new['comparison_factor'] ** 2:
        raise AssertionError(
            "Exact obligation failed: t_area <= new['inner_area'] * new['comparison_factor'] ** 2"
        )
    union = hull(transported + new['inner'])
    r = {
        'L': L,
        'old_M': M,
        'M': M + 1,
        'cost_factor': str(projection),
        'cost_bits': lg(projection),
        'uniform_area_loss_upper_bits': 2 * lg(projection),
        'inner_transport_area_change_bits': lg(t_area / old['inner_area']),
        'basis_renewal_area_change_bits': lg(new['inner_area'] / t_area),
        'union_renewal_area_change_bits': lg(area(union) / t_area),
        'transported_area': str(t_area),
        'renewed_union_area': str(area(union)),
        'fiber_repair_denominator': denominator,
        'fiber_repair_numerator': lifts.tolist()[which],
        'fiber_repair_norm': str(hnorm),
        'residual_dual_norm': str(beta),
    }
    return r


def run():
    path = OUT / 'body_bounds_block8_cell21.json'
    rows = json.loads(path.read_text())
    bits, _ = b.density_blocks(30)
    f, _ = c.series_from_parities(bits)
    ans = []
    projection_loss = 0
    for previous, row in zip(rows, rows[1:]):
        old, new = (load_data(previous['data']), load_data(row['data']))
        if row['kind'] == 'window':
            result = repair(old, new, f)
            projection_loss += result['cost_bits']
            print(
                {
                    k: result[k]
                    for k in [
                        'L',
                        'M',
                        'cost_bits',
                        'inner_transport_area_change_bits',
                        'basis_renewal_area_change_bits',
                    ]
                },
                flush=True,
            )
            ans.append(result)
    first, last = (rows[0]['retained'], rows[-1]['retained'])
    precision_gain = Q(last['common_order'] - first['common_order'], 2)
    normalization = 2 * lg((1 + Q(last['F'])) / (1 + Q(first['F'])))
    result = {
        'rows': ans,
        'window_count': len(ans),
        'uniform_repair_loss_bits': projection_loss,
        'half_precision_gain_bits': float(precision_gain),
        'normalization_cost_bits': normalization,
        'uniform_transport_bound_bits': float(precision_gain)
        - normalization
        - projection_loss,
        'actual_body_increase_lower_bits': last['normalized_lower_bits']
        - first['normalized_upper_bits'],
    }
    (OUT / 'body_transport.json').write_text(
        json.dumps(result, indent=2, default=str) + '\n'
    )
    print({k: v for k, v in result.items() if k != 'rows'}, flush=True)


def probe():
    run()
