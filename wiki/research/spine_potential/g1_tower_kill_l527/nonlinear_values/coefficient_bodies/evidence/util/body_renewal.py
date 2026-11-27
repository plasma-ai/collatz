"""Carry actual coefficient lifts, repair every window, then renew their hull."""

from .body_transport import load_data
from .body_bounds import c, b, Q, OUT, area, hull, gauge, lg, save
import json
import math
import sys

sys.set_int_max_str_digits(0)


def weights(L):
    return [2**i * 3 ** (L - i) for i in range(L + 1)] + [
        2**i * 3 ** (L - i) for i in range(L)
    ]


def compress(vectors, L):
    """Keep an actual integer lift at every normalized image hull vertex."""
    ww = weights(L)
    seen = {}
    for v, y in vectors:
        g = math.gcd(*v)
        if g == 0:
            if not not any(y):
                raise AssertionError('Exact obligation failed: not any(y)')
            continue
        if not all((a % g == 0 for a in y)):
            raise AssertionError(
                'Exact obligation failed: all((a % g == 0 for a in y))'
            )
        v, y = ([x // g for x in v], [x // g for x in y])
        W = sum((abs(x) * w for x, w in zip(v, ww)))
        for s in [-1, 1]:
            z = tuple((Q(s * x, W) for x in y))
            seen[z] = ([s * x for x in v], [s * x for x in y])
    points = hull(list(seen))
    if not area(points) > 0:
        raise AssertionError('Exact obligation failed: area(points) > 0')
    return ([seen[z] for z in points], points)


def check(v, y, L, M, f, f2):
    A1 = c.sparse(v[: L + 1])
    C = c.sparse(v[L + 1 :])
    A2 = c.add(c.shifted(C, 1, 3), c.shifted(C, 0, -2))
    total = c.add(c.multiply(A1, f, M + 1), c.multiply(A2, f2, M + 1))
    if not all((i <= L for i in total)):
        raise AssertionError('Exact obligation failed: all((i <= L for i in total))')
    if not [c.evaluate(A1, L), c.evaluate(total, L)] == y:
        raise AssertionError(
            'Exact obligation failed: [c.evaluate(A1, L), c.evaluate(total, L)] == y'
        )


def run():
    rows = json.loads((OUT / 'body_bounds_block8_cell21.json').read_text())
    repairs = json.loads((OUT / 'body_transport.json').read_text())['rows']
    repair_by_M = {r['M']: r for r in repairs}
    bits, _ = b.density_blocks(30)
    f, _ = c.series_from_parities(bits)
    f2 = c.multiply(f, f, rows[-1]['data']['M'] + 1)
    first = load_data(rows[0]['data'])
    initial = list(zip(first['lift_basis'], first['image_basis']))
    renewed, renewed_points = compress(initial, first['L'])
    frozen, frozen_points = compress(initial, first['L'])
    ans = []
    total_loss = total_renewal = 0.0
    for previous, row in zip(rows, rows[1:]):
        d = load_data(row['data'])
        old = previous['data']
        L, M = (d['L'], d['M'])
        old_area = area(renewed_points)
        if row['kind'] == 'degree':

            def move(vectors):
                oldL = old['L']
                return [
                    (v[: oldL + 1] + [0] + v[oldL + 1 :] + [0], [3 * x for x in y])
                    for v, y in vectors
                ]
        else:
            r = repair_by_M[M]
            H = list(map(int, r['fiber_repair_numerator']))
            den = r['fiber_repair_denominator']
            check(H, [0, 0], L, M - 1, f, f2)
            ell = [f.get(M - i, 0) for i in range(L + 1)] + [
                3 * f2.get(M - i - 1, 0) - 2 * f2.get(M - i, 0) for i in range(L)
            ]
            if not sum((a * z for a, z in zip(ell, H))) == den:
                raise AssertionError(
                    'Exact obligation failed: sum((a * z for a, z in zip(ell, H))) == den'
                )

            def move(vectors):
                out = []
                for v, y in vectors:
                    residual = sum((a * z for a, z in zip(ell, v)))
                    vv = [den * a - residual * h for a, h in zip(v, H)]
                    if not sum((a * z for a, z in zip(ell, vv))) == 0:
                        raise AssertionError(
                            'Exact obligation failed: sum((a * z for a, z in zip(ell, vv))) == 0'
                        )
                    out.append((vv, [den * a for a in y]))
                return out

        carried, carried_points = compress(move(renewed), L)
        frozen, frozen_points = compress(move(frozen), L)
        carried_area = area(carried_points)
        fresh = list(zip(d['lift_basis'], d['image_basis']))
        renewed, renewed_points = compress(carried + fresh, L)
        renewed_area = area(renewed_points)
        if not renewed_area >= max(carried_area, d['inner_area']):
            raise AssertionError(
                "Exact obligation failed: renewed_area >= max(carried_area, d['inner_area'])"
            )
        for pt in renewed_points + frozen_points:
            if not gauge(d['inner_facets'])(pt) <= d['comparison_factor']:
                raise AssertionError(
                    "Exact obligation failed: gauge(d['inner_facets'])(pt) <= d['comparison_factor']"
                )
        for v, y in renewed + frozen:
            check(v, y, L, M, f, f2)
        loss = -lg(carried_area / old_area) / 2
        renewal = lg(renewed_area / carried_area) / 2
        if not renewal >= 0:
            raise AssertionError('Exact obligation failed: renewal >= 0')
        if row['kind'] == 'degree':
            if not carried_area == old_area:
                raise AssertionError(
                    'Exact obligation failed: carried_area == old_area'
                )
        total_loss += loss
        total_renewal += renewal
        mode = row['retained']
        radius_common = (
            Q(1 << 2 * mode['common_order'], 4 * (1 << mode['lattice_order']))
            / (1 + d['F']) ** 4
        )
        renewed2 = radius_common * renewed_area
        frozen2 = radius_common * area(frozen_points)
        rec = {
            'kind': row['kind'],
            'L': L,
            'M': M,
            'vertices': len(renewed_points),
            'transport_loss_bits': loss,
            'renewal_gain_bits': renewal,
            'normalized_renewed_bits': lg(renewed2) / 2,
            'normalized_frozen_bits': lg(frozen2) / 2,
            'renewed_S_squared': str(renewed2),
            'frozen_S_squared': str(frozen2),
            'old_area': str(old_area),
            'carried_area': str(carried_area),
            'renewed_area': str(renewed_area),
            'frozen_area': str(area(frozen_points)),
            'frozen_root_pass': Q(mode['root_lower']) ** 2
            > Q(4 * (1 << mode['lattice_order'])) / area(frozen_points),
            'max_coefficient_bits': max(
                (abs(x).bit_length() for v, y in renewed for x in v)
            ),
        }
        ans.append(rec)
        print(
            {
                k: rec[k]
                for k in [
                    'kind',
                    'L',
                    'M',
                    'vertices',
                    'transport_loss_bits',
                    'renewal_gain_bits',
                    'normalized_renewed_bits',
                    'normalized_frozen_bits',
                    'frozen_root_pass',
                ]
            },
            flush=True,
        )
    original = rows[0]['retained']['normalized_lower_bits']
    result = {
        'rows': ans,
        'transport_loss_bits': total_loss,
        'renewal_gain_bits': total_renewal,
        'renewed_total_gain_bits': ans[-1]['normalized_renewed_bits'] - original,
        'frozen_total_gain_bits': ans[-1]['normalized_frozen_bits'] - original,
        'initial_normalized_bits': original,
        'final_integer_lifts': [{'coefficients': v, 'image': y} for v, y in renewed],
        'final_frozen_lifts': [{'coefficients': v, 'image': y} for v, y in frozen],
    }
    save('body_renewal.json', result)
    print(
        {
            k: v
            for k, v in result.items()
            if k not in ['rows', 'final_integer_lifts', 'final_frozen_lifts']
        },
        flush=True,
    )


def probe():
    run()
